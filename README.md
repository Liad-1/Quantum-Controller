This repo only accepts commits to master after all tests pass
It tests using live lab equipment on the lab-pc

## GUI

The GUI is Qt (PySide6). Run it with `python main.py`. It has two tabs:

- **Scan config**: pick a scan mode. It starts on a blank choice that shows the
  app's name. **Imaging** sets the myDAQ outputs by hand, and sends the scan
  signal while recording it back. **G2** and **Lifetime** are
  still empty pages.
- **Instruments**: pick the myDAQ, NikonTE2000 (microscope) or Time Tagger to connect and
  configure it. **Laser** is an empty page until a model is chosen, so scans that
  need it are offline.

`python main.py --debug` adds the **Signal Configuration** tab, which changes
the signal Imaging sends. Without it, that signal is the scan in `app/config.py`.

At start-up the app tries to connect every instrument. A scan is shown as online
if every role it needs (`SCAN_REQUIREMENTS` in `app/config.py`) has at least one
available device, and offline otherwise, until the app is restarted. With `--debug`, the **Devices** tab
lists what was found instead.

`--debug` also offers a simulated myDAQ and Time Tagger; without `--debug` the app only
uses real hardware.

The Time Tagger needs the Swabian Time Tagger software, for its USB driver, and
the `Swabian-TimeTagger` package, which is in `requirements.txt`. The rest of the
app runs without them.

Panel layouts are Qt Designer files in `app/gui/ui/*.ui`. Edit them with
`pyside6-designer`, then regenerate the Python with `python tools/build_ui.py`
and commit both. Never edit the generated `ui_*.py` files by hand;
`tests/gui/test_ui_files.py` fails if they don't match their `.ui` files.

The colors of the window and the plots are in `app/theme.py`. Plots are dark in
the window but saved with a white background.

### Installed copies

There is no installer yet, but the app is ready for one. An installed copy keeps
`settings.toml` (the user's changes to `app/config.py`) and `log.txt` (errors) in
`%LOCALAPPDATA%\Quantum Controller`; see `app/settings.py`. A new setting in
`config.py` that users may change must be added to `SETTINGS` there. The version is
in `app/__init__.py`, and `requirements-app.txt` lists only what the app needs to run.

The GUI tests in `tests/gui/` run without a screen and never open real
hardware. The lab PC's venv needs everything in `requirements.txt`, including
PySide6, pymmcore-widgets and pytest-qt.
