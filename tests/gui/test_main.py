"""app/app.py and main_window.py: one window, which shows the loading panel first
and the app in its place when that is done. Without the NI driver the app still
opens, and says why the waveform generator can't be used."""

import sys
import threading

import pytest
from PySide6.QtCore import QObject, QThreadPool, Signal
from PySide6.QtWidgets import QApplication, QMainWindow

import app.app as run_mod
import app.gui.app as app_mod
import main
from app.gui.qtbase import Worker


class FakeLoader(QObject):
    ports_listed, finished = Signal(int), Signal(list, list)
    row_added, row_changed = Signal(str, str), Signal(int, str, str)
    started = False

    def start(self):
        self.started = True

    def stop(self):
        pass


class FakeApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.loader, self.closed = FakeLoader(self), 0

    def closeEvent(self, event):
        self.closed += 1
        super().closeEvent(event)


@pytest.fixture
def window(qtbot):
    w = run_mod.MainWindow()
    qtbot.addWidget(w)
    w.show_now()
    return w


def test_the_app_takes_the_place_of_the_loading_panel(window):
    assert window.loading.isVisible()
    app = FakeApp()
    window.load(app)
    assert app.loader.started
    assert window.loading.isVisible() and not app.isVisible()
    window.loading.open_button.click()
    assert app.isVisible() and not window.loading.isVisible()
    assert app.window() is window
    assert [w for w in QApplication.topLevelWidgets() if w.isVisible()] == [window]


@pytest.mark.parametrize("still_loading", [True, False])
def test_closing_the_window_shuts_the_app_down(window, still_loading):
    app = FakeApp()
    window.load(app)
    if not still_loading:
        window.loading.open_button.click()
    window.close()
    assert app.closed == 1


def test_missing_driver_still_opens_the_app(qapp, qtbot, errors, monkeypatch, driver_problem):
    monkeypatch.setattr(sys, "argv", ["main.py"])
    driver_problem("The NI-DAQmx driver is not installed.")
    windows, apps = [], []

    class Window(run_mod.MainWindow):
        def __init__(self):
            super().__init__()
            qtbot.addWidget(self)
            windows.append(self)

    class App(app_mod.App):  # the real one, but it connects nothing
        def __init__(self, **kwargs):
            assert windows[0].isVisible(), "already there while the app is built"
            super().__init__(**kwargs)
            self.loader = FakeLoader(self)
            apps.append(self)
    monkeypatch.setattr(run_mod, "MainWindow", Window)
    monkeypatch.setattr(app_mod, "App", App)
    monkeypatch.setattr(qapp, "exec", lambda: 0)

    with pytest.raises(SystemExit) as stopped:
        main.main()

    assert stopped.value.code == 0
    assert errors == []
    assert apps[0].loader.started
    label = apps[0].generator_page.problem_label
    assert "The NI-DAQmx driver is not installed." in label.text()
    assert not apps[0].generator_page.ui.generator.isEnabled()


def test_a_stuck_driver_does_not_keep_the_program_running(qapp, monkeypatch):
    monkeypatch.setattr(run_mod, "EXIT_WAIT_MS", 50)
    ended = []

    def end(code):  # as the real one: does not return
        ended.append(code)
        raise KeyboardInterrupt
    monkeypatch.setattr(run_mod, "_end_process", end)
    answer = threading.Event()
    Worker(answer.wait).start()
    try:
        with pytest.raises(KeyboardInterrupt):
            run_mod.leave(0)
        assert ended == [0]
    finally:
        answer.set()
        assert QThreadPool.globalInstance().waitForDone(5000)
    with pytest.raises(SystemExit):  # nothing running: the normal way out
        run_mod.leave(0)
    assert ended == [0]
