"""
The scan axes X and Y and the output channel each one uses.
"""

import pytest

from app.hardware.scan_axes import (axis_channels, from_inputs, from_outputs, input_channels,
                                    label, to_outputs)


@pytest.mark.parametrize("channels, x, y", [
    (["ao0", "ao1"], "ao0", "ao1"),     # the defaults
    (["ao1", "ao0"], "ao0", "ao1"),     # in any order
    (["ao1"], "ao1", None),             # X moves up, nothing is left for Y
    (["ao0"], "ao0", None),
    (["ao0", "ao2"], "ao0", "ao2"),     # Y moves up
    (["ao1", "ao2"], "ao1", "ao2"),
    (["ao10", "ao2"], "ao2", "ao10"),   # by number, not by name
    ([], None, None),
])
def test_each_axis_takes_its_default_or_the_next_free_channel(channels, x, y):
    assert axis_channels(channels) == {"X": x, "Y": y}


def test_labels_name_the_channel():
    axes = {"X": "ao1", "Y": None}
    assert (label("X", axes), label("Y", axes)) == ("X (ao1)", "Y (none)")
    assert label("X", None) == "X"


def test_values_go_to_the_channels_of_their_axes():
    assert to_outputs({"X": "ao0", "Y": "ao1"}, 1.0, 2.0) == (1.0, 2.0)
    assert to_outputs({"X": "ao1", "Y": None}, 1.0, 2.0) == (0.0, 1.0)
    assert from_outputs({"X": "ao1", "Y": None}, (0.0, 1.0)) == (1.0, None)
    assert from_inputs({"X": "ao0", "Y": "ao1"}, (0.5, -0.5)) == (0.5, -0.5)


def test_each_axis_is_read_back_on_the_input_of_its_output():
    assert input_channels({"X": "ao0", "Y": "ao1"}, ["ai6", "ai7"]) == {"X": "ai6", "Y": "ai7"}
    assert input_channels({"X": "ao1", "Y": None}, ["ai0", "ai1"]) == {"X": "ai1", "Y": None}
