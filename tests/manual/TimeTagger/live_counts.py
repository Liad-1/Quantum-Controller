"""Connect to a Swabian Time Tagger and plot the count rate of one input vs. time.

    python tests/manual/TimeTagger/live_counts.py                  # channel 1, 10 ms bins, 10 s window
    python tests/manual/TimeTagger/live_counts.py --channel 2 --binwidth-ms 50 --window-s 30
    python tests/manual/TimeTagger/live_counts.py --test-signal    # use the built-in test signal (no cable needed)

Close the plot window or press Ctrl+C to stop.
"""
import argparse

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np
from Swabian import TimeTagger  # pip install Swabian-TimeTagger (NOT "timetagger", an unrelated app)

PS_PER_S = 1e12


def main():
    p = argparse.ArgumentParser(description=(__doc__ or "").partition("\n")[0])
    p.add_argument("--serial", default="", help="tagger serial (default: first one found)")
    p.add_argument("--channel", type=int, default=1, help="input channel to display")
    p.add_argument("--binwidth-ms", type=float, default=10.0, help="bin width in ms")
    p.add_argument("--window-s", type=float, default=10.0, help="time span shown, in s")
    p.add_argument("--trigger-v", type=float, help="input trigger level in V (default: leave as is)")
    p.add_argument("--test-signal", action="store_true",
                   help="feed the tagger's internal test signal into the channel")
    args = p.parse_args()

    found = TimeTagger.scanTimeTagger()
    if not found:
        raise SystemExit("No Time Tagger found. Is it plugged in and is the driver installed?")
    print(f"Found: {', '.join(found)}")

    tagger = TimeTagger.createTimeTagger(args.serial)
    try:
        print(f"Connected to {tagger.getModel()} (serial {tagger.getSerial()})")

        if args.trigger_v is not None:
            tagger.setTriggerLevel(args.channel, args.trigger_v)
        if args.test_signal:
            tagger.setTestSignal(args.channel, True)

        binwidth_ps = int(args.binwidth_ms * 1e9)
        n_values = max(2, int(round(args.window_s * 1e3 / args.binwidth_ms)))
        counter = TimeTagger.Counter(tagger, channels=[args.channel],
                                     binwidth=binwidth_ps, n_values=n_values)

        fig, ax = plt.subplots()
        t = counter.getIndex() / PS_PER_S - args.window_s   # seconds, 0 = now
        (line,) = ax.plot(t, np.zeros(n_values))
        ax.set_xlabel("time [s]")
        ax.set_ylabel("count rate [counts/s]")
        ax.set_title(f"Time Tagger channel {args.channel}")
        ax.set_xlim(t[0], t[-1])
        ax.grid(True)

        def update(_):
            rate = counter.getData()[0] / (binwidth_ps / PS_PER_S)
            line.set_ydata(rate)
            top = rate.max()
            ax.set_ylim(0, top * 1.1 if top > 0 else 1)
            ax.set_title(f"Time Tagger channel {args.channel}  —  {rate[-1]:,.0f} counts/s")
            return (line,)

        _anim = FuncAnimation(fig, update, interval=100, cache_frame_data=False)
        print(f"Channel {args.channel}: {args.binwidth_ms:g} ms bins, "
              f"{args.window_s:g} s window. Close the window to stop.")
        try:
            plt.show()
        except KeyboardInterrupt:
            pass
        counter.stop()
    finally:
        if args.test_signal:
            tagger.setTestSignal(args.channel, False)
        TimeTagger.freeTimeTagger(tagger)
        print("Disconnected.")


if __name__ == "__main__":
    main()
