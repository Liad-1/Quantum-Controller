"""
The analog inputs that record ao0 and ao1: the ones in MIODAQ_INPUTS.
"""

import numpy as np

import app.hardware.miodaq as miodaq
from app.config import MIODAQ_INPUTS
from app.hardware.loopback import run_loopback
from app.hardware.miodaq import SimulatedDaq, ai_channels


def test_default_inputs():
    assert MIODAQ_INPUTS == [6, 7]
    assert ai_channels() == ["ai6", "ai7"]


def test_inputs_follow_the_setting(monkeypatch):
    monkeypatch.setattr(miodaq, "MIODAQ_INPUTS", [2, 3])
    assert ai_channels() == ["ai2", "ai3"]


def test_loopback_results_name_the_inputs():
    ramp = np.linspace(-0.2, 0.2, 10)
    result = run_loopback(SimulatedDaq(), np.column_stack([ramp, -ramp]), 1000)
    assert [c.name for c in result.channels] == ["ao0->ai6", "ao1->ai7"]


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
    monkeypatch.setattr(miodaq.nidaqmx, "Task", FakeTask)
    daq = miodaq.MioDaq.__new__(miodaq.MioDaq)  # without opening a device
    daq.name, daq.ai_channels = "Dev1", ai_channels()
    task = daq._ai_task(100, 1000, 10.0)
    assert task.ai_channels.added == ["Dev1/ai6,Dev1/ai7"]
