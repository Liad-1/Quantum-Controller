"""
The theme switch at the top right: it switches the whole app at once,
plots included, and remembers the choice.
"""

import numpy as np
import pytest
from matplotlib.colors import to_hex
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication

from app import theme
from app.gui.app import App
from app.gui.qtbase import PlotWidget
from app.plotting.ao_outputs import plot_ao_outputs
from app.settings import read_settings


@pytest.fixture
def window(qtbot):
    w = App()
    qtbot.addWidget(w)
    return w


def test_switch_is_at_the_top_right_of_every_tab(window):
    assert window.ui.tabs.cornerWidget(Qt.Corner.TopRightCorner) is window.theme_switch


@pytest.mark.parametrize("choice", ["light", "dark"])
def test_switching_recolors_the_window_and_plots(window, qtbot, choice):
    other = "dark" if choice == "light" else "light"
    colors = theme.LIGHT_COLORS if choice == "light" else theme.DARK_COLORS
    window.theme_switch.choose(other)
    plot = PlotWidget()  # never shown: hidden plots must follow too
    qtbot.addWidget(plot)
    ax = plot.figure.add_subplot()
    plot_ao_outputs(ax, np.zeros((10, 2)), clock_rate=10)

    window.theme_switch.choose(choice)

    assert theme.CHOICE == choice
    assert QApplication.instance().palette().window().color().name() == colors["BACKGROUND"]
    assert to_hex(plot.figure.get_facecolor()) == colors["BACKGROUND"]
    assert to_hex(ax.get_facecolor()) == colors["PANEL"]
    assert to_hex(ax.lines[0].get_color()) == colors["BLUE"]
    assert to_hex(ax.xaxis.label.get_color()) == colors["TEXT"]
    assert window.theme_switch.text().endswith(choice.title())


def test_choice_is_remembered(window, theme_file):
    window.theme_switch.choose("light")
    assert read_settings(theme_file) == {"THEME": "light"}
    assert theme.load_choice() == "light"


@pytest.mark.parametrize("content", ["", "THEME = 'purple'", "THEME = [1]", "THEME = "])
def test_unknown_saved_choice_means_system(theme_file, content):
    theme_file.write_text(content)
    assert theme.load_choice() == "system"


def test_choice_of_an_earlier_version_moves_to_the_settings(theme_file):
    old = theme.OLD_CHOICE_FILE
    old.write_text("dark")
    assert theme.load_choice() == "dark"
    theme.save_choice("light")
    assert theme.load_choice() == "light" and not old.exists()


def test_no_saved_choice_means_system(theme_file):
    assert not theme_file.exists()
    assert theme.load_choice() == "system"
