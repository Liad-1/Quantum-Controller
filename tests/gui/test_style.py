"""
The dark theme: plots are dark in the window and white when saved.
"""

import io

import numpy as np
import pytest
from matplotlib.colors import to_hex
from matplotlib.image import imread

from app.gui.qtbase import PlotWidget
from app.plotting.compare import GridPosition
from app.theme import BACKGROUND, TEXT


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
def test_saving_keeps_the_window_dark(plot, fmt):
    plot.canvas.print_figure(io.BytesIO(), format=fmt)
    assert to_hex(plot.figure.get_facecolor()) == BACKGROUND
    assert to_hex(plot.figure.axes[0].title.get_color()) == TEXT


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
