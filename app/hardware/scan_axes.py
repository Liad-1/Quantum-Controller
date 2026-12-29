"""
The scan axes X and Y, and the analog output channel of the waveform
generator that each one uses, so that the Imaging page does not depend on
the instrument's channel names.

By default X is on ao0 and Y on ao1. If the instrument lacks that channel,
the axis takes the next free one in increasing order (ao1, ao2, ...), and if
none is left it has no channel (None).

    axes = axis_channels(device.ao_channels)    # {"X": "ao0", "Y": "ao1"}
    device.set_dc(*to_outputs(axes, x, y))      # X, Y volts -> (ao0, ao1)
    x, y = from_outputs(axes, device.last_output)  # and back
    x, y = from_inputs(axes, device.measure())  # read back on the device's inputs
    input_channels(axes, device.ai_channels)    # {"X": "ai6", "Y": "ai7"} (mioDAQ)

The generator's analog functions take (ao0, ao1) in that order (miodaq.py);
a channel no axis uses is kept at 0 V.
"""

AXES = ("X", "Y")
DEFAULT_CHANNELS = {"X": "ao0", "Y": "ao1"}
DEVICE_ORDER = ("ao0", "ao1")  # order of the generator's values and columns


def _number(channel):
    """'ao1' -> 1"""
    return int(channel[2:])


def axis_channels(ao_channels):
    """{axis: channel or None} for a device with `ao_channels`."""
    free = sorted(ao_channels, key=_number)
    axes = {}
    for axis in AXES:
        start = _number(DEFAULT_CHANNELS[axis])
        channel = next((c for c in free if _number(c) >= start), None)
        if channel is not None:
            free.remove(channel)
        axes[axis] = channel
    return axes


def label(axis, axes):
    """'X (ao0)'; 'X (none)' if the axis has no channel; 'X' with no device (axes None)."""
    if axes is None:
        return axis
    return f"{axis} ({axes[axis] or 'none'})"


def to_outputs(axes, x, y):
    """(ao0, ao1) values from X and Y values; an axis without a channel is left out."""
    values = {axes[axis]: v for axis, v in zip(AXES, (x, y)) if axes[axis] is not None}
    return tuple(values.get(channel, 0.0) for channel in DEVICE_ORDER)


def from_outputs(axes, values):
    """(x, y) from values in (ao0, ao1) order; None for an axis without a channel.
    Also reads inputs, as aiN records aoN."""
    return tuple(None if axes[axis] is None else values[DEVICE_ORDER.index(axes[axis])]
                 for axis in AXES)


from_inputs = from_outputs


def input_channels(axes, ai_channels):
    """{axis: the input that records its output, or None}. ai_channels: the
    device's two inputs, recording ao0 and ao1 (miodaq.ai_channels)."""
    return {axis: None if channel is None else ai_channels[DEVICE_ORDER.index(channel)]
            for axis, channel in axes.items()}
