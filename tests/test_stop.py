"""
Stopping MioDaq.play_and_record early, with fake NI tasks (no hardware).
"""

import threading

import numpy as np
import pytest

from app.hardware.miodaq import MioDaq, Stopped


class FakeTask:
    def __init__(self, name, log):
        self.name, self.log = name, log

    def __getattr__(self, action):  # start, stop, close, wait_until_done
        return lambda **_kwargs: self.log.append(f"{self.name} {action}")

    def read(self, number_of_samples_per_channel, timeout):
        return np.zeros((2, number_of_samples_per_channel))


@pytest.fixture
def daq(monkeypatch):
    """(device, log): a MioDaq whose tasks only write what they do to the log."""
    log = []
    device = MioDaq.__new__(MioDaq)  # no NI driver needed
    monkeypatch.setattr(device, "_close_dc_task", lambda: log.append("dc close"), raising=False)
    monkeypatch.setattr(device, "_open_dc_task", lambda: log.append("dc open at 0 V"),
                        raising=False)
    monkeypatch.setattr(device, "_ao_wave_task", lambda *a, **k: FakeTask("ao", log),
                        raising=False)
    monkeypatch.setattr(device, "_ai_task", lambda *a, **k: FakeTask("ai", log), raising=False)
    return device, log


def test_stop_ends_the_output_then_zeroes_it(daq):
    device, log = daq
    stop, pieces = threading.Event(), []

    def on_chunk(piece):
        pieces.append(piece)
        stop.set()  # as the Stop button does, from another thread

    with pytest.raises(Stopped):
        device.play_and_record(np.ones((4000, 2)), 400, on_chunk=on_chunk, stop=stop)
    assert len(pieces) == 1, "nothing more is recorded"
    assert "ao wait_until_done" not in log
    assert log.index("ao stop") < log.index("ao close") < log.index("dc open at 0 V")


def test_without_a_stop_it_plays_to_the_end(daq):
    device, log = daq
    received, _ = device.play_and_record(np.ones((400, 2)), 400, stop=threading.Event())
    assert received.shape == (4000, 2)
    assert log.index("ao wait_until_done") < log.index("dc open at 0 V")
