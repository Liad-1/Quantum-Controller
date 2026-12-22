"""
The analog inputs that record ao0 and ao1: ai0, ai1 on a myDAQ, and the ones
in MIODAQ_INPUTS on a mioDAQ.
"""

import numpy as np
import pytest

import app.hardware.mydaq as mydaq
from app.config import MIODAQ_INPUTS
from app.hardware.loopback import run_loopback
from app.hardware.mydaq import MIODAQ, MYDAQ, SimulatedDaq, ai_channels


def test_default_inputs():
    assert MIODAQ_INPUTS == [6, 7]
    assert ai_channels(MYDAQ) == ["ai0", "ai1"]
    assert ai_channels(MIODAQ) == ["ai6", "ai7"]


def test_mioDAQ_inputs_follow_the_setting(monkeypatch):
    monkeypatch.setattr(mydaq, "MIODAQ_INPUTS", [2, 3])
    assert ai_channels(MIODAQ) == ["ai2", "ai3"]
    assert ai_channels(MYDAQ) == ["ai0", "ai1"], "a myDAQ has only those"


@pytest.mark.parametrize("kind, names", [(MYDAQ, ["ao0->ai0", "ao1->ai1"]),
                                         (MIODAQ, ["ao0->ai6", "ao1->ai7"])])
def test_loopback_results_name_the_inputs(kind, names):
    daq = SimulatedDaq(kind)
    ramp = np.linspace(-0.2, 0.2, 10)
    result = run_loopback(daq, np.column_stack([ramp, -ramp]), 1000)
    assert [c.name for c in result.channels] == names


class FakeChannels:
    def __init__(self):
        self.added = []

    def add_ai_voltage_chan(self, channels, **_kwargs):
        self.added.append(channels)


class FakeTask:
    def __init__(self, _name):
        self.ai_channels = FakeChannels()
        self.timing = self

    def cfg_samp_clk_timing(self, *_args, **_kwargs):
        pass


def test_real_mioDAQ_records_on_its_inputs(monkeypatch):
    """The input task of a real device (no hardware: its task is faked)."""
    monkeypatch.setattr(mydaq.nidaqmx, "Task", FakeTask)
    daq = mydaq.MyDaq.__new__(mydaq.MyDaq)  # without opening a device
    daq.name, daq.ai_channels = "Dev1", ai_channels(MIODAQ)
    task = daq._ai_task(100, 1000, 10.0)
    assert task.ai_channels.added == ["Dev1/ai6,Dev1/ai7"]
