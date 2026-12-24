"""
The app-wide look: the colors of app/theme.py applied to Qt.

The palette colors everything, including dialogs, matplotlib's toolbar and the
mm_widgets controls; the stylesheet adds the shapes and the status colors
behind qtbase.set_status.

set_theme switches the look while the app runs: widgets that keep colors of
their own (the plots, the properties table) define follow_theme(), which
apply_style calls on every widget, shown or not.
"""

import sys
from functools import partial
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPalette

from app import theme

STYLE = "Fusion"  # the Qt style that follows the palette fully
ASSETS = (Path(__file__).parent / "assets").as_posix()

# {NAME} is a color of app/theme.py; {{ }} are the stylesheet's own braces
STYLESHEET_TEMPLATE = """
QTabWidget::pane {{ border: none; border-top: 1px solid {BORDER}; }}
QTabBar::tab {{
    color: {MUTED}; background: transparent;
    padding: 8px 16px; border: none; border-bottom: 2px solid transparent;
}}
QTabBar::tab:hover {{ color: {TEXT}; }}
QTabBar::tab:selected {{ color: {TEXT}; border-bottom-color: {ACCENT}; }}

QGroupBox {{
    background: {PANEL}; border: 1px solid {BORDER}; border-radius: 8px;
    margin-top: 20px; padding-top: 4px;
}}
QGroupBox::title {{
    subcontrol-origin: margin; subcontrol-position: top left;
    left: 2px; color: {TEXT};
}}
QGroupBox::title:disabled {{ color: {DISABLED}; }}

QPushButton {{
    background: {BUTTON}; border: 1px solid {BORDER}; border-radius: 5px; padding: 4px 10px;
}}
QPushButton:hover {{ background: {HOVER}; }}
QPushButton:focus {{ border-color: {ACCENT}; }}
QPushButton:pressed {{ background: {SELECTION}; color: {SELECTED_TEXT}; }}
QPushButton:disabled {{ color: {DISABLED}; background: transparent; }}

QLineEdit, QComboBox {{
    background: {FIELD}; border: 1px solid {BORDER}; border-radius: 5px; padding: 3px 6px;
}}
QLineEdit:focus, QComboBox:focus {{ border-color: {ACCENT}; }}
QLineEdit:disabled, QComboBox:disabled {{ color: {DISABLED}; background: transparent; }}
QComboBox::drop-down {{ border: none; width: 22px; }}
QComboBox::down-arrow {{ image: url("{ASSETS}/chevron.svg"); width: 12px; height: 12px; }}

QCheckBox::indicator, QRadioButton::indicator {{
    width: 14px; height: 14px; background: {FIELD}; border: 1px solid {MUTED};
}}
QCheckBox::indicator {{ border-radius: 3px; }}
QRadioButton::indicator {{ border-radius: 8px; }}
QCheckBox::indicator:hover, QRadioButton::indicator:hover {{ border-color: {ACCENT}; }}
QCheckBox::indicator:checked {{
    background: {ACCENT}; border-color: {ACCENT}; image: url("{ASSETS}/check.svg");
}}
QRadioButton::indicator:checked {{
    border-color: {ACCENT};
    background: qradialgradient(cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5,
                                stop:0 white, stop:0.4 white, stop:0.5 {ACCENT}, stop:1 {ACCENT});
}}
QCheckBox::indicator:disabled, QRadioButton::indicator:disabled {{
    background: transparent; border-color: {DISABLED};
}}
QCheckBox::indicator:checked:disabled {{ background: {DISABLED}; }}
QRadioButton::indicator:checked:disabled {{
    background: qradialgradient(cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5,
                                stop:0 {DISABLED}, stop:0.4 {DISABLED},
                                stop:0.5 transparent, stop:1 transparent);
}}

/* No background here: matplotlib picks dark or light toolbar icons from it */
QToolBar {{ border: none; }}
QToolButton:checked {{ background: {SELECTION}; border-radius: 4px; }}
QToolButton#themeSwitch {{ color: {MUTED}; padding: 4px 8px; margin: 2px 6px 2px 0; }}
QToolButton#themeSwitch:hover {{ color: {TEXT}; background: {HOVER}; border-radius: 5px; }}
QHeaderView::section {{
    color: {MUTED}; background: {PANEL}; padding: 5px 8px;
    border: none; border-bottom: 1px solid {BORDER};
}}
QToolTip {{ color: {TEXT}; background: {PANEL}; border: 1px solid {BORDER}; }}

/* Labels with the dynamic property "status", see qtbase.set_status */
QLabel[status="muted"] {{ color: {MUTED}; }}
QLabel[status="warn"]  {{ color: {WARN}; }}
QLabel[status="ok"]    {{ color: {OK}; }}
"""


def make_stylesheet():
    return STYLESHEET_TEMPLATE.format(**theme.colors(), ASSETS=ASSETS)


def make_palette():
    t = theme
    role = QPalette.ColorRole
    palette = QPalette(QColor(t.BUTTON), QColor(t.BACKGROUND))
    for r, color in {
            role.WindowText: t.TEXT, role.Text: t.TEXT, role.ButtonText: t.TEXT,
            role.ToolTipText: t.TEXT, role.PlaceholderText: t.DISABLED,
            role.Base: t.FIELD, role.AlternateBase: t.PANEL, role.ToolTipBase: t.PANEL,
            role.Highlight: t.SELECTION, role.HighlightedText: t.SELECTED_TEXT,
            role.Accent: t.ACCENT, role.Link: t.ACCENT, role.LinkVisited: t.VIOLET}.items():
        palette.setColor(r, QColor(color))
    for r in (role.WindowText, role.Text, role.ButtonText):
        palette.setColor(QPalette.ColorGroup.Disabled, r, QColor(t.DISABLED))
    return palette


def apply_style(app):
    """The current look (app/theme.py) on the whole app."""
    hints = app.styleHints()
    if theme.CHOICE == "system":
        hints.unsetColorScheme()  # title bars follow Windows, and so does colorSchemeChanged
    else:
        hints.setColorScheme(Qt.ColorScheme.Dark if theme.IS_DARK else Qt.ColorScheme.Light)
    # For what is drawn from now on. Not imported here: it is slow, and the loading
    # screen is styled before it is needed (qtbase sets the same when it imports it)
    if matplotlib := sys.modules.get("matplotlib"):
        matplotlib.rcParams.update(theme.PLOT_STYLE)
    app.setPalette(make_palette())
    app.setStyleSheet(make_stylesheet())
    for widget in app.allWidgets():
        follow = getattr(widget, "follow_theme", None)
        if callable(follow):
            follow()
    if not app.property("followsWindows"):
        hints.colorSchemeChanged.connect(partial(_windows_changed, app))
        app.setProperty("followsWindows", True)


def set_theme(app, choice):
    """Switch to `choice` ('system', 'light' or 'dark') now, and remember it."""
    theme.use(choice)
    theme.save_choice(choice)
    apply_style(app)


def _windows_changed(app, _scheme):
    """Windows' app mode changed: follow it if the choice is 'system'."""
    if theme.CHOICE == "system" and theme.system_is_light() == theme.IS_DARK:
        theme.use("system")
        apply_style(app)
