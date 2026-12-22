"""Output a continuous sine wave on mioDAQ ao0 until Ctrl+C.

    python tests/manual/mioDaq/test.py

Edit the constants below to change the wave. One whole number of periods is
written once and regenerated in hardware, so the output has no gaps.
"""
import time

import numpy as np
import nidaqmx
from nidaqmx.constants import AcquisitionType, RegenerationMode
from nidaqmx.system import System

DEVICE = None        # e.g. "Dev1"; None = first NI device found
FREQ_HZ = 1.0      # sine frequency
AMP_V = 1.0          # peak amplitude
OFFSET_V = 0.0       # DC offset
RATE = 100_000       # samples per second
AO_RANGE_V = 10.0    # mioDAQ analog outputs: ±10 V


def main():
    device = DEVICE or next(iter(System.local().devices.device_names), None)
    if device is None:
        raise SystemExit("No NI device found. Is the mioDAQ plugged in?")

    # Buffer of ~0.1 s holding a whole number of periods, so the loop is seamless.
    periods = max(1, round(FREQ_HZ * 0.1))
    n = round(periods * RATE / FREQ_HZ)
    rate = n * FREQ_HZ / periods
    t = np.arange(n) / rate
    data = OFFSET_V + AMP_V * np.sin(2 * np.pi * FREQ_HZ * t)

    with nidaqmx.Task() as task:
        task.ao_channels.add_ao_voltage_chan(
            f"{device}/ao0", min_val=-AO_RANGE_V, max_val=AO_RANGE_V)
        task.timing.cfg_samp_clk_timing(
            rate, sample_mode=AcquisitionType.CONTINUOUS, samps_per_chan=n)
        task.out_stream.regen_mode = RegenerationMode.ALLOW_REGENERATION
        task.write(data, auto_start=False)
        task.start()

        print(f"{device}/ao0: {FREQ_HZ:g} Hz, {AMP_V:g} V amp, {OFFSET_V:g} V offset "
              f"@ {task.timing.samp_clk_rate:g} S/s. Ctrl+C to stop.")
        try:
            while True:
                time.sleep(0.5)
        except KeyboardInterrupt:
            pass
        task.stop()

    # Park the output at 0 V.
    with nidaqmx.Task() as task:
        task.ao_channels.add_ao_voltage_chan(f"{device}/ao0")
        task.write(0.0)
    print("Stopped, ao0 set to 0 V.")


if __name__ == "__main__":
    main()
