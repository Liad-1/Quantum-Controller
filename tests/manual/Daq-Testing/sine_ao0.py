"""Stream a continuous sine wave out of myDAQ ao0 until Ctrl+C.

    python daq-testing/sine_ao0.py                      # 100 Hz, 1 V amplitude
    python daq-testing/sine_ao0.py --freq 440 --amp 2 --offset 0.5 --device myDAQ1

One whole number of sine periods is written to the output buffer once and the
myDAQ regenerates it in hardware, so the wave is continuous with no gaps.
"""
import argparse
import time

import numpy as np
import nidaqmx
from nidaqmx.constants import AcquisitionType, RegenerationMode
from nidaqmx.system import System

AO_RANGE_V = 10.0      # myDAQ analog outputs: ±10 V
MAX_RATE = 200_000     # myDAQ max AO sample rate (S/s)


def main():
    assert __doc__ is not None
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--device", help="NI device name (default: first one found)")
    p.add_argument("--freq", type=float, default=100.0, help="frequency in Hz")
    p.add_argument("--amp", type=float, default=1.0, help="amplitude in V (peak)")
    p.add_argument("--offset", type=float, default=0.0, help="DC offset in V")
    p.add_argument("--rate", type=float, default=100_000, help="sample rate in S/s")
    args = p.parse_args()

    device = args.device
    if device is None:
        names = list(System.local().devices.device_names)
        if not names:
            raise SystemExit("No NI device found. Is the myDAQ plugged in?")
        device = names[0]

    if abs(args.offset) + abs(args.amp) > AO_RANGE_V:
        raise SystemExit(f"|offset| + |amp| must be <= {AO_RANGE_V} V")
    rate = min(args.rate, MAX_RATE)
    if args.freq <= 0 or args.freq > rate / 2:
        raise SystemExit(f"freq must be in (0, {rate / 2:g}] Hz at {rate:g} S/s")

    # Buffer holds a whole number of periods so the loop point is seamless.
    # Aim for ~0.1 s of data (at least 1 period, at least 2 samples per period).
    periods = max(1, round(args.freq * 0.1))
    n = max(2, round(periods * rate / args.freq))
    rate = n * args.freq / periods  # adjust rate so the periods fit exactly
    t = np.arange(n) / rate
    data = args.offset + args.amp * np.sin(2 * np.pi * args.freq * t)

    with nidaqmx.Task() as task:
        task.ao_channels.add_ao_voltage_chan(
            f"{device}/ao0", min_val=-AO_RANGE_V, max_val=AO_RANGE_V)
        task.timing.cfg_samp_clk_timing(
            rate, sample_mode=AcquisitionType.CONTINUOUS, samps_per_chan=n)
        task.out_stream.regen_mode = RegenerationMode.ALLOW_REGENERATION
        task.write(data, auto_start=False)
        task.start()

        actual = task.timing.samp_clk_rate
        print(f"{device}/ao0: {args.freq:g} Hz sine, {args.amp:g} V amplitude, "
              f"{args.offset:g} V offset @ {actual:g} S/s. Ctrl+C to stop.")
        try:
            while True:
                time.sleep(0.5)
        except KeyboardInterrupt:
            pass
        finally:
            task.stop()

    # Leave the output at 0 V instead of wherever the wave stopped.
    with nidaqmx.Task() as task:
        task.ao_channels.add_ao_voltage_chan(f"{device}/ao0")
        task.write(0.0)
    print("Stopped, ao0 set to 0 V.")


if __name__ == "__main__":
    main()
