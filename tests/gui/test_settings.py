"""
The settings file and log of an installed copy.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

from app import config, settings
from app.settings import SETTINGS, SettingsError, apply_settings, read_settings, save_setting, template

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture
def defaults():
    return {name: getattr(config, name, None) for name in SETTINGS}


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
    "RASTER_DIRECTION = 'z'", "THEME = 'purple'", "LIVE_POINT_MS = true", "EXPOSURE_MS = 0", "FOCUS_Z_RANGE = [100, 0]",
    "SCAN_SIZ = [5, 5]", "SCAN_SIZE = [5, ",
    "MIODAQ_INPUTS = [6, 6]", "MIODAQ_INPUTS = [6, 8]", "MIODAQ_INPUTS = [6.0, 7]"])
def test_bad_settings_are_reported_and_not_used(tmp_path, defaults, line):
    path, before = tmp_path / "settings.toml", dict(defaults)
    path.write_text("MIODAQ_DEVICE = 'other'\n" + line, encoding="utf-8")
    error = apply_settings(defaults, path)
    assert isinstance(error, SettingsError) and str(path) in str(error)
    assert defaults == before


@pytest.mark.parametrize("before, after", [
    ("# mine\nSCAN_SIZE = [2, 3]\n", "# mine\nSCAN_SIZE = [2, 3]\n\nTHEME = 'dark'\n"),
    ("#THEME = 'system'\nLIVE_POINT_MS = 5\n", "THEME = 'dark'\nLIVE_POINT_MS = 5\n"),
    ("# THEME = 'x'\nTHEME = 'light'\n", "# THEME = 'x'\nTHEME = 'dark'\n")])
def test_saving_a_setting_keeps_the_rest_of_the_file(tmp_path, before, after):
    path = tmp_path / "settings.toml"
    path.write_text(before, encoding="utf-8")
    save_setting("THEME", "dark", path)
    assert path.read_text(encoding="utf-8") == after
    assert list(tmp_path.iterdir()) == [path]


@pytest.mark.parametrize("before, after", [
    ("#SCAN_SIZE = [5, 5]\nLIVE_POINT_MS = 5\n", "SCAN_SIZE = [2.0, 3.5]\nLIVE_POINT_MS = 5\n"),
    ("SCAN_SIZE = [5, 5] # big\nLIVE_POINT_MS = 5\n", "SCAN_SIZE = [2.0, 3.5]\nLIVE_POINT_MS = 5\n"),
    ("SCAN_SIZE = [\n  5,\n  5,\n]\nLIVE_POINT_MS = 5\n", "SCAN_SIZE = [2.0, 3.5]\nLIVE_POINT_MS = 5\n")])
def test_saving_a_list(tmp_path, before, after):
    path = tmp_path / "settings.toml"
    path.write_text(before, encoding="utf-8")
    save_setting("SCAN_SIZE", [2.0, 3.5], path)
    assert path.read_text(encoding="utf-8") == after


@pytest.mark.parametrize("content, size", [
    ("SCAN_SIZE = [2, 3]\nLIVE_POINT_MS = 123", "[2, 3]"), ("SCAN_SIZE = [2, 0]", "[5, 5]"),
    ("SCAN_SIZE = [2, ", "[5, 5]"), ("", "[5, 5]")])
def test_from_source_only_the_saved_scan_is_used(tmp_path, content, size):
    folder = tmp_path / settings.DATA_DIR.name
    folder.mkdir()
    (folder / "settings.toml").write_text(content, encoding="utf-8")
    code = ("from app import config; "
            "print(config.SCAN_SIZE, config.LIVE_POINT_MS, config.SETTINGS_ERROR)")
    out = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True,
                         env={**os.environ, "LOCALAPPDATA": str(tmp_path)}, timeout=60).stdout
    assert out.strip() == f"{size} 0 None"


def test_saving_a_setting_without_a_file_writes_the_whole_template(tmp_path):
    path = tmp_path / "new" / "settings.toml"
    save_setting("THEME", "dark", path)
    assert read_settings(path) == {"THEME": "dark"}
    assert "#SCAN_SIZE = " in path.read_text(encoding="utf-8")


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
    (folder / "settings.toml").write_text("LIVE_POINT_MS = 123", encoding="utf-8")
    code = ("import os, sys; sys.frozen = True\n"
            f"os.environ['LOCALAPPDATA'] = {str(tmp_path)!r}\n"
            "from app import config; print(config.LIVE_POINT_MS, config.SETTINGS_ERROR)")
    out = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True,
                         text=True, timeout=60).stdout
    assert out.split() == ["123", "None"]


def test_full_requirements_include_the_app_ones():
    lines = (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines()
    assert "-r requirements-app.txt" in [line.strip() for line in lines]
