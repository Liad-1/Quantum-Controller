"""mydaq.driver_problem(): why real myDAQs / mioDAQs can't be used on this PC,
with the NI driver faked, so it runs on any PC."""

from types import SimpleNamespace

from nidaqmx.errors import DaqNotFoundError

from app.hardware import mydaq


def driver(monkeypatch, error=None):
    """Fake NI-DAQmx on Windows: installed, or failing with `error` when loaded."""
    monkeypatch.setattr(mydaq.sys, "platform", "win32")
    def local():
        if error:
            raise error
        return SimpleNamespace(driver_version=(2025, 1, 0))
    monkeypatch.setattr(mydaq.System, "local", local)


def test_nothing_missing(monkeypatch):
    driver(monkeypatch)
    assert mydaq.driver_problem() is None


def test_driver_not_installed(monkeypatch):
    driver(monkeypatch, DaqNotFoundError("Could not find an installation of NI-DAQmx."))
    assert "NI-DAQmx driver is not installed" in mydaq.driver_problem()


def test_driver_broken(monkeypatch):
    driver(monkeypatch, OSError("bad image"))
    assert "does not work: bad image" in mydaq.driver_problem()


def test_package_missing(monkeypatch):
    monkeypatch.setattr(mydaq, "System", None)
    monkeypatch.setattr(mydaq, "_import_error", ImportError("No module named 'nidaqmx'"))
    assert "nidaqmx Python package is missing" in mydaq.driver_problem()
    assert mydaq.find_devices() == []
    assert mydaq.find_devices(simulated=True) == [(mydaq.SIMULATED, None)]


def test_no_driver_on_macos(monkeypatch):
    monkeypatch.setattr(mydaq.sys, "platform", "darwin")
    assert "no macOS driver" in mydaq.driver_problem()
