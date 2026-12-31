"""
Settings for app.
"""

from pathlib import Path

from app.settings import INSTALLED, apply_saved_scan, apply_settings

# ---------------------------------------------------------------------------
# Scan settings — the single place to change the scan.
# Read by waveforms.raster.get_scan() and the GUI.
# SCAN_SIZE, STEP_SIZE, EXPOSURE_MS, SCAN_PATTERN, PHOTON_CHANNEL and PULSE_CHANNEL are only the
# defaults: the ones set on the Imaging page are saved in settings.toml in the user data folder and replace them
# (read them as config.SCAN_SIZE, not from an import: they change).
# ---------------------------------------------------------------------------
SCAN_CENTER      = [0, 0]        # um
SCAN_SIZE        = [5, 5]        # um
STEP_SIZE        = [0.1, 0.1]    # um (100 nm pixels)
SCALE            = [14, 19]      # um/V (60x air objective)
RASTER_DIRECTION = 'x'           # fast axis: 'x' or 'y'
SCAN_PATTERN     = 'raster'      # 'raster' (every line same direction) or
                                 # 'serpentine' (alternate direction each line)
SCAN_TYPE        = 'matrix'      # 'matrix' (2D) or 'vector' (1D line)
EXPOSURE_MS      = 2.5           # exposure time per pixel (ms), 0.01 to 1000: how long
                                 # each step of the scan is held
LIVE_POINT_MS    = 0             # Imaging live view: show each output sample
                                 # this long (slow motion, so every point is seen);
                                 # decimals allowed; below ~17 ms (60 Hz screen) points
                                 # pass faster than the screen shows; 0 = real time
MIODAQ_DEVICE     = 'Dev1'        # device selected by default in Instruments >
                                 # Waveform Generator, if found
MIODAQ_INPUTS    = [6, 7]        # mioDAQ analog inputs that record ao0 and ao1
                                 # (ai6, ai7), 0 to 7: ai8 to ai15 are their - sides
PHOTON_CHANNEL   = 1             # Time Tagger input of the photon detector; 0 = no image
PULSE_CHANNEL    = 2             # Time Tagger input that gets the pulses of STEP_PULSE_LINE
PULSE_TRIGGER_V  = 1.25          # trigger level (V) of PULSE_CHANNEL, set at every connect:
                                 # the pulse is ~2 V high, and interference on its
                                 # wire reaches 0.5 V, the Time Tagger's own default
STEP_PULSE_LINE  = 'port0/line0' # mioDAQ digital output with a short pulse at every step
                                 # of an Imaging scan (once per pixel)
GENERATOR_RATE   = 100_000       # samples per second of the waves played in
                                 # Instruments > Waveform Generator

# ---------------------------------------------------------------------------
# Microscope (Nikon TE2000, through Micro-Manager) - Instruments > NikonTE2000
# ---------------------------------------------------------------------------
# The drivers come with the app (see drivers/micromanager/README.md), so
# Micro-Manager itself does not have to be installed.
MM_PATH          = str(Path(__file__).resolve().parents[1] / 'drivers' / 'micromanager')
                                 # None = auto-detect an installed Micro-Manager
MM_CONFIG        = str(Path(MM_PATH) / 'LabMicroScope.cfg')
SHUTTER_PORT     = 'COM5'        # COM port of the Uniblitz shutter driver. It can't
                                 # answer, so the app can't find it by itself. The
                                 # microscope's port is found by asking each port.
FOCUS_Z_RANGE    = None          # (min, max) um safety limit on Focus moves;
                                 # None = only the adapter's own limits (if any)

# ---------------------------------------------------------------------------
# What each scan needs: {scan: {role: [devices that can fill it]}}.
# One available device per role is enough; list the preferred one first, e.g.
#     "Photon counter":     ["Time Tagger", "mioDAQ"],
# A scan is online if every role could be filled when the app started.
# Scans are named as in the Scan config select box, devices as in Instruments:
# "NikonTE2000", "Time Tagger", "CoolLED pE-4000" (under Light Source),
# "Flipper Mirrors" (at least one), and "mioDAQ" for the Waveform Generator.
# ---------------------------------------------------------------------------
SCAN_REQUIREMENTS = {
    "Imaging": {
        "Optics":             ["NikonTE2000"],
        "Photon counter":     ["Time Tagger"],
        "Waveform Generator": ["mioDAQ"],
    },
    "G2": {
        "Optics":             ["NikonTE2000"],
        "Photon counter":     ["Time Tagger"],
        "Waveform Generator": ["mioDAQ"],
    },
    "Lifetime": {
        "Optics":             ["NikonTE2000"],
        "Photon counter":     ["Time Tagger"],
        "Waveform Generator": ["mioDAQ"],
    },
}

# ---------------------------------------------------------------------------
# An installed copy of the app takes the user's own settings from a file
# (settings.py); they replace the ones above. Run from source, only the scan
# saved by the Imaging page is taken from it.
# ---------------------------------------------------------------------------
SETTINGS_ERROR = apply_settings(globals()) if INSTALLED else apply_saved_scan(globals())
