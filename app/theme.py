"""
The app's colors, in two looks: a soft, grayish dark blue with muted accents,
and a light one with the same blues.

The theme switch at the top right of the window (app/gui/theme_switch.py)
chooses 'system' (the default: follow Windows' app mode), 'light' or 'dark',
and remembers the choice as THEME in settings.toml in the user data folder.

Used by the window (app/gui/style.py) and by the plots (PLOT_STYLE, and the
line colors in app/plotting). Change a color here to change it everywhere.
The colors below change when the look does, so read them as `theme.BLUE`
when drawing, not `from app.theme import BLUE` at import.
"""

import contextlib
import sys
import tomllib

from app.settings import DATA_DIR, SETTINGS_FILE, THEMES, save_setting

CHOICES = THEMES
CHOICE_FILE = SETTINGS_FILE
OLD_CHOICE_FILE = DATA_DIR / "theme.txt"  # where earlier versions kept it

DARK_COLORS = {
    # Surfaces
    "BACKGROUND": "#1a1f2e",
    "PANEL": "#222839",    # group boxes, plot area
    "FIELD": "#171b28",    # text and select boxes
    "BUTTON": "#2e364b",
    "HOVER": "#39435c",
    "BORDER": "#3b455e",
    # Text
    "TEXT": "#d3d8e4",
    "MUTED": "#9ca5ba",
    "DISABLED": "#727b91",
    "WARN": "#e39a94",
    "OK": "#8fc4a0",
    # Accents
    "ACCENT": "#7da2d6",
    "SELECTION": "#44648f",         # pressed buttons, selected text
    "SELECTED_TEXT": "#ffffff",     # on SELECTION
    "VIOLET": "#ab9bd0",
    # Plot lines (saved images use the stronger ones in PRINT_COLORS)
    "BLUE": "#7da2d6",
    "CORAL": "#d98a70",
    "GREEN": "#6dba7f",
    "DARK_GREEN": "#3c7a4e",
    "RED": "#cf6a6c",
    "GRAY": "#8089a0",
}

LIGHT_COLORS = {
    # Surfaces
    "BACKGROUND": "#eef1f6",
    "PANEL": "#f8f9fc",
    "FIELD": "#ffffff",
    "BUTTON": "#e2e7ef",
    "HOVER": "#d5dce8",
    "BORDER": "#c3cad8",
    # Text
    "TEXT": "#1f2533",
    "MUTED": "#5b6478",
    "DISABLED": "#9aa2b3",
    "WARN": "#b3261e",
    "OK": "#2a7a46",
    # Accents
    "ACCENT": "#2f62c4",
    "SELECTION": "#c2d4f2",
    "SELECTED_TEXT": "#1f2533",
    "VIOLET": "#6a4fb0",
    # Plot lines: already strong enough for a white background
    "BLUE": "#2f62c4",
    "CORAL": "#d1492e",
    "GREEN": "#2a8c46",
    "DARK_GREEN": "#1d5e31",
    "RED": "#c0282d",
    "GRAY": "#6b7385",
}

# The colors plots use: different from each other in each look, so a plot
# drawn in one look can be recolored to the other (qtbase.follow_theme)
PLOT_COLORS = ("BACKGROUND", "PANEL", "BORDER", "TEXT", "MUTED",
               "BLUE", "CORAL", "GREEN", "DARK_GREEN", "RED", "GRAY")

# The current look, set by use() (listed here for editors and linters)
CHOICE = "system"
IS_DARK = True
BACKGROUND = PANEL = FIELD = BUTTON = HOVER = BORDER = ""
TEXT = MUTED = DISABLED = WARN = OK = ""
ACCENT = SELECTION = SELECTED_TEXT = VIOLET = ""
BLUE = CORAL = GREEN = DARK_GREEN = RED = GRAY = ""
PLOT_STYLE: dict = {}
PRINT_COLORS: dict = {}

# The stronger line colors of a saved image, which has a white background
_PRINT_LINES = {"BLUE": "#2f62c4", "CORAL": "#d1492e", "GREEN": "#2a8c46", "RED": "#c0282d"}


def system_is_light():
    """Whether Windows is set to light mode for apps (dark if it can't tell)."""
    if sys.platform != "win32":
        return False
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                            r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize") as key:
            return winreg.QueryValueEx(key, "AppsUseLightTheme")[0] == 1
    except OSError:
        return False


def load_choice():
    """The saved choice, or 'system' if there is none."""
    choice = None
    with contextlib.suppress(OSError, ValueError):  # config.py reports a bad file
        choice = tomllib.loads(CHOICE_FILE.read_text(encoding="utf-8-sig")).get("THEME")
    if choice is None:
        with contextlib.suppress(OSError, ValueError):
            choice = OLD_CHOICE_FILE.read_text(encoding="utf-8").strip()
    return choice if choice in CHOICES else "system"


def save_choice(choice):
    with contextlib.suppress(OSError, ValueError):  # then it is just not remembered
        save_setting("THEME", choice, CHOICE_FILE)
        OLD_CHOICE_FILE.unlink(missing_ok=True)


def use(choice):
    """Make `choice` ('system', 'light' or 'dark') the current look: sets the
    colors below. Returns {old color: new color} for what is already drawn."""
    global CHOICE, IS_DARK, PLOT_STYLE, PRINT_COLORS
    if choice not in CHOICES:
        raise ValueError(f"theme must be one of {CHOICES}, not {choice!r}")
    old = colors()
    CHOICE = choice
    IS_DARK = choice == "dark" or (choice == "system" and not system_is_light())
    new = colors()
    globals().update(new)

    PLOT_STYLE = {  # matplotlib settings for the plots in the window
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
    PRINT_COLORS = {BACKGROUND: "#ffffff", PANEL: "#ffffff", TEXT: "#000000",
                    MUTED: "#000000", BORDER: "#cccccc"}
    if IS_DARK:  # the soft line colors are too pale on white
        PRINT_COLORS |= {new[name]: color for name, color in _PRINT_LINES.items()}

    return {old[name]: new[name] for name in new if old[name] != new[name]}


def colors():
    """{name: color} of the current look."""
    return dict(DARK_COLORS if IS_DARK else LIGHT_COLORS)


use(load_choice())
