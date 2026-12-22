Run on lab pc:
icacls "C:\Users\Public\Desktop" /grant "*S-1-5-20:(OI)(CI)M"

# Known problems

From a code review on 2026-12-17 (commit `b9d8653`). No lab hardware was used. The
tests that need no hardware all pass.

**Reproduced** means the problem was triggered without hardware. **From code**
means it was found by reading the code and still needs confirming. Fixed problems are
removed from this list.

## Fix first

### 1. The microscope's configuration file is missing

- **Where:** `MM_CONFIG` in [config.py](app/config.py),
  [drivers/micromanager](drivers/micromanager/README.md)
- **Status:** reproduced
- **Problem:** `LabMicroScope.cfg` is not in the repo, so on a fresh copy connecting
  fails with "Micro-Manager config not found".
- **Fix:** copy it from the lab PC (`C:\Program Files\Micro-Manager-2.0`) and commit
  it. Check that the two bundled DLLs cover every `Device` line in it.

### 2. Focus has no limit set in the app

- **Where:** `FOCUS_Z_RANGE` in [config.py](app/config.py)
- **Status:** from code
- **Problem:** it is `None`, so only the adapter's own limits apply, if it has
  any. A mistyped position could drive the objective into the sample. The Perfect
  Focus offset has no setting for a limit at all.
- **Fix:** set a safe range. Someone who knows the setup has to choose it.

### 3. Pull requests into `master` merge themselves

- **Where:** [tests.yml](.github/workflows/tests.yml)
- **Status:** from code
- **Problem:** every pull request from this repo is pushed to `master` once the
  tests pass. Nothing checks for a review or for draft status, so a draft is
  merged too.
- **Fix:** skip drafts, and require an approval or a label before the push step.

### 4. Running the workflow by hand merges and deletes the branch

- **Where:** `workflow_dispatch` and the last step of
  [tests.yml](.github/workflows/tests.yml)
- **Status:** from code
- **Problem:** started by hand on a branch such as `qt-migration`, it pushes that
  branch to `master` if the tests pass, then deletes the branch on GitHub. The
  deletion is meant for `to-master/*` branches, but runs for everything that is not a
  pull request.
- **Fix:** only push and delete when the branch name starts with `to-master/`, so a
  run by hand only tests.

## Robustness

### 5. Hardware calls can freeze the window

- **Where:** `_sync_grid` in [loopback_panel.py](app/gui/imaging/loopback_panel.py),
  [device_widgets_panel.py](app/gui/microscope/device_widgets_panel.py)
- **Status:** from code (the turret and shutter case is documented there)
- **Problem:** the myDAQ is read on the GUI thread every 200 ms, and a read that gets
  no data waits about 5 s before it fails. Turret and shutter moves also run on the GUI
  thread, and block it until they finish.
- **Fix:** move these calls to a background `Worker`.

### 6. Disconnecting hides a failure to set the outputs to 0 V

- **Where:** `_close_dc_task` in [mydaq.py](app/hardware/mydaq.py)
- **Status:** reproduced with a fake device
- **Problem:** if writing 0 V fails on Disconnect or when the app closes, the error is
  dropped. The status says "Not connected", although the outputs may still be at the
  last voltage. After a failed scan the user does get this warning.
- **Fix:** let `close()` raise the error once the task is closed. The Waveform
  Generator page already shows errors from closing.

### 7. A lost Time Tagger still shows as connected

- **Where:** [session.py](app/gui/timetagger/session.py),
  [counts_panel.py](app/gui/timetagger/counts_panel.py)
- **Status:** reproduced with the simulated Time Tagger
- **Problem:** if it stops working, counting stops with an error, but the page stays
  connected and Start only gives the error again. The user has to know to disconnect
  and reconnect. The microscope has the same gap (from code).
- **Fix:** disconnect a device that no longer responds, as `DeviceSession.check` does
  for the myDAQ.

### 8. Most of the program logs nothing

- **Where:** the whole app; `start_log` in [settings.py](app/settings.py),
  `show_error` in [qtbase.py](app/gui/qtbase.py)
- **Status:** from code
- **Problem:** there is no real logging. Without a console, printed text and uncaught
  errors go to a log file; with a console, no file is written. Errors shown in a
  dialog or a status line are not logged, and neither are connecting, scans, moves or
  settings changes. After a problem in the lab there is little to trace it with.
- **Fix:** use Python's `logging` throughout the program, always writing to the log
  file, with times and levels. Log every error (also those shown to the user or
  ignored), device connections, and the start, end and settings of each scan.

## Testing

### 9. Much of the core logic has no direct tests

All of this can be tested without hardware:

- the rest of raster generation ([raster.py](app/waveforms/raster.py)): serpentine,
  line scans, padding and the voltage check. Only the axes and `RASTER_DIRECTION` are
  tested.
- signal shapes ([signals.py](app/waveforms/signals.py))
- loopback analysis ([loopback.py](app/hardware/loopback.py))
- recording alignment (`_find_start` and `_Aligner` in [mydaq.py](app/hardware/mydaq.py))
- `load_config` and the lamp limit checks
  ([microscope.py](app/hardware/microscope.py))

### 10. No automated test covers the real microscope

CI runs hardware tests for the myDAQ only, so it does not check that the bundled
[Micro-Manager drivers](drivers/micromanager/README.md) work with the microscope.

## Smaller issues

### 11. Scan settings are not checked when running from source

- **Where:** [config.py](app/config.py)
- **Status:** reproduced
- **Problem:** only `RASTER_DIRECTION` and the voltage range are checked. Other
  mistakes are ignored or stop the app with an unclear error:
  - `SCAN_TYPE = 'Vector'` (capital V) silently gives a 2D scan.
  - `SCAN_PATTERN = 'Serpentine'` (capital S) crashes the app at start-up.
  - A zero or negative `STEP_SIZE` also crashes it.
- **Fix:** check `config.py` with the rules already in [settings.py](app/settings.py).

### 12. A line scan is shown as a full 2D grid

- **Where:** `generate_raster_waveform` in [raster.py](app/waveforms/raster.py)
- **Status:** reproduced
- **Problem:** with `SCAN_TYPE = 'vector'` one line is sent, but the returned
  coordinates still cover the whole area. Imaging therefore draws the full grid, and
  the manual controls allow moves across all of it.
- **Fix:** return a single coordinate for the slow axis.

### 13. The µm scale fits only one objective

- **Where:** `SCALE` in [config.py](app/config.py)
- **Status:** from code
- **Problem:** it is the calibration for the 60x air objective. Turning the nosepiece
  does not change it, so with another objective every position and scan size in µm is
  wrong, without a warning.
- **Fix:** keep one calibration per objective, or at least show which one is in use.

### 14. `nan` as the time window is not refused

- **Where:** `run` in [signal_tab.py](app/gui/signal_tab.py) (only with `--debug`)
- **Status:** reproduced
- **Problem:** `nan` raises an error that is not shown to the user. A negative
  window draws the time axis backwards.
- **Fix:** accept only positive numbers.

### 15. `requirements.txt` mixes app, test and graphify packages

The lab PC therefore installs far more than it needs. Test and development
packages could have their own files, next to
[requirements-app.txt](requirements-app.txt).

### 16. The app and the hardware tests can still disturb each other

- **Where:** the "Check Quantum Controller is closed" step in
  [tests.yml](.github/workflows/tests.yml), `MyDaq` in [mydaq.py](app/hardware/mydaq.py)
- **Status:** from code
- **Problem:** the app resets the myDAQ when it connects and keeps its outputs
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
  myDAQ, such as NI MAX test panels, would still not be caught. Worth doing if
  failed gate runs from this start happening.

## Missing features

- **Imaging does not produce an image.** It plays the scan and records the
  voltages, but no photon counts are assigned to pixels.
- **Scans always show as offline.** Each one requires a laser in
  `SCAN_REQUIREMENTS`, and no laser is supported yet.
- **G2 and Lifetime** are empty pages.

## Possible start-up checks

At start-up the app checks only for the NI-DAQmx driver
([requirements.py](app/hardware/requirements.py)). These are also needed and are
not in the repo. Without one of them a single instrument fails, but the app still
opens.

- **Time Tagger USB driver.** It comes with Swabian's Time Tagger software, not
  with the `Swabian-TimeTagger` package. Without it the Time Tagger page finds no
  device. The driver can't be asked directly, so a check would have to look for
  Swabian's install in the registry.
- **The microscope's serial port, COM4.** `COM4` is fixed in `LabMicroScope.cfg`,
  in `SerialPort` in [microscope.py](app/hardware/microscope.py), and on the
  connect panel's label. A PC that reaches the TE2000 through a USB-to-serial
  adapter needs that adapter's driver, and Windows must name the port COM4.
  Otherwise connecting fails. The port could become a setting.
- **Visual C++ runtime.** The Micro-Manager drivers and the Time Tagger DLLs need
  `msvcp140.dll` and `vcruntime140.dll`. The build has its own copies, from Qt
  and the Swabian package, but it has not been tried on a PC without the runtime
  installed. Windows Sandbox would show it.
