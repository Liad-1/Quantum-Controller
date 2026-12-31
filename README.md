This repo only accepts commits to master after all tests pass
It tests using live lab equipment on the lab-pc

Before that, every `git push` from your own PC runs the software tests on the
pushed commit (`tools/pre_push.ps1`). If any fails, nothing is pushed. Install
the hook once per clone:

    powershell -ExecutionPolicy Bypass -File tools\pre_push.ps1 -Install

`git push --no-verify` skips it for one push.

To try the app as the lab PC builds it, run `tools\build_app.cmd`. It builds
this folder, including uncommitted changes, with PyInstaller, and points the
**Quantum Controller** shortcut on your desktop at the build.

## GUI

The GUI is Qt (PySide6). Run it with `python main.py`. It has two tabs:

- **Scan config**: pick a scan mode. It starts on a blank choice that shows the
  app's name. **Imaging** sets the size and step of the scan, the exposure time per pixel and whether the scan is serpentine (every other line backwards) (remembered for
  the next start), sets the mioDAQ outputs by hand, and sends the scan
  signal while recording it back. With a Time Tagger connected it also counts the photons of each
  pixel and shows them as an image while the scan runs. At every step of the scan (once per pixel) the mioDAQ also
  sends a short pulse on a digital output, `port0/line0` (`STEP_PULSE_LINE` in `app/config.py`), which marks
  the pixels for the Time Tagger: wire it to one Time Tagger input and the photon detector to another,
  and choose both under **Photon image** (**Pulse channel**, **Photon channel**; Off: no image). Their
  trigger levels are set in **Instruments** > Time Tagger; the pulse channel starts at `PULSE_TRIGGER_V`
  (`app/config.py`), above the interference on its wire. **G2** and **Lifetime** are
  still empty pages.
- **Instruments**: pick the Waveform Generator (a mioDAQ: its analog
  waves and digital lines), NikonTE2000 (microscope), Time Tagger, Light Source
  or Flipper Mirrors to connect and configure it. **Light Source** has its own select box of light
  sources; for now it has only the **CoolLED pE-4000** (LEDs, their intensity and
  wavelength, the analogue inputs, the rear outputs E-H and the Control Pod lock).
  The pE-4000 needs CoolLED's USB driver, and the app turns its LEDs off on closing.
  Closing the app also closes the microscope's shutter and turns its lamp off; **Disconnect** leaves both as they are.
  **Flipper Mirrors** lists every Thorlabs flipper mirror (MFF series) plugged in, each with a button that
  shows its position (gray hexagon: 0, green: 1) and flips it. **Scan for mirrors** looks again after one is
  plugged in or removed. They need Thorlabs' USB driver, which is installed with Kinesis; close Kinesis before
  using them here. Connecting and closing the app never move a mirror.

`python main.py --debug` sets the Waveform Generator's analog outputs with the
signal configuration (scan pattern, raster and serpentine scans per channel, a
test plot), which also changes the signal Imaging sends. Without it, that signal
is the scan in `app/config.py`, with the size, step, exposure time and pattern set on the Imaging page. Those are saved in
`settings.toml` (`SCAN_SIZE`, `STEP_SIZE`, `EXPOSURE_MS`, `SCAN_PATTERN`, `PHOTON_CHANNEL`, `PULSE_CHANNEL`) in the user data folder, and replace the ones in `config.py`
also when run from source; delete these lines there to go back to `config.py`.

At start-up the window opens at once with a loading panel, which goes through the PC's ports one by
one (COM ports and USB devices): it shows the port, what is plugged in, and
whether that was skipped (not a device the app supports) or loaded. Once
every supported device is loaded, the tabs take its place. If any is missing, the panel stays and
names it, until you press **Open the app now** (also possible earlier, while loading goes on). The
supported devices, and how each is recognized, are in `SUPPORTED` in
`app/gui/auto_loader.py`. No instrument is tied to a port name:
USB devices report what they are, and on each RS-232 port (also behind a general USB adapter) the app
asks whether the microscope is there, until it answers. Nothing is sent to other USB devices. Only the
shutter's port has to be set (`SHUTTER_PORT` in `app/config.py` or `settings.toml`, COM5), as its driver can't
answer. A device that no port showed is also looked for
through its own driver, for up to 3 s before the panel lists it as not loaded; the search then goes on in the background.

A scan is shown as online if every role it needs (`SCAN_REQUIREMENTS` in `app/config.py`) has at least one
available device, and offline otherwise, until the app is restarted. With `--debug`, the **Devices** tab
lists what was found instead.

`--debug` also offers a simulated mioDAQ, Time Tagger, pE-4000 and two flipper mirrors; without `--debug` the app only
uses real hardware.

At start-up the app checks that the PC has the NI-DAQmx driver
(`driver_problem()` in `app/hardware/miodaq.py`). If it is missing, the app
still opens: the Waveform Generator page and Imaging's panels are greyed out,
with a red message saying why. With `--debug` the simulated device still works.

The Time Tagger needs the Swabian Time Tagger software, for its USB driver, and
the `Swabian-TimeTagger` package, which is in `requirements-app.txt`. The rest of the
app runs without them.

Panel layouts are Qt Designer files in `app/gui/ui/*.ui`. Edit them with
`pyside6-designer`, then regenerate the Python with `python tools/build_ui.py`
and commit both. Never edit the generated `ui_*.py` files by hand;
`tests/gui/test_ui_files.py` fails if they don't match their `.ui` files.

The colors of the window and the plots are in `app/theme.py`, in a dark and a
light look. The switch at the top right of the window chooses System (follow
Windows, the default), Light or Dark; it applies at once and is remembered in
`settings.toml` (`THEME`) in the user data folder. Plots are saved with a white background
either way. Code that draws reads the colors as `theme.BLUE` when it draws, so
it follows a switch.

### Installed copies

For every new master commit, the lab PC builds the app with PyInstaller
(`tools/QuantumController.spec`, run by `.github/workflows/build-exe.yml`) into
`C:\ProgramData\Quantum Controller`. It then points the **Quantum Controller**
shortcut on the desktop at the new build. The workflow describes the one-time
setup. An installed copy keeps `settings.toml` (the user's changes to
`app/config.py`, the scan size, step, exposure time and pattern, and the theme) and `log.txt` (errors) in `%LOCALAPPDATA%\Quantum Controller`;
see `app/settings.py`. A new setting in
`config.py` that users may change must be added to `SETTINGS` there. The version is
in `app/__init__.py`, and `requirements-app.txt` lists only what the app needs to run.

The GUI tests in `tests/gui/` run without a screen and never open real
hardware. Only `test_first_window.py` shows the app's first window for a moment, to
check its taskbar icon and that it appears within 2 seconds. The lab PC's venv needs everything in `requirements.txt`, which
includes `requirements-app.txt` and adds pytest-qt, pytest and PyInstaller.
