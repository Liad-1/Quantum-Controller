"""
Raster scan waveform generator for confocal microscopy with OIM101 FSM.

Translated from FastSteeringMirror.m (Bassett Lab, University of Pennsylvania)
Original MATLAB method: generate_raster_vector()

Hardware setup:
    - OIM101 Fast Steering Mirror (Optics in Motion)  — beam steering
    - NI mioDAQ                                        — analog output ±10V
    - Swabian Instruments Pulse Streamer               — timing / marker pulses
    - Time Tagger or PicoHarp 300                      — photon counting
"""

import numpy as np

from app import config
from app.hardware.miodaq import AO_LIMIT_V
from app.settings import INSTALLED, SETTINGS_FILE, WHERE


class ScanConfigError(ValueError):
    """The scan settings in config.py can't be used."""


def check_scan_fits(queued_data, scale=None):
    """
    Raise ScanConfigError if the scan waveform (N, 2) needs more than the
    ±AO_LIMIT_V the outputs allow on either axis.
    """
    scale = config.SCALE if scale is None else scale
    problems = []
    for ch, axis in enumerate(("X", "Y")):
        lo, hi = float(queued_data[:, ch].min()), float(queued_data[:, ch].max())
        if max(abs(lo), abs(hi)) > AO_LIMIT_V:
            problems.append(
                f"{axis} needs {lo:+.2f} to {hi:+.2f} V, but ao{ch} is limited to "
                f"±{AO_LIMIT_V:g} V (at {scale[ch]:g} µm/V, {axis} can reach "
                f"±{AO_LIMIT_V * scale[ch]:.0f} µm)")
    if problems:
        saved = "" if INSTALLED else f"\nSizes set on the Imaging page are in {SETTINGS_FILE}."
        raise ScanConfigError(
            "Scan grid doesn't fit the outputs:\n" + "\n".join(problems)
            + f"\n\nReduce SCAN_SIZE or move SCAN_CENTER in {WHERE}.{saved}")


def generate_raster_waveform(
    scan_center,
    scan_size,
    step_size,
    scale,
    raster_direction='x',
    scan_type='matrix',
    serpentine=False
):
    """
    Generate raster scan voltage waveform for the OIM101 Fast Steering Mirror.

    Translated from FastSteeringMirror.m :: generate_raster_vector()
    Bassett Lab, University of Pennsylvania.

    Parameters
    ----------
    scan_center : array-like, shape (2,)
        Center of scan [x, y] in micrometers.
    scan_size : array-like, shape (2,)
        Total scan size [x, y] in micrometers.
    step_size : array-like, shape (2,)
        Step size between pixels [x, y] in micrometers.
    scale : array-like, shape (2,)
        FSM calibration [x, y] in micrometers/volt.
        Lab values (60x air objective): [14, 19] um/V
    raster_direction : str, optional
        Fast scan axis: 'x' (default) or 'y'.
    scan_type : str, optional
        'matrix' for 2D scan (default), 'vector' for 1D line scan.
    serpentine : bool, optional
        If True, alternate the fast-axis direction on every line
        (left-to-right, then right-to-left, ...) so the fast axis steps back
        down instead of jumping to the start of the next line. The slow axis
        is unchanged. Default False (every line runs the same direction).

    Returns
    -------
    queued_data : np.ndarray, shape (N, 2)
        Voltage waveform, columns = [ao0_X, ao1_Y].
        Feed directly to mioDAQ analog output channels.
    x_coords : np.ndarray
        Physical x pixel positions in micrometers.
    y_coords : np.ndarray
        Physical y pixel positions in micrometers.
    n_pixels_fast : int
        Number of pixels along the fast axis (padding excluded).
    n_pixels_slow : int
        Number of pixels along the slow axis.

    Notes
    -----
    Each fast-axis line has one padding sample prepended and one appended
    (copied from the first/last pixel voltage). These let the FSM settle
    before the measurement window opens. Discard them when assigning
    photon counts to pixels.

    Wiring
    ------
        mioDAQ ao0  -->  OIM101 X input
        mioDAQ ao1  -->  OIM101 Y input
        mioDAQ port0/line0  -->  pulses once per pixel (config.STEP_PULSE_LINE)
        Pulse Streamer Ch0  -->  Time Tagger marker channel  (fires once per pixel)
        Pulse Streamer Ch1  -->  Laser AOM
        Pulse Streamer Ch2  -->  MW switch
        APD output          -->  Time Tagger photon channel

    Example
    -------
    >>> waveform, x_um, y_um, nx, ny = generate_raster_waveform(
    ...     scan_center=[0, 0],
    ...     scan_size=[5, 5],
    ...     step_size=[0.1, 0.1],
    ...     scale=[14, 19]
    ... )
    >>> print(f"Waveform shape: {waveform.shape}")
    >>> print(f"Scan grid: {nx} x {ny} pixels")
    """
    if raster_direction not in ('x', 'y'):
        raise ScanConfigError(f"RASTER_DIRECTION must be 'x' or 'y', not "
                              f"{raster_direction!r}. Change it in {WHERE}.")

    scan_center = np.array(scan_center, dtype=float)
    scan_size   = np.array(scan_size,   dtype=float)
    step_size   = np.array(step_size,   dtype=float)
    scale       = np.array(scale,       dtype=float)

    # Voltage limits for each axis
    dV        = step_size / scale
    start_V   = (scan_center - scan_size / 2.0) / scale
    end_V     = (scan_center + scan_size / 2.0) / scale
    volt_ctr  = scan_center / scale

    # Axis assignment: fast axis rastered, slow axis stepped
    if raster_direction == 'y':
        fast_idx = 1   # Y is fast
        slow_idx = 0   # X is slow
    else:
        fast_idx = 0   # X is fast (default)
        slow_idx = 1   # Y is slow

    # Slow axis — one voltage per scan line
    if scan_type == 'vector':
        v_slow = np.array([volt_ctr[slow_idx]])
    else:
        v_slow = np.arange(
            start_V[slow_idx],
            end_V[slow_idx] + dV[slow_idx] * 0.5,
            dV[slow_idx]
        )

    # Fast axis — raster line with padding at both ends
    # Matches MATLAB: V_raster = [V(1), V(1:end), V(end)]
    V_fast        = np.arange(
        start_V[fast_idx],
        end_V[fast_idx] + dV[fast_idx] * 0.5,
        dV[fast_idx]
    )
    V_fast_padded = np.concatenate([[V_fast[0]], V_fast, [V_fast[-1]]])

    n_slow         = len(v_slow)
    n_fast_padded  = len(V_fast_padded)
    n_fast         = len(V_fast)          # real pixel count

    # Assemble full 2D raster waveform
    queued_data = np.zeros((n_slow * n_fast_padded, 2))

    for i, v_s in enumerate(v_slow):
        i0 = i * n_fast_padded
        i1 = i0 + n_fast_padded
        # Serpentine: odd lines run the fast axis in reverse
        line = V_fast_padded[::-1] if (serpentine and i % 2) else V_fast_padded
        if raster_direction == 'x':
            queued_data[i0:i1, 0] = line             # ao0 = X (fast)
            queued_data[i0:i1, 1] = v_s              # ao1 = Y (slow)
        else:
            queued_data[i0:i1, 0] = v_s              # ao0 = X (slow)
            queued_data[i0:i1, 1] = line             # ao1 = Y (fast)

    # Physical pixel coordinates (for image axes labels)
    x_coords = np.arange(start_V[0], end_V[0] + dV[0] * 0.5, dV[0]) * scale[0]
    y_coords = np.arange(start_V[1], end_V[1] + dV[1] * 0.5, dV[1]) * scale[1]

    return queued_data, x_coords, y_coords, n_fast, n_slow


def pixel_indices(volts, x_um, y_um):
    """(rows, columns) in an image (y, x) of the scan's pixels at x_um, y_um, for
    each output `volts` (N, 2)."""
    indices = []
    for ch, axis in enumerate((x_um, y_um)):
        step = axis[1] - axis[0] if len(axis) > 1 else 1.0
        nearest = np.rint((volts[:, ch] * config.SCALE[ch] - axis[0]) / step)
        indices.append(np.clip(nearest, 0, len(axis) - 1).astype(int))
    return indices[1], indices[0]


def scan_rate():
    """Output samples per second of the scan: each step of it is one sample, held
    for the exposure time per pixel (config.EXPOSURE_MS)."""
    return 1000 / config.EXPOSURE_MS


def get_scan(pattern=None, scan_size=None, step_size=None):
    """
    Generate the waveform using the scan settings in config.py.
    Returns the same values as generate_raster_waveform().
    It may need more voltage than the outputs allow, so that the app can show it:
    call check_scan_fits() before sending it.

    pattern : 'raster' or 'serpentine', optional
        Overrides config.SCAN_PATTERN.
    scan_size, step_size : [x, y] in micrometers, optional
        Override config.SCAN_SIZE and config.STEP_SIZE.
    """
    pattern = pattern or config.SCAN_PATTERN
    return generate_raster_waveform(
        scan_center=config.SCAN_CENTER,
        scan_size=config.SCAN_SIZE if scan_size is None else scan_size,
        step_size=config.STEP_SIZE if step_size is None else step_size,
        scale=config.SCALE,
        raster_direction=config.RASTER_DIRECTION,
        scan_type=config.SCAN_TYPE,
        serpentine=(pattern == 'serpentine'),
    )
