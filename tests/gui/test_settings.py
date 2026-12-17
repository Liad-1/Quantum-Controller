"""
The settings file and log of an installed copy.
"""

import re
import subprocess
import sys
from pathlib import Path

import pytest

from app import config, settings
from app.settings import SETTINGS, SettingsError, apply_settings, read_settings, template

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture
def defaults():
    return {name: getattr(config, name) for name in SETTINGS}


def test_first_start_writes_a_file_that_changes_nothing(tmp_path, defaults):
    path, values = tmp_path / "new" / "settings.toml", dict(defaults)
    assert apply_settings(values, path) is None
    assert read_settings(path) == {}
    assert apply_settings(values, path) is None and values == defaults


def test_uncommented_template_is_valid(tmp_path, defaults):
    path = tmp_path / "settings.toml"
    path.write_text(re.sub(r"(?m)^#(?=[A-Z_]+ = )", "", template(defaults)), encoding="utf-8")
    values = read_settings(path)
    assert values.keys() == SETTINGS.keys()
    assert all(values[n] == v for n, v in defaults.items() if v is not None)


def test_user_settings_replace_the_defaults(tmp_path, defaults):
    path = tmp_path / "settings.toml"
    path.write_text("SCAN_SIZE = [2, 3]\nMM_CONFIG = 'D:\\lab\\new.cfg'", encoding="utf-8-sig")
    assert apply_settings(defaults, path) is None
    assert defaults["SCAN_SIZE"] == [2, 3] and defaults["MM_CONFIG"] == r"D:\lab\new.cfg"


@pytest.mark.parametrize("line", [
    "SCAN_SIZE = 5", "SCAN_SIZE = [5, 0]", "SCALE = [14, nan]", "STEP_SIZE = ['a', 1]",
    "RASTER_DIRECTION = 'z'", "CLOCK_RATE = true", "FOCUS_Z_RANGE = [100, 0]",
    "SCAN_SIZ = [5, 5]", "SCAN_SIZE = [5, "])
def test_bad_settings_are_reported_and_not_used(tmp_path, defaults, line):
    path, before = tmp_path / "settings.toml", dict(defaults)
    path.write_text("MYDAQ_DEVICE = 'other'\n" + line, encoding="utf-8")
    error = apply_settings(defaults, path)
    assert isinstance(error, SettingsError) and str(path) in str(error)
    assert defaults == before


def test_log_catches_errors_without_a_console(tmp_path):
    log = tmp_path / "log.txt"
    code = ("import sys; sys.stdout = sys.stderr = None\n"
            "from app.settings import start_log\n"
            f"start_log('9.9', {str(log)!r})\n"
            "raise RuntimeError('broken')")
    subprocess.run([sys.executable, "-c", code], cwd=ROOT, timeout=60)
    text = log.read_text(encoding="utf-8")
    assert "Quantum Controller 9.9" in text and "RuntimeError: broken" in text


def test_installed_copy_reads_its_settings(tmp_path):
    """config.py as the packaged app imports it (sys.frozen set)."""
    folder = tmp_path / settings.DATA_DIR.name
    folder.mkdir()
    (folder / "settings.toml").write_text("CLOCK_RATE = 123", encoding="utf-8")
    code = ("import os, sys; sys.frozen = True\n"
            f"os.environ['LOCALAPPDATA'] = {str(tmp_path)!r}\n"
            "from app import config; print(config.CLOCK_RATE, config.SETTINGS_ERROR)")
    out = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True,
                         text=True, timeout=60).stdout
    assert out.split() == ["123", "None"]


def test_app_requirements_match_the_full_ones():
    def pins(name):
        lines = (ROOT / name).read_text(encoding="utf-8").splitlines()
        return {line.strip() for line in lines if line.strip() and not line.startswith("#")}
    assert pins("requirements-app.txt") <= pins("requirements.txt")
