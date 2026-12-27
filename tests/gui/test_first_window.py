"""
The first window, as Windows sees it: how soon it appears, and its taskbar icon.

main.py runs in a Python of its own, on the real screen (a window shows for a
moment), and is ended as soon as the window is drawn: before the rest of the app
is imported, and long before any device is connected.
"""

import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import pytest
from PySide6.QtGui import QIcon, QImage

from app.gui.startup import APP_ID, LOGO

pytestmark = pytest.mark.skipif(sys.platform != "win32", reason="the Windows taskbar")

ROOT = Path(__file__).resolve().parents[2]
MAX_START_S = 2.0  # about 0.7 s on a normal PC; importing the whole app first takes longer
STARTS = 3         # the fastest counts: the PC may be busy, or the files not cached yet

# Runs main.py up to the first window. Arguments: the folder for the results.
CHILD = r"""
import ctypes, json, os, sys, time
from ctypes import wintypes
from pathlib import Path

folder = Path(sys.argv.pop())
from app.gui.main_window import MainWindow
show_now = MainWindow.show_now

def show_and_report(window):
    show_now(window)
    drawn = time.time()
    from PySide6.QtGui import QImage
    user32, shell32 = ctypes.windll.user32, ctypes.windll.shell32
    user32.SendMessageW.restype = ctypes.c_void_p
    user32.SendMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
    user32.GetWindow.restype = wintypes.HWND
    user32.GetWindow.argtypes = [wintypes.HWND, wintypes.UINT]
    user32.GetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int]
    hwnd = int(window.winId())
    for name, kind in (("small", 0), ("big", 1)):
        icon = user32.SendMessageW(hwnd, 0x007F, kind, 0)  # WM_GETICON
        if icon:
            QImage.fromHICON(icon).save(str(folder / f"{name}.png"))
    user32.GetClassLongPtrW.restype = ctypes.c_void_p
    user32.GetClassLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int]
    for name, place in (("class_small", -34), ("class_big", -14)):  # GCLP_HICONSM, GCLP_HICON
        icon = user32.GetClassLongPtrW(hwnd, place)
        if icon:
            QImage.fromHICON(icon).save(str(folder / f"{name}.png"))
    app_id = ctypes.c_wchar_p()
    shell32.GetCurrentProcessExplicitAppUserModelID(ctypes.byref(app_id))
    (folder / "result.json").write_text(json.dumps({
        "drawn": drawn,
        # The window's own WS_VISIBLE, not IsWindowVisible: that is always false on the
        # lab PC, whose runner is a Windows service, so its desktop is never on a screen.
        "visible": bool(user32.GetWindowLongW(hwnd, -16) & 0x10000000),
        "owned": bool(user32.GetWindow(hwnd, 4)),                      # GW_OWNER
        "tool": bool(user32.GetWindowLongW(hwnd, -20) & 0x00000080),  # WS_EX_TOOLWINDOW
        "app_id": app_id.value}))
    os._exit(0)  # go no further: the app would connect the devices

MainWindow.show_now = show_and_report
import main
main.main()
"""


def start(folder):
    """Start the app up to its first window: what it reported, and `seconds`
    from starting Python until the window was drawn."""
    folder.mkdir()
    env = {**os.environ, "LOCALAPPDATA": str(folder)}  # not the user's own settings
    env.pop("QT_QPA_PLATFORM", None)  # the real screen, not offscreen (conftest.py)
    started = time.time()
    run = subprocess.run([sys.executable, "-c", CHILD, str(folder)], cwd=ROOT, env=env,
                         capture_output=True, text=True, timeout=60)
    result = folder / "result.json"
    assert run.returncode == 0 and result.exists(), run.stderr
    report = json.loads(result.read_text())
    return {**report, "seconds": report["drawn"] - started, "folder": folder}


@pytest.fixture(scope="module")
def starts(tmp_path_factory):
    folder = tmp_path_factory.mktemp("first_window")
    return [start(folder / str(i)) for i in range(STARTS)]


def test_the_first_window_appears_fast(starts):
    assert all(s["visible"] for s in starts)
    seconds = [round(s["seconds"], 2) for s in starts]
    assert min(seconds) < MAX_START_S, f"the starts took {seconds} s"


def test_the_window_has_its_own_taskbar_button(starts):
    window = starts[0]
    assert window["visible"] and not window["owned"] and not window["tool"]
    assert window["app_id"] == APP_ID, "otherwise it is grouped under Python, with its icon"


def pixels(image):
    image = image.convertToFormat(QImage.Format.Format_RGBA8888_Premultiplied)
    return np.array(image.constBits()).reshape(image.height(), image.width(), 4).astype(int)


# "small" is for small taskbar buttons; the class icons are what Windows shows
# while the app is too busy importing to answer it
@pytest.mark.parametrize("name", ["big", "small", "class_big", "class_small"])
def test_the_taskbar_icon_is_the_logo(starts, qapp, name):
    path = starts[0]["folder"] / f"{name}.png"
    assert path.exists(), "Windows has no icon for the window"
    icon = QImage(str(path))
    assert icon.width() == icon.height() >= 16
    logo = QIcon(str(LOGO)).pixmap(icon.size(), 1.0).toImage()
    shown, expected = pixels(icon), pixels(logo)
    assert expected[..., 3].max() == 255, "the logo itself is not empty"
    assert np.abs(shown - expected).mean() < 2, "of 255: the same picture"
