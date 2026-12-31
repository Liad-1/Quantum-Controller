"""
Plot one output signal as a function of time, in a square plot area.
"""

import numpy as np

from app import theme


def plot_wave(ax, volts, clock_rate, title):
    """Draw `volts` (N,), each sample held for 1 / clock_rate seconds."""
    t = np.arange(len(volts) + 1) / clock_rate
    ax.set_box_aspect(1)
    ax.step(t, np.append(volts, volts[-1]), where='post', color=theme.BLUE)
    ax.set_xlim(0, t[-1])
    ax.set_title(title)
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Voltage (V)")
    ax.grid(True, alpha=0.3)
