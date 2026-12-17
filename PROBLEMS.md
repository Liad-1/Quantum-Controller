# Known problems

From a code review on 2026-12-17 (commit `18a4b2c`). No lab hardware was used.

**Reproduced** means the problem was triggered without hardware. **From code**
means it was found by reading the code and still needs confirming. Fixed problems are
removed from this list.

## Fix first

### 1. Focus has no limit set in the app

- **Where:** `FOCUS_Z_RANGE` in [config.py](app/config.py)
- **Status:** from code
- **Problem:** it is `None`, so only the adapter's own limits apply, if it has
  any. A mistyped position could drive the objective into the sample.
- **Fix:** set a safe range. Someone who knows the setup has to choose it.

### 2. Pull requests into `master` merge themselves

- **Where:** [tests.yml](.github/workflows/tests.yml)
- **Status:** from code
- **Problem:** every pull request from this repo is pushed to `master` once the
  tests pass. Nothing checks for a review or for draft status, so a draft is
  merged too.
- **Fix:** skip drafts, and require an approval or a label before the push step.

## Robustness

### 3. Hardware calls can freeze the window

- **Where:** `_poll_grid` in [loopback_panel.py](app/gui/imaging/loopback_panel.py),
  [device_widgets_panel.py](app/gui/microscope/device_widgets_panel.py)
- **Status:** from code (the turret and shutter case is documented there)
- **Problem:** the myDAQ is read on the GUI thread every 200 ms. Turret and
  shutter moves also run on the GUI thread, and block it until they finish.
- **Fix:** move these calls to a background `Worker`.

## Testing

### 4. The core logic has no direct tests

All of this can be tested without hardware:

- raster generation ([raster.py](app/waveforms/raster.py))
- signal shapes ([signals.py](app/waveforms/signals.py))
- loopback analysis ([loopback.py](app/hardware/loopback.py))
- recording alignment (`_find_start` and `_Aligner` in [mydaq.py](app/hardware/mydaq.py))
- `load_config` and the lamp limit checks
  ([microscope.py](app/hardware/microscope.py))

### 5. No automated test covers the real microscope

CI runs hardware tests for the myDAQ only, so it does not check that the bundled
[Micro-Manager drivers](drivers/micromanager/README.md) work with the microscope.

## Smaller issues

### 6. Scan settings are not checked when running from source

- **Where:** [config.py](app/config.py)
- **Status:** from code
- **Problem:** a typo can be ignored silently: `SCAN_PATTERN = 'Serpentine'` (capital
  S) gives a raster scan. Only `RASTER_DIRECTION` and the voltage range are checked.
- **Fix:** check `config.py` with the rules already in [settings.py](app/settings.py).

### 7. `requirements.txt` mixes app, test and graphify packages

The lab PC therefore installs far more than it needs. Test and development
packages could have their own files, next to
[requirements-app.txt](requirements-app.txt).

## Missing features

- **Imaging does not produce an image.** It plays the scan and records the
  voltages, but no photon counts are assigned to pixels.
- **Scans always show as offline.** Each one requires a laser in
  `SCAN_REQUIREMENTS`, and no laser is supported yet.
- **G2 and Lifetime** are empty pages.
