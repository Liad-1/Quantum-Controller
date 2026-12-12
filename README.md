This repo only accepts commits to main after all tests pass
It tests using live lab equipment on the lab-pc

## GUI

The GUI is Qt (PySide6). Run it with `python main.py`.

Panel layouts are Qt Designer files in `app/gui/ui/*.ui`. Edit them with
`pyside6-designer`, then regenerate the Python with `python tools/build_ui.py`
and commit both. Never edit the generated `ui_*.py` files by hand;
`tests/gui/test_ui_files.py` fails if they don't match their `.ui` files.

The GUI tests in `tests/gui/` run without a screen and never open real
hardware. The lab PC's venv needs everything in `requirements.txt`, including
PySide6, pymmcore-widgets and pytest-qt.
