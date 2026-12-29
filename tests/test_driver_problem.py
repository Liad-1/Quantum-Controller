"""miodaq.driver_problem(): why real mioDAQs can't be used on this PC,
with the NI driver faked, so it runs on any PC."""

from types import SimpleNamespace

from nidaqmx.errors import DaqNotFoundError

from app.hardware import miodaq


def driver(monkeypatch, error=None):
    """Fake NI-DAQmx on Windows: installed, or failing with `error` when loaded."""
    monkeypatch.setattr(miodaq.sys, "platform", "win32")
    def local():
        if error:
            raise error
        return SimpleNamespace(driver_version=(2025, 1, 0))
    monkeypatch.setattr(miodaq.System, "local", local)


def test_nothing_missing(monkeypatch):
    driver(monkeypatch)
    assert miodaq.driver_problem() is None


def test_driver_not_installed(monkeypatch):
    driver(monkeypatch, DaqNotFoundError("Could not find an installation of NI-DAQmx."))
    assert "NI-DAQmx driver is not installed" in miodaq.driver_problem()


def test_driver_broken(monkeypatch):
    driver(monkeypatch, OSError("bad image"))
    assert "does not work: bad image" in miodaq.driver_problem()


def test_package_missing(monkeypatch):
    monkeypatch.setattr(miodaq, "System", None)
    monkeypatch.setattr(miodaq, "_import_error", ImportError("No module named 'nidaqmx'"))
    assert "nidaqmx Python package is missing" in miodaq.driver_problem()
    assert miodaq.find_devices() == []
    assert miodaq.find_devices(simulated=True) == [miodaq.SIMULATED]


def test_no_driver_on_macos(monkeypatch):
    monkeypatch.setattr(miodaq.sys, "platform", "darwin")
    assert "no macOS driver" in miodaq.driver_problem()
