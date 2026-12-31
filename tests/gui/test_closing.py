"""Pressing the window's X ends the whole program, not only its window: the real
main.py runs as a program of its own, with no real hardware, and must exit."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[2]
TIMEOUT_S = 60  # it takes a few seconds; a slow PC must not fail the test

# Runs in the new process. argv: is the NI driver stuck, is the X pressed while loading
PROGRAM = """
import sys, time
stuck, while_loading = (arg == "True" for arg in sys.argv[1:])
sys.argv = ["main.py"]
import app.app as run_mod
import main
from PySide6.QtCore import QTimer

# No real hardware: a mouse on the only port, and drivers that find nothing
import app.gui.auto_loader as auto_loader
import app.gui.coolled.session as coolled
import app.gui.loading_screen as loading_screen
import app.gui.miodaq.device_panel as device_panel
import app.gui.timetagger.session as timetagger
import app.hardware.flipper as flipper
import app.hardware.miodaq as miodaq
from app.hardware.ports import Port

def find_devices(simulated=False):
    print("searching", flush=True)
    if stuck:
        time.sleep(300)  # as the NI driver without its NI Device Loader service
    return []

miodaq.driver_problem = lambda: None
device_panel.find_devices = find_devices
timetagger.list_taggers = lambda: []
coolled.find_ports = lambda: []
flipper.find_flippers = lambda: []
auto_loader.list_ports = lambda: [Port("USB port 1 (hub 1)", "Mouse", "")]
auto_loader.STEP_MS = 0
auto_loader.SEARCH_MS = 60_000 if while_loading else 100
loading_screen.SHOW_RESULT_MS = 0

class Window(run_mod.MainWindow):
    def load(self, app):
        for name in ("imaging", "generator", "scope", "tagger", "coolled", "flipper"):
            page = getattr(app, name + "_page")
            page.shutdown = lambda name=name, real=page.shutdown: (
                real(), print("shut down", name, flush=True))
        super().load(app)
        if while_loading:
            QTimer.singleShot(500, self.press_x)
        else:
            self.loading.done.connect(lambda: QTimer.singleShot(100, self.press_x))
            # Nothing was found, so the loading screen waits for the button
            app.loader.finished.connect(lambda *_: self.loading.open_button.click())

    def press_x(self):
        print("loading" if self.loading.isVisible() else "open", flush=True)
        self.close()  # what Windows' X does

run_mod.MainWindow = Window
main.main()
"""


@pytest.mark.parametrize("stuck, while_loading", [(False, False), (True, False), (True, True)],
                         ids=["normal", "driver stuck", "driver stuck, still loading"])
def test_pressing_x_ends_the_program(tmp_path, stuck, while_loading):
    env = {**os.environ, "QT_QPA_PLATFORM": "offscreen", "PYTHONPATH": str(ROOT),
           "LOCALAPPDATA": str(tmp_path),  # not the user's own theme and log
           "QT_FORCE_STDERR_LOGGING": "1"}  # without a console Qt hides its warnings
    try:
        result = subprocess.run(
            [sys.executable, "-c", PROGRAM, str(stuck), str(while_loading)],
            cwd=ROOT, env=env, capture_output=True, text=True, timeout=TIMEOUT_S)
    except subprocess.TimeoutExpired as err:
        pytest.fail(f"still running {TIMEOUT_S} s after it was started; it printed: {err.stdout}")
    assert result.returncode == 0, result.stderr
    assert "QThreadStorage" not in result.stderr
    assert result.stdout.split("\n")[:-1] == [
        "searching", "loading" if while_loading else "open",
        *(f"shut down {name}" for name in ("imaging", "generator", "scope", "tagger", "coolled",
                                             "flipper"))]
