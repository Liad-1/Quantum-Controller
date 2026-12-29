"""
The check on every voltage sent to the mioDAQ outputs (app.hardware.miodaq).
"""

import numpy as np
import pytest

from app.hardware.miodaq import AO_LIMIT_V, SimulatedDaq

BAD = [float("nan"), float("inf"), -float("inf"), AO_LIMIT_V + 0.01, -AO_LIMIT_V - 0.01]


@pytest.mark.parametrize("channel", [0, 1])
@pytest.mark.parametrize("volts", BAD)
def test_bad_dc_is_refused(volts, channel):
    daq = SimulatedDaq()
    daq.set_dc(1.0, -1.0)
    out = [0.0, 0.0]
    out[channel] = volts
    with pytest.raises(ValueError, match="Refusing to output"):
        daq.set_dc(*out)
    assert daq.last_output == (1.0, -1.0), "the outputs are left as they were"


@pytest.mark.parametrize("channel", [0, 1])
@pytest.mark.parametrize("volts", BAD)
def test_one_bad_sample_refuses_the_waveform(volts, channel):
    waveform = np.zeros((10, 2))
    waveform[5, channel] = volts
    with pytest.raises(ValueError, match="Refusing to output"):
        SimulatedDaq().play_and_record(waveform, 1000)


def test_the_limit_itself_is_allowed():
    daq = SimulatedDaq()
    daq.set_dc(AO_LIMIT_V, -AO_LIMIT_V)
    assert daq.last_output == (AO_LIMIT_V, -AO_LIMIT_V)
