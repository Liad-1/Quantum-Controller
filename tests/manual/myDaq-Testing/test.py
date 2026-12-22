"""
NI-DAQmx: synchronized acquisition of analog + digital channels with a sample clock.

Note: in DAQmx a single task can hold only ONE channel type (AI, DI, AO, DO...),
so we create two tasks - AI and DI.

On the myDAQ the digital lines are software-timed only (on-demand), so DI cannot
share the AI hardware sample clock. AI runs hardware-timed; DI is read as one
snapshot per AI block (synchronized only to ~ms, not per sample).

Requirements:
    pip install nidaqmx numpy
    + NI-DAQmx driver installed (python -m nidaqmx installdriver)
"""

import numpy as np
import nidaqmx
from nidaqmx.constants import (
    AcquisitionType,
    TerminalConfiguration,
    LineGrouping,
    Edge,
)

# ---------------- Settings ----------------
DEVICE = "myDaq1"                     # device name as shown in NI MAX
AI_CHANNELS = f"{DEVICE}/ai0:1"       # analog inputs
DI_LINES = f"{DEVICE}/port0/line0:7"  # digital input lines
SAMPLE_RATE = 10_000.0                # Hz
SAMPLES_PER_READ = 1_000
N_READS = 10                          # how many blocks to read
AI_MIN, AI_MAX = -10.0, 10.0          # volts
# ------------------------------------------


def main():
    with nidaqmx.Task("AI_Task") as ai_task, nidaqmx.Task("DI_Task") as di_task:

        # ---- Analog channels ----
        ai_task.ai_channels.add_ai_voltage_chan(
            AI_CHANNELS,
            terminal_config=TerminalConfiguration.DIFF,  # myDAQ AI supports DIFF only
            min_val=AI_MIN,
            max_val=AI_MAX,
        )

        # Sample clock (master) for the analog task
        ai_task.timing.cfg_samp_clk_timing(
            rate=SAMPLE_RATE,
            active_edge=Edge.RISING,
            sample_mode=AcquisitionType.CONTINUOUS,
            samps_per_chan=SAMPLES_PER_READ * 10,  # buffer size
        )

        # ---- Digital channels ----
        di_task.di_channels.add_di_chan(
            DI_LINES,
            line_grouping=LineGrouping.CHAN_PER_LINE,  # one channel per line
        )

        # myDAQ DIO is on-demand only: no sample clock for the DI task.
        di_task.start()
        ai_task.start()

        n_ai = len(ai_task.ai_channels.channel_names)
        n_di = len(di_task.di_channels.channel_names)
        print(f"Running: {n_ai} analog + {n_di} digital channels @ {SAMPLE_RATE} Hz")

        ai_blocks, di_snapshots = [], []
        try:
            for i in range(N_READS):
                ai_data = ai_task.read(number_of_samples_per_channel=SAMPLES_PER_READ)
                di_data = di_task.read()  # one on-demand sample per line

                ai_arr = np.atleast_2d(np.array(ai_data))         # [n_ai, samples]
                di_arr = np.array(di_data, dtype=bool).ravel()    # [n_di]
                ai_blocks.append(ai_arr)
                di_snapshots.append(di_arr)

                print(
                    f"block {i + 1}/{N_READS}: "
                    f"AI mean = {np.round(ai_arr.mean(axis=1), 3)}, "
                    f"DI = {di_arr.astype(int)}"
                )
        finally:
            ai_task.stop()
            di_task.stop()

        ai_all = np.hstack(ai_blocks)
        di_all = np.stack(di_snapshots, axis=1)  # [n_di, N_READS]
        t = np.arange(ai_all.shape[1]) / SAMPLE_RATE
        # time of each DI snapshot = end of the AI block it followed
        t_di = np.arange(1, N_READS + 1) * SAMPLES_PER_READ / SAMPLE_RATE

        np.savez("daq_data.npz", t=t, ai=ai_all, di=di_all, t_di=t_di)
        print(f"Saved {ai_all.shape[1]} samples per channel to daq_data.npz")


if __name__ == "__main__":
    main()