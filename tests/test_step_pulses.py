"""
The digital pulse at every step of an Imaging scan (miodaq.step_pulses), and
how the real device's tasks are set up for it, with fake NI tasks (no hardware).
"""

import threading

import numpy as np
import pytest

import app.hardware.miodaq as miodaq
from app.hardware.miodaq import (PULSE_MAX_RATE, PULSE_MAX_SAMPLES, MioDaq, SimulatedDaq,
                                 Stopped, pulse_ticks, step_pulses)
from app.waveforms.raster import generate_raster_waveform, get_scan

LINE = "port0/line1"


def test_a_pulse_where_an_output_changes():
    waveform = np.array([[0, 0], [1, 0], [1, 0], [1, 2], [0, 0]], dtype=float)
    pulses = step_pulses(waveform, 10)
    assert pulses[::10].tolist() == [True, True, False, True, True]
    assert not pulses.reshape(-1, 10)[:, 1:].any(), "LOW again within the sample"


@pytest.mark.parametrize("pattern", ["raster", "serpentine"])
def test_one_pulse_per_pixel_of_the_scan(pattern):
    waveform, _, _, n_fast, n_slow = get_scan(pattern)
    assert step_pulses(waveform, 2).sum() == n_fast * n_slow


@pytest.mark.parametrize("direction, scan_type", [("y", "matrix"), ("x", "vector")])
def test_one_pulse_per_pixel_of_other_scans(direction, scan_type):
    waveform, _, _, n_fast, n_slow = generate_raster_waveform(
        [1, 2], [3, 2], [0.5, 0.25], [14, 19], direction, scan_type)
    assert step_pulses(waveform, 2).sum() == n_fast * n_slow


@pytest.mark.parametrize("n_samples, rate, ticks", [
    (2703, 400, 100),        # 2.5 ms per pixel: 25 us
    (2703, 1, 100),          # 1 s: 10 ms
    (2703, 100_000, 10),     # 0.01 ms: 1 us
    (1_000_000, 400, 5)])    # a huge scan
def test_the_pulses_are_short(n_samples, rate, ticks):
    assert pulse_ticks(n_samples, rate) == ticks
    assert ticks * rate <= PULSE_MAX_RATE and ticks * n_samples <= PULSE_MAX_SAMPLES


class FakeTask:
    """Notes what is done to it in the log, as (task, action, arguments)."""

    def __init__(self, name, log):
        self.name, self.log = name.removeprefix("quantum_controller_"), log
        self.ao_channels = self.ai_channels = self.do_channels = self
        self.timing = self.triggers = self.start_trigger = self
        self.samp_clk_rate = 39_900.0  # not the 40,000 asked for: rounded by the device

    def __getattr__(self, action):
        return lambda *args, **kwargs: self.log.append((self.name, action, args, kwargs))

    def read(self, number_of_samples_per_channel, timeout):
        return np.zeros((2, number_of_samples_per_channel))


@pytest.fixture
def daq(monkeypatch):
    """(device, log): a MioDaq on fake tasks."""
    log = []
    monkeypatch.setattr(miodaq.nidaqmx, "Task", lambda name: FakeTask(name, log))
    device = MioDaq.__new__(MioDaq)  # without opening a device
    device.name, device.do_lines = "Dev1", [LINE]
    device.ai_channels = ["ai6", "ai7"]
    device.do_states, device._do_tasks, device._task = {}, {}, None
    device._open_dc_task()
    log.clear()
    return device, log


def names(log):
    return [f"{task} {action}" for task, action, _args, _kwargs in log]


def test_the_device_times_the_pulses(daq):
    device, log = daq
    waveform = np.column_stack([np.linspace(0, 1, 100), np.zeros(100)])
    device.play_and_record(waveform, 400, pulse_line=LINE)

    steps = {action: args for task, action, args, _ in log if task == "do_steps"}
    assert steps["add_do_chan"] == (f"Dev1/{LINE}",)
    assert steps["cfg_samp_clk_timing"] == (400 * 100,)
    assert steps["cfg_dig_edge_start_trig"] == ("/Dev1/ao/StartTrigger",)
    assert steps["write"][0].tolist() == step_pulses(waveform, 100).tolist()
    ao_rate = next(args[0] for task, action, args, _ in log
                   if (task, action) == ("ao_wave", "cfg_samp_clk_timing"))
    assert ao_rate == 399.0, "the output keeps in step with the pulses"
    order = names(log)
    assert order.index("do_steps start") < order.index("ao_wave start"), "waits for its trigger"
    assert order.index("do_steps wait_until_done") < order.index("do_steps close")


def test_the_line_is_taken_over_and_left_low(daq):
    device, log = daq
    device.set_do(LINE, True)
    stop = threading.Event()
    with pytest.raises(Stopped):
        device.play_and_record(np.ones((4000, 2)), 400, on_chunk=lambda _: stop.set(),
                               stop=stop, pulse_line=LINE)
    order = names(log)
    assert order.index("do_port0_line1 close") < order.index("do_steps add_do_chan")
    low = max(i for i, (task, action, args, _) in enumerate(log)
              if (task, action, args) == ("do_port0_line1", "write", (False,)))
    assert order.index("do_steps close") < low
    assert device.do_states == {LINE: False}


def test_without_a_line_nothing_is_pulsed(daq):
    device, log = daq
    device.play_and_record(np.ones((40, 2)), 400)
    assert not any(name.startswith("do_") for name in names(log))


def test_a_line_the_device_lacks_is_refused_before_anything_is_sent(daq):
    device, log = daq
    for dev in (device, SimulatedDaq()):
        with pytest.raises(ValueError, match="no digital line"):
            dev.play_and_record(np.ones((40, 2)), 400, pulse_line="port9/line9")
    assert log == []
