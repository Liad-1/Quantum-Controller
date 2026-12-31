"""
Test-suite options, shared by every folder.

    pytest -v                        # all non-hardware tests
    pytest -v --hardware analog      # + tests/hardware/analog   (loopback wiring)
    pytest -v --hardware analog --quick   # skip the slow hardware tests
    pytest tests/hardware/analog -v       # naming a hardware folder also selects it

The hardware tests need the wiring in WIRING, so an unselected folder is never
collected.
"""

import tempfile
from pathlib import Path

import pytest

from app import settings

# Never the user's own settings (the scan saved by the Imaging page): config.py
# reads them when it is first imported
settings.SETTINGS_FILE = Path(tempfile.mkdtemp()) / "settings.toml"

HARDWARE_DIR = Path(__file__).parent / "hardware"
WIRING = {
    "analog": "AO0->AI 6, AO1->AI 7, AO GND->AI 14 and AI 15, NO DIO wiring",
}
NO_TESTS_COLLECTED = 5


@pytest.fixture(autouse=True)
def no_real_ports_are_asked(monkeypatch):
    """Looking for the microscope sends bytes to serial ports: in tests it finds none.
    Nor are this PC's flipper mirrors found."""
    import app.hardware.flipper as flipper
    import app.hardware.microscope as microscope
    monkeypatch.setattr(flipper, "list_ports", lambda: [])
    monkeypatch.setattr(microscope, "list_ports", lambda: [])


def pytest_addoption(parser):
    group = parser.getgroup("hardware", "mioDAQ hardware tests")
    group.addoption(
        "--hardware", choices=sorted(WIRING), default=None,
        help="also run one hardware test folder (needs its wiring): "
             + "; ".join(f"{k}: {v}" for k, v in WIRING.items()),
    )
    group.addoption(
        "--quick", action="store_true", default=False,
        help="skip the slow hardware tests (noise, waveform and scan)",
    )


def pytest_configure(config):
    config.addinivalue_line("markers", "slow: slow analog test (skipped with --quick)")


def _hardware_folder(path):
    """'analog' if `path` is inside that hardware folder, else None."""
    try:
        rel = Path(path).resolve().relative_to(HARDWARE_DIR.resolve())
    except ValueError:
        return None
    return rel.parts[0] if rel.parts else None


def _selected(config):
    """Hardware folders selected by --hardware or by naming them on the command line."""
    chosen = {config.getoption("hardware")} - {None}
    for arg in config.args:
        folder = _hardware_folder(arg.split("::")[0])
        if folder:
            chosen.add(folder)
    return chosen


def pytest_ignore_collect(collection_path, config):
    folder = _hardware_folder(collection_path)
    if folder is None:
        return None  # not a hardware folder: pytest decides as usual
    if folder not in _selected(config):
        return True  # unselected hardware folder: don't collect (or load its conftest)
    return None


def pytest_collection_modifyitems(config, items):
    if not config.getoption("quick"):
        return
    skip = pytest.mark.skip(reason="skipped with --quick")
    for item in items:
        if "slow" in item.keywords:
            item.add_marker(skip)


def pytest_report_header(config):
    chosen = sorted(_selected(config))
    if not chosen:
        return "Hardware: none (add --hardware analog)"
    return [f"Hardware: {name} - wiring: {WIRING[name]}" for name in chosen]


def pytest_sessionfinish(session, exitstatus):
    # With no hardware selected and no other tests present, "nothing to run"
    # is expected, not a failure.
    if exitstatus == NO_TESTS_COLLECTED and not _selected(session.config):
        session.exitstatus = 0
