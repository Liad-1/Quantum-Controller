This repo only accepts commits to main after all tests pass
It tests using live lab equipment on the lab-pc

## GUI

The GUI is Qt (PySide6). Run it with `python main.py`. It has two tabs:

- **Scan config**: pick a scan mode. It starts on a blank choice that shows the
  app's name. **Imaging** sets the myDAQ outputs by hand, and sends the scan
  signal while recording it back.
- **Instruments**: pick the myDAQ, Microscope or Time Tagger to connect and
  configure it.

`python main.py --debug` adds the **Signal Configuration** tab, which changes
the signal Imaging sends. Without it, that signal is the scan in `app/config.py`.
It also offers a simulated myDAQ and Time Tagger; without `--debug` the app only
uses real hardware.

The Time Tagger needs the Swabian Time Tagger software and
`pip install Swabian-TimeTagger`. The rest of the app runs without them.

Panel layouts are Qt Designer files in `app/gui/ui/*.ui`. Edit them with
`pyside6-designer`, then regenerate the Python with `python tools/build_ui.py`
and commit both. Never edit the generated `ui_*.py` files by hand;
`tests/gui/test_ui_files.py` fails if they don't match their `.ui` files.

The GUI tests in `tests/gui/` run without a screen and never open real
hardware. The lab PC's venv needs everything in `requirements.txt`, including
PySide6, pymmcore-widgets and pytest-qt.
