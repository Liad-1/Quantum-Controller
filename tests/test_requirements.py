"""The start-up check of what this PC needs (app/hardware/requirements.py),
with the NI driver faked, so it runs on any PC."""

from types import SimpleNamespace

from nidaqmx.errors import DaqNotFoundError

from app.hardware import requirements


def driver(monkeypatch, error=None):
    """Fake NI-DAQmx: installed, or failing with `error` when loaded."""
    def local():
        if error:
            raise error
        return SimpleNamespace(driver_version=(2025, 1, 0))
    monkeypatch.setattr(requirements.System, "local", local)


def test_nothing_missing(monkeypatch):
    driver(monkeypatch)
    assert requirements.missing_requirements() == []


def test_nidaqmx_driver_not_installed(monkeypatch):
    driver(monkeypatch, DaqNotFoundError("Could not find an installation of NI-DAQmx."))
    [problem] = requirements.missing_requirements()
    assert "NI-DAQmx driver is not installed" in problem


def test_nidaqmx_driver_broken(monkeypatch):
    driver(monkeypatch, OSError("bad image"))
    [problem] = requirements.missing_requirements()
    assert "does not work: bad image" in problem
