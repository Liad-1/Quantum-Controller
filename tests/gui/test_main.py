"""main.py: without the NI driver the app still opens, and the main window is
told why the waveform generator can't be used."""

import sys

import pytest

import app.app as app_mod
import main


def test_missing_driver_still_opens_the_app(qapp, errors, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["main.py"])
    monkeypatch.setattr(app_mod, "driver_problem",
                        lambda: "The NI-DAQmx driver is not installed.")
    opened = {}

    class Window:
        def __init__(self, **kwargs):
            opened.update(kwargs)

        def show(self):
            pass
    monkeypatch.setattr(app_mod, "App", Window)
    monkeypatch.setattr(qapp, "exec", lambda: 0)

    with pytest.raises(SystemExit) as stopped:
        main.main()

    assert stopped.value.code == 0
    assert errors == []
    assert opened["daq_problem"] == "The NI-DAQmx driver is not installed."
