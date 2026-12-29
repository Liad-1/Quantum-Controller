"""
Settings and log of an installed copy of the app.

Run from source, the settings are simply app/config.py. An installed copy has
no config.py to edit, so it keeps its own files in
%LOCALAPPDATA%/Quantum Controller, which updates leave alone:

  settings.toml - the user's changes to the defaults in config.py. Written on
                  the first start with every setting commented out, so the
                  settings the user didn't change follow the app's updates.
  log.txt       - errors, as there is no console to show them.

The app itself saves some settings in settings.toml: the theme switch its choice,
as THEME (app/theme.py), and the Imaging page the scan, as SCAN_SIZE,
STEP_SIZE, EXPOSURE_MS and SCAN_PATTERN, and the Time Tagger inputs, as PHOTON_CHANNEL and
PULSE_CHANNEL. Only those are used when run from source too.
"""

import contextlib
import faulthandler
import math
import os
import re
import sys
import time
import tomllib
from pathlib import Path

INSTALLED = getattr(sys, "frozen", False)  # set by PyInstaller
DATA_DIR = Path(os.environ.get("LOCALAPPDATA") or Path.home()) / "Quantum Controller"
SETTINGS_FILE = DATA_DIR / "settings.toml"
LOG_FILE = DATA_DIR / "log.txt"
MAX_LOG_BYTES = 1_000_000  # then it becomes log.old.txt
WHERE = str(SETTINGS_FILE) if INSTALLED else "app/config.py"  # for error messages
SCAN_SETTINGS = ("SCAN_SIZE", "STEP_SIZE", "EXPOSURE_MS", "SCAN_PATTERN",  # set on the Imaging page
                 "PHOTON_CHANNEL", "PULSE_CHANNEL")
# Shortest: the mioDAQ's inputs record 10 samples per step, at most 1 MS/s
EXPOSURE_RANGE_MS = (0.01, 1000)
THEMES = ("system", "light", "dark")


class SettingsError(ValueError):
    """The settings file can't be used."""


# --- What a value may be: each returns True if it is fine -------------------------
def _number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _not_negative(v):
    return _number(v) and v >= 0


def _exposure(v):
    return _number(v) and EXPOSURE_RANGE_MS[0] <= v <= EXPOSURE_RANGE_MS[1]


def _com_port(v):
    return isinstance(v, str) and re.fullmatch(r"COM[1-9]\d*", v) is not None


def _channel(lowest):
    return lambda v: isinstance(v, int) and not isinstance(v, bool) and v >= lowest


def _pair(v):
    return isinstance(v, list) and len(v) == 2 and all(map(_number, v))


def _trigger(v):
    return _number(v) and 0 <= v <= 2.5


def _positive_pair(v):
    return _pair(v) and min(v) > 0


def _range(v):
    return _pair(v) and v[0] < v[1]


def _input_pair(v):
    """Two different analog inputs of a mioDAQ, ai0 to ai7 (differential:
    ai8 to ai15 are their - sides)."""
    return (isinstance(v, list) and len(v) == 2 and v[0] != v[1]
            and all(isinstance(n, int) and not isinstance(n, bool) and 0 <= n <= 7
                    for n in v))


def _text(v):
    return isinstance(v, str) and bool(v.strip())


def _one_of(*choices):
    return lambda v: v in choices


# name: (check, what it must be, explanation, example if the default is None)
SETTINGS = {
    "SCAN_CENTER": (_pair, "two numbers", "Center of the scan, X and Y (um)", None),
    "SCAN_SIZE": (_positive_pair, "two positive numbers", "Size of the scan, X and Y (um)", None),
    "STEP_SIZE": (_positive_pair, "two positive numbers", "Pixel size, X and Y (um)", None),
    "SCALE": (_positive_pair, "two positive numbers",
              "Mirror calibration, X and Y (um per volt); depends on the objective", None),
    "RASTER_DIRECTION": (_one_of("x", "y"), "'x' or 'y'", "Fast axis: 'x' or 'y'", None),
    "SCAN_PATTERN": (_one_of("raster", "serpentine"), "'raster' or 'serpentine'",
                     "'raster' (every line same direction) or 'serpentine' (alternating)", None),
    "SCAN_TYPE": (_one_of("matrix", "vector"), "'matrix' or 'vector'",
                  "'matrix' (2D) or 'vector' (one line)", None),
    "EXPOSURE_MS": (_exposure, "a number from {:g} to {:g}".format(*EXPOSURE_RANGE_MS),
                    "Exposure time per pixel (ms): how long each step of the scan is held", None),
    "LIVE_POINT_MS": (_not_negative, "0 or a positive number",
                      "Live view: time each point is shown (ms); 0 = real time", None),
    "MIODAQ_DEVICE": (_text, "a name in quotes", "Name in NI MAX of the mioDAQ to select by default", None),
    "MIODAQ_INPUTS": (_input_pair, "two different whole numbers from 0 to 7",
                      "mioDAQ analog inputs that record ao0 and ao1 (e.g. [6, 7] = ai6, ai7)",
                      None),
    "PHOTON_CHANNEL": (_channel(0), "a whole number, 0 or more",
                       "Time Tagger input of the photon detector in Imaging; 0 = no image", None),
    "PULSE_CHANNEL": (_channel(1), "a whole number, 1 or more",
                      "Time Tagger input that gets the mioDAQ's pulse at every step", None),
    "PULSE_TRIGGER_V": (_trigger, "a number from 0 to 2.5",
                        "Trigger level of PULSE_CHANNEL (V), set when the Time Tagger connects", None),
    "STEP_PULSE_LINE": (_text, "a digital line in quotes",
                        "mioDAQ digital output that pulses at every step of an Imaging scan", None),
    "MM_CONFIG": (_text, "a path in single quotes",
                  "Micro-Manager configuration file of the microscope", None),
    "SHUTTER_PORT": (_com_port, "a COM port in quotes, e.g. 'COM5'",
                     "COM port of the Uniblitz shutter driver (it can't be found by itself)", None),
    "MM_PATH": (_text, "a path in single quotes",
                "Folder with the Micro-Manager drivers; leave out to use the app's own",
                r"C:\Program Files\Micro-Manager-2.0"),
    "FOCUS_Z_RANGE": (_range, "two numbers, the smaller one first",
                      "Safety limit on focus moves, lowest and highest (um); "
                      "leave out for the microscope's own limits", [0, 100]),
    # Not in config.py: read and saved by theme.py
    "THEME": (_one_of(*THEMES), "'system', 'light' or 'dark'",
              "Look of the app: 'system' (as Windows), 'light' or 'dark'; "
              "set by the switch at the top right", "system"),
}


def template(defaults):
    """The settings file of a new installation: every setting, commented out."""
    lines = ["# Quantum Controller settings",
             "# To change one, remove the # in front of it and edit the value.",
             "# Restart the app afterwards. Delete this file to start over.", ""]
    for name, (_check, _must_be, explanation, example) in SETTINGS.items():
        value = defaults[name] if defaults.get(name) is not None else example
        # Single quotes: backslashes in paths are kept as they are
        text = f"'{value}'" if isinstance(value, str) else str(value)
        lines += [f"# {explanation}", f"#{name} = {text}", ""]
    return "\n".join(lines)


def read_settings(path):
    """{name: value} of the settings in the file. Raises SettingsError."""
    try:
        values = tomllib.loads(Path(path).read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as err:  # ValueError: not TOML, or not UTF-8
        raise SettingsError(f"Can't read the settings file:\n{path}\n\n{err}") from err
    problems = []
    for name, value in values.items():
        if name not in SETTINGS:
            problems.append(f"{name}: there is no such setting")
        elif not SETTINGS[name][0](value):
            problems.append(f"{name} must be {SETTINGS[name][1]}, not {value!r}")
    if problems:
        raise SettingsError(f"Please correct the settings file:\n{path}\n\n"
                            + "\n".join(problems))
    return values


def apply_settings(config, path=SETTINGS_FILE):
    """
    Replace the defaults in `config` (a dict) by the user's settings, and write
    the settings file if there is none. Returns the error, or None: config.py
    is imported before there is a window to show it in. On an error no
    setting is changed.
    """
    path = Path(path)
    if not path.exists():
        with contextlib.suppress(OSError):  # the app works without it
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(template(config), encoding="utf-8")
        return None
    try:
        config.update(read_settings(path))
    except SettingsError as err:
        return err
    return None


def apply_saved_scan(config, path=None):
    """Run from source: replace only the scan in `config` (a dict) by the one saved
    by the Imaging page. A file or value that can't be used is ignored."""
    try:
        values = tomllib.loads(Path(path or SETTINGS_FILE).read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return
    for name in SCAN_SETTINGS:
        if name in values and SETTINGS[name][0](values[name]):
            config[name] = values[name]


def save_setting(name, value, path=None):
    """Set one setting (text, or a list of numbers) in the settings file and leave
    the rest of it as it is. Raises OSError or ValueError (not UTF-8) if that
    can't be done."""
    path = Path(path or SETTINGS_FILE)
    if path.exists():
        text = path.read_text(encoding="utf-8-sig")
    else:
        from app import config  # not at the top: config.py imports this module
        text = template(vars(config))
    line = f"{name} = '{value}'" if isinstance(value, str) else f"{name} = {value}"
    # The line in use (a list may span several), else the commented one
    for start, old in (("[ \t]*", r"(?:[ \t]*\[[^\]]*\])?.*"), ("#[ \t]*", ".*")):
        text, found = re.subn(rf"(?m)^{start}{name}[ \t]*={old}$", line, text, count=1)
        if found:
            break
    else:
        text = f"{text.rstrip()}\n\n{line}\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    new = path.with_suffix(".tmp")  # never leaves a half-written settings file
    new.write_text(text, encoding="utf-8")
    new.replace(path)


def start_log(version, path=LOG_FILE):
    """Without a console, send everything printed (errors too) to the log file."""
    if sys.stderr is not None:
        return
    path = Path(path)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and path.stat().st_size > MAX_LOG_BYTES:
            with contextlib.suppress(OSError):  # in use by another copy of the app
                path.replace(path.with_suffix(".old.txt"))
        log = open(path, "a", encoding="utf-8", buffering=1, errors="replace")
    except OSError:
        return
    sys.stdout = sys.stderr = log
    print(f"\n--- Quantum Controller {version}, {time.strftime('%Y-%m-%d %H:%M:%S')}")
    faulthandler.enable(log)  # crashes inside a driver
