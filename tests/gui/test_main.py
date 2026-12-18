"""main.py: the app doesn't open while this PC lacks something it needs."""

import sys

import pytest

import main


def test_missing_requirements_stop_the_app(qapp, errors, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["main.py"])
    monkeypatch.setattr(main, "missing_requirements",
                        lambda: ["The NI-DAQmx driver is not installed."])

    def no_window(**kwargs):
        raise AssertionError("the main window must not open")
    monkeypatch.setattr(main, "App", no_window)

    with pytest.raises(SystemExit) as stopped:
        main.main()

    assert stopped.value.code == 1
    [(title, text)] = errors
    assert title == "Missing requirements"
    assert "The NI-DAQmx driver is not installed." in text
