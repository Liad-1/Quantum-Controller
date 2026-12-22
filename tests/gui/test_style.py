"""
The theme: plots have the theme's colors in the window and are white when saved.
"""

import io

import numpy as np
import pytest
from matplotlib.colors import to_hex
from matplotlib.image import imread

from app.gui.qtbase import PlotWidget
from app.plotting.compare import GridPosition
from app import theme
from app.theme import DARK_COLORS, LIGHT_COLORS, PLOT_COLORS


@pytest.fixture
def plot(qtbot):
    widget = PlotWidget()
    qtbot.addWidget(widget)
    um = np.linspace(-1, 1, 5)
    grid = GridPosition(widget.figure, widget.canvas, um, um)
    grid.set_volts(0, 0)
    widget.canvas.draw()
    return widget


@pytest.mark.parametrize("fmt", ["png", "pdf", "svg"])
def test_saving_keeps_the_window_colors(plot, fmt):
    plot.canvas.print_figure(io.BytesIO(), format=fmt)
    assert to_hex(plot.figure.get_facecolor()) == theme.BACKGROUND
    assert to_hex(plot.figure.axes[0].title.get_color()) == theme.TEXT


def test_saved_image_is_dark_on_white(plot):
    def corner():
        return np.asarray(plot.canvas.buffer_rgba())[0, 0, :3].tolist()
    dark = corner()
    file = io.BytesIO()
    plot.canvas.print_figure(file, format="png")
    file.seek(0)
    image = imread(file)
    assert image[0, 0, :3].tolist() == [1, 1, 1]
    assert image[..., :3].sum(axis=2).min() < 0.1, "black text"
    plot.canvas.draw()
    assert corner() == dark != [255, 255, 255]


def test_both_looks_have_every_color():
    assert DARK_COLORS.keys() == LIGHT_COLORS.keys()


@pytest.mark.parametrize("colors", [DARK_COLORS, LIGHT_COLORS])
def test_plot_colors_can_be_told_apart(colors):
    """A switch of theme recolors plots by color, so no two may be the same."""
    plot_colors = [colors[name] for name in PLOT_COLORS]
    assert len(set(plot_colors)) == len(plot_colors)
    assert not set(DARK_COLORS[n] for n in PLOT_COLORS) & set(LIGHT_COLORS[n] for n in PLOT_COLORS)
