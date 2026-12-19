"""
The Qt GUI. Importing app.gui pins every Qt user (matplotlib, qtpy in
pymmcore-plus) to PySide6, so they never pick another installed binding.
"""

import os

os.environ.setdefault("QT_API", "pyside6")
