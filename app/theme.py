"""
The app's colors: a soft, grayish dark blue with muted accents, easy on the eyes.

Used by the window (app/gui/style.py) and by the plots (PLOT_STYLE, and the
line colors in app/plotting). Change a color here to change it everywhere.
"""

# Surfaces
BACKGROUND = "#1a1f2e"
PANEL = "#222839"    # group boxes, plot area
FIELD = "#171b28"    # text and select boxes
BUTTON = "#2e364b"
HOVER = "#39435c"
BORDER = "#3b455e"

# Text
TEXT = "#d3d8e4"
MUTED = "#9ca5ba"
DISABLED = "#727b91"
WARN = "#e39a94"
OK = "#8fc4a0"

# Accents
ACCENT = "#7da2d6"
SELECTION = "#44648f"  # behind white text
VIOLET = "#ab9bd0"

# Plot lines (saved images use the stronger ones in PRINT_COLORS)
BLUE = ACCENT
CORAL = "#d98a70"
GREEN = "#6dba7f"
DARK_GREEN = "#3c7a4e"
RED = "#cf6a6c"
GRAY = "#8089a0"

# matplotlib settings for the plots in the window
PLOT_STYLE = {
    "figure.facecolor": BACKGROUND,
    "axes.facecolor": PANEL,
    "axes.edgecolor": MUTED,
    "axes.labelcolor": TEXT,
    "axes.titlecolor": TEXT,
    "text.color": TEXT,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "grid.color": GRAY,
    "legend.edgecolor": BORDER,
}

# What replaces those colors in a saved image, which has a white background
PRINT_COLORS = {
    BACKGROUND: "#ffffff",
    PANEL: "#ffffff",
    TEXT: "#000000",
    MUTED: "#000000",
    BORDER: "#cccccc",
    BLUE: "#2f62c4",  # the soft line colors are too pale on white
    CORAL: "#d1492e",
    GREEN: "#2a8c46",
    RED: "#c0282d",
}
