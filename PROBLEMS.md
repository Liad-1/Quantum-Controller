# TODO

Add an option to keep the app running in the background on this pc. The background session will keep all instruments connected so we dont have to wait each time for all of them to connect. should be shared between versions.

Make an option to see only the writeable attributes of the microscope on its tab on the right, and make it the default.

Fix the voltage checkbox in the lamp because it ignores the values in it.

# Known problems

From a review of the whole project on 2026-12-30 (commit `3d5c63c`, plus the uncommitted
removal of `LIVE_POINT_MS`). It also checked the earlier list again. No lab hardware was
used. The tests that need no hardware all pass.

**Reproduced** means the problem was triggered without hardware. **From code**
means it was found by reading the code and still needs confirming. Fixed problems are
removed from this list, and the rest are numbered again from 1.

## Fix first

### 1. Focus has no limit set in the app

- **Where:** `FOCUS_Z_RANGE` in [config.py](app/config.py)
- **Status:** from code
- **Problem:** it is `None`, so only the adapter's own limits apply, if it has
  any. A mistyped position could drive the objective into the sample. The Perfect
  Focus offset has no setting for a limit at all, and turning the nosepiece does not
  lower the focus first.
- **Fix:** set a safe range. Someone who knows the setup has to choose it.

### 2. The first pixel of each line is counted while the mirror still moves

- **Where:** `step_pulses` and `find_steps` in [miodaq.py](app/hardware/miodaq.py),
  `generate_raster_waveform` in [raster.py](app/waveforms/raster.py)
- **Status:** pulse position reproduced; the effect on the image is from code
- **Problem:** each line starts with an extra sample that gives the mirror time to
  settle. The pulse comes at the start of that sample, not after it, so the Time
  Tagger counts the first pixel during the jump back from the end of the last line.
  Its photons partly come from other places. Short exposure times suffer most.
- **Fix:** for the first pixel of a line, send the pulse one sample later, and expect
  it there in [photon_panel.py](app/gui/imaging/photon_panel.py) too.

### 3. A former pulse channel keeps its high trigger level

- **Where:** `set_pulse_trigger` in [session.py](app/gui/timetagger/session.py),
  `_set_pulse_channel` in [photon_panel.py](app/gui/imaging/photon_panel.py)
- **Status:** reproduced with the simulated Time Tagger
- **Problem:** choosing a pulse channel sets it to `PULSE_TRIGGER_V` (1.25 V), but the
  channel used before stays at 1.25 V. If the detector is then put on it, for example
  after swapping the two channels, smaller photon pulses are missed without a warning.
- **Fix:** put back the old channel's own level when the pulse channel changes.

## Robustness

### 4. Hardware calls can freeze the window

- **Where:** `_sync_grid` in [loopback_panel.py](app/gui/imaging/loopback_panel.py),
  `connect_device` in [device_panel.py](app/gui/miodaq/device_panel.py),
  [device_widgets_panel.py](app/gui/microscope/device_widgets_panel.py)
- **Status:** from code (the turret case is documented there)
- **Problem:** the mioDAQ is read on the GUI thread every 200 ms, and a read that gets
  no data waits about 5 s before it fails. Connecting the mioDAQ (about 1 s) and
  turret moves also run on the GUI thread, and block it until they finish.
- **Fix:** move these calls to a background `Worker`.

### 5. Disconnecting hides a failure to set the outputs to 0 V

- **Where:** `_close_dc_task` in [miodaq.py](app/hardware/miodaq.py)
- **Status:** reproduced with a fake device
- **Problem:** if writing 0 V fails on Disconnect or when the app closes, the error is
  dropped. The status says "Not connected", although the outputs may still be at the
  last voltage. After a failed scan the user does get this warning.
- **Fix:** let `close()` raise the error once the task is closed. The Waveform
  Generator page already shows errors from closing.

### 6. A lost Time Tagger, pE-4000 or microscope still shows as connected

- **Where:** [timetagger/session.py](app/gui/timetagger/session.py),
  [coolled/session.py](app/gui/coolled/session.py),
  [microscope/session.py](app/gui/microscope/session.py)
- **Status:** reproduced with the simulated Time Tagger and pE-4000; from code for the
  microscope
- **Problem:** if one stops working, its page stays connected, and every command only
  gives an error again. The user has to know to disconnect and reconnect. The pE-4000
  is read every 2 s, but a failed read is ignored, so nothing shows that it is gone.
- **Fix:** disconnect a device that no longer responds, as `DeviceSession.check` does
  for the mioDAQ.

### 7. The search for the microscope sends bytes to unknown instruments

- **Where:** `can_ask` and `ask_microscope` in [microscope.py](app/hardware/microscope.py)
- **Status:** from code
- **Problem:** at start-up `rVEN` is sent to every plain RS-232 port and general USB
  adapter except `SHUTTER_PORT`, whatever is connected there. If Windows gives the
  shutter another port number, its driver gets the question and acts on it (the `E`
  switches its AUX output), and the shutter commands go to whatever is on COM5.
- **Fix:** try the port where the microscope was found last time first, and search the
  others only if it is not there. Recognize the shutter's adapter by its USB serial
  number, if it has one, instead of its port number.

### 8. Using an instrument while the app is still loading can stop the loading

- **Where:** `_run` and `open` in [timetagger/session.py](app/gui/timetagger/session.py),
  `run` and `open` in [microscope/session.py](app/gui/microscope/session.py),
  [auto_loader.py](app/gui/auto_loader.py)
- **Status:** the ignored request is reproduced; the rest is from code
- **Problem:** after "Open the app now", loading goes on. If the user presses Refresh or
  Connect on a page just before the loader gets to it, the loader's own request is
  ignored and never answered. The loader waits for it without a limit, so the devices
  on the next ports are not connected. For the microscope, the loader first unloads
  the devices that the user's connection is loading.
- **Fix:** always answer: wait for the running request, as `DevicePanel.refresh` does
  for the mioDAQ. Skip an instrument that is already connected.

### 9. Two open copies of the app disturb each other

- **Where:** `MioDaq` in [miodaq.py](app/hardware/miodaq.py), [app.py](app/app.py)
- **Status:** from code
- **Problem:** nothing stops the app from being opened twice. The second copy resets
  the mioDAQ when it connects, which ends a scan running in the first. The serial
  devices fail to connect, as their ports are in use.
- **Fix:** allow one copy at a time, for example with the lock file from problem 21.

### 10. Lost photon counts are not reported

- **Where:** [timetagger.py](app/hardware/timetagger.py)
- **Status:** from code
- **Problem:** when the count rate is too high for the USB connection, the Time Tagger
  drops events and counts these overflows. The app never reads that number, so count
  rates and images can be too low without a warning.
- **Fix:** check `getOverflows()` during a live count and after each scan, and show a
  red message if there were any.

### 11. Most of the program logs nothing

- **Where:** the whole app; `start_log` in [settings.py](app/settings.py),
  `show_error` in [qtbase.py](app/gui/qtbase.py), [\_\_init\_\_.py](app/__init__.py)
- **Status:** from code
- **Problem:** there is no real logging. Without a console, printed text and uncaught
  errors go to a log file; with a console, no file is written. Errors shown in a
  dialog or a status line are not logged, and neither are connecting, scans, moves or
  settings changes. After a problem in the lab there is little to trace it with. The
  log names the version, but that is always 1.0.0, so it does not say which build ran.
- **Fix:** use Python's `logging` throughout the program, always writing to the log
  file, with times and levels. Log every error (also those shown to the user or
  ignored), device connections, and the start, end and settings of each scan. Put the
  commit in the version of each build.

## Testing

### 12. Only the mioDAQ is tested on real hardware

CI does not check that the bundled
[Micro-Manager drivers](drivers/micromanager/README.md) work with the microscope, nor
the shutter, the Time Tagger or the pE-4000. The photon image depends on the mioDAQ's
pulses and the Time Tagger working together, which is only tested with simulated ones.

### 13. CI does not check the versions of the lab PC's packages

- **Where:** [ci-python/action.yml](.github/actions/ci-python/action.yml)
- **Status:** from code
- **Problem:** the lab PC's venv is updated by hand. Only the PyInstaller version is
  checked, so after a change in `requirements-app.txt` the tests and the built app can
  still use the old packages, and nobody is told.
- **Fix:** compare the installed versions with the requirements files, and fail with
  the list of differences.

## Smaller issues

### 14. Scan settings are not checked completely

- **Where:** [config.py](app/config.py), `check_settings` in
  [startup.py](app/gui/startup.py)
- **Status:** reproduced, except the last one (the setting is accepted; the crash is
  from code)
- **Problem:** when run from source, only `RASTER_DIRECTION` and the voltage range are
  checked. Other mistakes are ignored or stop the app with an unclear error:
  - `SCAN_TYPE = 'Vector'` (capital V) silently gives a 2D scan.
  - `SCAN_PATTERN = 'Serpentine'` (capital S) crashes the app at start-up.
  - A zero or negative `STEP_SIZE` also crashes it.
  - A tiny `STEP_SIZE`, such as 0.0001, needs more memory than the PC has. This one is
    also accepted from `settings.toml`: only the Imaging page limits the pixels.
- **Fix:** check `config.py` with the rules already in [settings.py](app/settings.py),
  and apply the Imaging page's `MAX_PIXELS` at start-up too.

### 15. A setting removed from the app stops installed copies from starting

- **Where:** `read_settings` in [settings.py](app/settings.py)
- **Status:** from code (a test confirms that unknown names are refused)
- **Problem:** an unknown name in `settings.toml` is an error, and the app exits. When an
  update removes a setting, such as `LIVE_POINT_MS`, everyone who had set it can't open
  the app until they delete that line.
- **Fix:** keep a list of removed settings and ignore those, with a note in the log.

### 16. A line scan is shown as a full 2D grid

- **Where:** `generate_raster_waveform` in [raster.py](app/waveforms/raster.py)
- **Status:** reproduced
- **Problem:** with `SCAN_TYPE = 'vector'` one line is sent, but the returned
  coordinates still cover the whole area. Imaging therefore draws the full grid, and
  the manual controls allow moves across all of it.
- **Fix:** return a single coordinate for the slow axis.

### 17. The µm scale fits only one objective

- **Where:** `SCALE` in [config.py](app/config.py)
- **Status:** from code
- **Problem:** it is the calibration for the 60x air objective. Turning the nosepiece
  does not change it, so with another objective every position and scan size in µm is
  wrong, without a warning.
- **Fix:** keep one calibration per objective, or at least show which one is in use.

### 18. A size that is not a whole number of steps gives a different scan

- **Where:** `generate_raster_waveform` in [raster.py](app/waveforms/raster.py),
  [dc_panel.py](app/gui/imaging/dc_panel.py)
- **Status:** reproduced
- **Problem:** a 5 µm scan with 0.3 µm steps runs from -2.5 to +2.6 µm, not to +2.5.
  The manual controls also move in whole steps from 0 µm, which are not the scan's
  pixels here, although "Go to" promises the nearest pixel. The same happens if
  `SCAN_CENTER` is not a whole number of steps.
- **Fix:** round the size to whole steps and show the size used. Count the manual steps
  from the first pixel of the scan.

### 19. Scrolling the mouse wheel can change a setting

- **Where:** [outputs.py](app/gui/miodaq/outputs.py),
  [photon_panel.py](app/gui/imaging/photon_panel.py),
  [coolled/channel_panel.py](app/gui/coolled/channel_panel.py)
- **Status:** reproduced for a select box like the LOW / HIGH ones; from code for the
  others
- **Problem:** the wheel changes the box under the mouse, even one that was not clicked.
  It can switch a digital line, change an LED's intensity, or, while scrolling the
  Imaging page's panels, change and save the photon or pulse channel.
- **Fix:** ignore the wheel on boxes without focus, as `_block_wheel` in
  [property_widget.py](app/gui/microscope/mm_widgets/property_widget.py) does for the
  turrets.

### 20. The microscope's values can be out of date

- **Where:** [microscope/session.py](app/gui/microscope/session.py)
- **Status:** from code
- **Problem:** values are read on connecting, after a command and on "Read all". A focus
  moved by the knob or by Perfect Focus, or a turret turned by hand, still shows the
  old value after "Now:".
- **Fix:** read them regularly while the microscope is free, as the pE-4000 page does.

### 21. The app and the hardware tests can still disturb each other

- **Where:** the "Check Quantum Controller is closed" step in
  [tests.yml](.github/workflows/tests.yml), `MioDaq` in [miodaq.py](app/hardware/miodaq.py)
- **Status:** from code
- **Problem:** the app resets the mioDAQ when it connects and keeps its outputs
  open while connected. The hardware tests reset it too. The gate refuses to run
  the tests while the built app is open, but it misses two cases: the app opened
  while the tests run, and the app run from source (`python.exe`). Either one
  makes the gate fail. Untested code still never reaches master, but the run has
  to be repeated.
- **Fix:** a shared lock file in `C:\ProgramData\Quantum Controller`, used both
  ways. The gate creates one while the tests run, and at start-up the app sees it
  and says the lab PC is running hardware tests instead of connecting. The app
  keeps its own lock file open while it runs (from source too), and the gate
  checks for that file instead of a process name. Other programs that use the
  mioDAQ, such as NI MAX test panels, would still not be caught. Worth doing if
  failed gate runs from this start happening.

### 22. Leftover code and documents

- **Where:** [compare.py](app/plotting/compare.py), [raster.py](app/waveforms/raster.py),
  [plan_sent_vs_received_view.md](docs/plan_sent_vs_received_view.md)
- **Status:** from code
- **Problem:** the "Over time" and "Sent vs received" plots are no longer used by the app
  or the tests. The plan describes that view in the old Tkinter window. Comments still
  name inputs ai0 / ai1 (now ai6 / ai7 by default) and a Pulse Streamer that the app
  does not use.
- **Fix:** remove what is not coming back, and correct the comments.

## Missing features

- **The photon image can't be saved as data.** Imaging shows the counts per pixel, but
  only the plot can be saved, as a picture, and the next run replaces it.
- **Online / Offline is only checked at start-up.** Connecting or disconnecting an
  instrument later does not change what a scan shows
  ([device_check.py](app/gui/device_check.py)).
- **G2 and Lifetime** are empty pages, but show "Online" when their instruments were
  found at start-up.
