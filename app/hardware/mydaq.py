"""
NI myDAQ and mioDAQ I/O, shared by the GUI and the hardware tests in
tests/hardware/analog. The analog functions below use ao0 and ao1, and two
inputs that record them (ai_channels): ai0, ai1 on a myDAQ, and on a mioDAQ
the two in MIODAQ_INPUTS (config.py, ai6, ai7 by default). Their digital
lines differ too (do_lines).

    dev = open_device("myDAQ1")     # or open_device(SIMULATED, MIODAQ)
    dev.kind, dev.ao_channels, dev.do_lines   # "myDAQ", ["ao0", "ao1"], ["port0/line0", ...]
    dev.ai_channels                 # ["ai0", "ai1"]: record ao0, ao1
    dev.set_dc(1.0, -0.5)           # on-demand DC output
    dev.measure()                   # averaged DC reading of the two ai_channels
    dev.read_ai(1000, 10_000)       # raw samples, shape (1000, 2)
    with dev.waveform(data, rate):  # continuous output while inside the block
        ...
    received, notes = dev.play_and_record(waveform, rate,   # loopback test
                                          on_chunk=callback,  # live, optional
                                          stop=event)  # ends it early, optional
    dev.start_output(data, rate)    # repeat data (N, 2) on ao0/ao1 until
    dev.stop_output()               # stop_output(), which goes back to 0 V
    dev.set_do("port0/line0", True) # drive one digital line HIGH (or LOW)
    dev.close()                     # always leaves both outputs at 0 V and
                                    # the digital lines it drove LOW

Arrays are always (samples, 2): column 0 = ao0 / ai_channels[0], column 1 =
ao1 / ai_channels[1].

Without the NI driver, or without the nidaqmx package, only the simulated
device is offered; driver_problem() says why real ones can't be used.
"""

import contextlib
import sys
import time

import numpy as np

try:
    import nidaqmx
    from nidaqmx.constants import (AcquisitionType, LineGrouping, ProductCategory,
                                   TerminalConfiguration)
    from nidaqmx.errors import DaqError, DaqNotFoundError
    from nidaqmx.system import System
    _import_error = None
except ImportError as err:  # only the simulated device works
    nidaqmx = System = None
    AcquisitionType = LineGrouping = ProductCategory = TerminalConfiguration = None
    _import_error = err

    class DaqError(Exception):
        """Stands in for nidaqmx's, which is never raised without it."""

    DaqNotFoundError = DaqError

from app.config import MIODAQ_INPUTS

SIMULATED = "Simulated"

# Kinds of device (waveform generators) the app supports
MYDAQ = "myDAQ"
MIODAQ = "mioDAQ"
KINDS = [MYDAQ, MIODAQ]

# Channels of the simulated devices, as on the real ones
SIM_AO = ["ao0", "ao1"]
SIM_DO_LINES = {MYDAQ: [f"port0/line{i}" for i in range(8)],
                MIODAQ: [f"port0/line{i}" for i in range(16)]}

AO_LIMIT_V = 9.5     # software clamp on every AO value
AO_RANGE_V = 10.0    # task range configured on the myDAQ
AO_SETTLE_S = 0.01   # wait after a DC change
AI_RANGE_V = 10.0    # default input range
AI_RATE = 10_000     # default samples/s per channel for read_ai / measure
AI_SAMPLES = 100     # samples averaged per measure()

# The myDAQ cannot trigger its inputs from the AO start (start trigger type
# "None" only), so play_and_record starts recording a little early by software
# and finds where the output begins in the recording.
RECORD_LEAD_S = 0.5
ALIGN_WINDOW_S = 0.3  # output seen before the live data is lined up
CHUNK_S = 0.1         # recording is read (and handed to on_chunk) in these pieces

# Simulated loopback
SIM_TAU_S = 0.1e-3   # RC settling of the outputs (slow enough to see, fast
                     # enough to pass the same tests as a healthy myDAQ)
SIM_NOISE_V = 0.002



class Stopped(Exception):
    """play_and_record was ended early through its `stop` event."""


class DeviceLost(RuntimeError):
    """The myDAQ no longer works and has to be connected again. Its outputs may
    still be at the last voltage."""


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def _check_ao(v0, v1):
    """v0, v1: a value or an array of values per channel."""
    for name, v in (("ao0", v0), ("ao1", v1)):
        peak = float(np.max(np.abs(v)))
        if not peak <= AO_LIMIT_V:  # also true for nan
            raise ValueError(f"Refusing to output {peak:.3f} V on {name}: "
                             f"limit is ±{AO_LIMIT_V} V")


def _check_waveform(waveform):
    waveform = np.asarray(waveform, dtype=float)
    if waveform.ndim != 2 or waveform.shape[1] != 2:
        raise ValueError("waveform must have shape (N, 2): columns ao0, ao1")
    _check_ao(waveform[:, 0], waveform[:, 1])
    return waveform


def _valid_correlation(signal, template):
    """np.correlate(signal, template, 'valid'), computed with FFTs."""
    n = len(signal) + len(template) - 1
    size = 1 << (n - 1).bit_length()
    spec = np.fft.rfft(signal, size) * np.conj(np.fft.rfft(template, size))
    return np.fft.irfft(spec, size)[:len(signal) - len(template) + 1]


def _find_start(recording, reference, fallback_lag):
    """
    Where `reference` (the sent signal held at the AI rate, (M, 2)) starts in
    `recording` ((L + M, 2), a recording that began up to L samples early).

    Picks the lag where recording and reference differ least (least squares),
    summed over channels:  sum (rec - ref)^2 = sum rec^2 - 2 rec.ref + const.
    A constant channel still helps (it steps from 0 V to its level when the
    output starts), but if neither channel varies the match is ambiguous and
    `fallback_lag` (from the measured start times) is used.

    Returns (lag in AI samples, exact: bool).
    """
    if all(np.ptp(reference[:, ch]) < 1e-3 for ch in range(2)):
        max_lag = len(recording) - len(reference)
        return int(np.clip(round(fallback_lag), 0, max_lag)), False
    m = len(reference)
    scores = 0
    for ch in range(2):
        rec = recording[:, ch]
        energy = np.concatenate([[0.0], np.cumsum(rec ** 2)])
        window_energy = energy[m:] - energy[:-m]          # sum rec^2 per lag
        scores = scores + 2 * _valid_correlation(rec, reference[:, ch]) - window_energy
    return int(np.argmax(scores)), True


class _Aligner:
    """
    Lines up a recording that started RECORD_LEAD_S before the output, as it
    arrives, and hands aligned pieces to on_chunk.

    The live alignment uses the first ALIGN_WINDOW_S of output; the final one
    (finish()) uses the whole recording.
    """

    def __init__(self, held, n_record, ai_rate, on_chunk):
        self.held = held                      # sent signal at the AI rate, (n_ai, 2)
        self.buffer = np.empty((n_record, 2))
        self.filled = 0
        self.lead = n_record - len(held)      # most the output can be late
        self.window = min(len(held), int(ALIGN_WINDOW_S * ai_rate))
        self.on_chunk = on_chunk
        self.fallback_lag = 0.0
        self.live_lag = None
        self.emitted = 0

    def add(self, chunk):
        self.buffer[self.filled:self.filled + len(chunk)] = chunk
        self.filled += len(chunk)
        if self.on_chunk is None:
            return
        if self.live_lag is None and self.filled >= self.lead + self.window:
            self.live_lag, _ = _find_start(self.buffer[:self.lead + self.window],
                                           self.held[:self.window], self.fallback_lag)
        if self.live_lag is not None:
            available = min(self.filled - self.live_lag, len(self.held))
            if available > self.emitted:
                self.on_chunk(self.buffer[self.live_lag + self.emitted:
                                          self.live_lag + available].copy())
                self.emitted = available

    def finish(self):
        """(aligned recording (n_ai, 2), notes)"""
        lag, exact = _find_start(self.buffer, self.held, self.fallback_lag)
        notes = [] if exact else [
            "Constant signal: start of output estimated from timing (approximate)."]
        return self.buffer[lag:lag + len(self.held)], notes


def device_kind(device):
    """MYDAQ, MIODAQ or None (another NI device) for an nidaqmx Device."""
    try:
        if device.product_category == ProductCategory.MIODAQ:
            return MIODAQ
        if "mydaq" in device.product_type.lower():
            return MYDAQ
    except Exception:  # unreadable, or not a real nidaqmx Device
        pass
    return None


def driver_problem():
    """Why real myDAQs and mioDAQs can't be used on this PC, as a short message
    saying how to fix it; None if they can. Loads the NI driver to find out."""
    if System is None:
        return (f"The nidaqmx Python package is missing ({_import_error}). "
                "Install it with: pip install -r requirements-app.txt")
    if sys.platform == "darwin":
        return "NI-DAQmx has no macOS driver: the myDAQ and mioDAQ need Windows or Linux."
    try:
        System.local().driver_version  # reading it loads the driver
    except DaqNotFoundError:
        return ("The NI-DAQmx driver is not installed. "
                "Install NI-DAQmx from ni.com, then restart the app.")
    except Exception as err:
        return f"The NI-DAQmx driver does not work: {err}"
    return None


def find_devices(simulated=False):
    """[(name, kind)] of the connected myDAQs and mioDAQs. With simulated=True
    also the ones simulated in NI MAX, and (SIMULATED, None) (always last):
    the simulated device can be either kind."""
    try:
        found = [(d.name, device_kind(d)) for d in System.local().devices
                 if simulated or not d.is_simulated]
    except Exception:  # the NI driver is missing
        found = []
    found = [(name, kind) for name, kind in found if kind is not None]
    return found + [(SIMULATED, None)] if simulated else found


def list_devices(simulated=False, kind=None):
    """Names from find_devices(simulated), only those of `kind` if given."""
    return [name for name, k in find_devices(simulated) if kind is None or k in (kind, None)]


def ai_channels(kind):
    """The two analog inputs that record ao0 and ao1 on a device of `kind`."""
    if kind == MIODAQ:
        return [f"ai{n}" for n in MIODAQ_INPUTS]
    return ["ai0", "ai1"]


def wiring(kind):
    """How to wire ao0, ao1 to their inputs on a device of `kind`. The inputs
    are differential; on a mioDAQ the - side of AI N is AI N+8."""
    if kind == MIODAQ:
        n0, n1 = MIODAQ_INPUTS
        return f"AO0 → AI {n0}, AO1 → AI {n1}, AO GND → AI {n0 + 8} and AI {n1 + 8}"
    return "AO0 → AI0+, AO1 → AI1+, AGND → AI0− and AI1−"


def _short(channel):
    """Dev1/port0/line3 -> port0/line3"""
    return channel.split("/", 1)[1]


# --------------------------------------------------------------------------- #
# Simulated device
# --------------------------------------------------------------------------- #
class SimulatedDaq:
    """Same interface as MyDaq, without hardware: behaves like a loopback
    (ao0 and ao1 -> ai_channels) with RC settling and a little noise."""

    def __init__(self, kind=MYDAQ):
        self.name = SIMULATED
        self.kind = kind
        self.ao_channels = list(SIM_AO)
        self.ai_channels = ai_channels(kind)
        self.do_lines = list(SIM_DO_LINES[kind])
        self.last_output = (0.0, 0.0)
        self.do_states = {}  # line: True (HIGH) / False (LOW), for lines driven
        self._playing = None  # (waveform, rate) inside waveform() / start_output()
        self._rng = np.random.default_rng()

    def set_dc(self, v0, v1):
        v0, v1 = float(v0), float(v1)
        _check_ao(v0, v1)
        self.last_output = (v0, v1)

    def zero(self):
        self.set_dc(0.0, 0.0)

    def responds(self):
        return True

    def _loopback(self, held, ai_rate):
        """What the inputs see for an output `held` at ai_rate."""
        alpha = 1 - np.exp(-1 / (ai_rate * SIM_TAU_S))
        received = np.empty_like(held)
        state = held[0].copy()
        for i, x in enumerate(held):
            state += alpha * (x - state)
            received[i] = state
        return received + self._rng.normal(0, SIM_NOISE_V, received.shape)

    def read_ai(self, samples=AI_SAMPLES, rate=AI_RATE, range_v=AI_RANGE_V):
        if self._playing is None:
            held = np.tile(self.last_output, (samples, 1))
        else:
            waveform, ao_rate = self._playing
            idx = (np.arange(samples) * ao_rate / rate).astype(int) % len(waveform)
            held = waveform[idx]
        return np.clip(self._loopback(held, rate), -range_v, range_v)

    def measure(self, range_v=AI_RANGE_V):
        return self.read_ai(range_v=range_v).mean(axis=0)

    @contextlib.contextmanager
    def waveform(self, data, rate):
        self.start_output(data, rate)
        try:
            yield
        finally:
            self.stop_output()

    @property
    def outputting(self):
        return self._playing is not None

    def start_output(self, data, rate):
        if self.outputting:
            raise RuntimeError("The outputs are already playing a waveform.")
        self._playing = (_check_waveform(data), rate)

    def stop_output(self):
        if self._playing is not None:
            self._playing = None
            self.zero()

    def set_do(self, line, high):
        if line not in self.do_lines:
            raise ValueError(f"No digital line {line}")
        self.do_states[line] = bool(high)

    def play_and_record(self, waveform, rate, oversample=10, on_chunk=None, stop=None):
        """Like MyDaq.play_and_record, in real time (on_chunk every CHUNK_S)."""
        waveform = _check_waveform(waveform)
        ai_rate = rate * oversample
        held = np.repeat(waveform, oversample, axis=0)
        received = self._loopback(held, ai_rate)
        step = max(1, int(CHUNK_S * ai_rate))
        t0 = time.perf_counter()
        for i in range(0, len(received), step):
            if stop is not None and stop.is_set():
                self.zero()
                raise Stopped
            # wait until this piece would have been recorded
            time.sleep(max(0.0, t0 + (i + step) / ai_rate - time.perf_counter()))
            if on_chunk is not None:
                on_chunk(received[i:i + step].copy())
        self.zero()
        return received, []

    def close(self):
        self._playing = None
        self.last_output = (0.0, 0.0)
        self.do_states = dict.fromkeys(self.do_states, False)


# --------------------------------------------------------------------------- #
# Real myDAQ
# --------------------------------------------------------------------------- #
class MyDaq:
    """ao0/ao1, the inputs that record them, and the digital lines, of a real
    myDAQ or mioDAQ."""

    def __init__(self, name, reset=True):
        self.name = name
        self.last_output = (0.0, 0.0)
        self.do_states = {}  # line: True (HIGH) / False (LOW), for lines driven
        self._task = None  # the DC output task; closed while a waveform plays
        self._wave_task = None  # the task of start_output()
        self._do_tasks = {}  # line: its digital output task, opened on first use
        device = System.local().devices[name]
        self.kind = device_kind(device) or MYDAQ
        # The myDAQ also lists audioOutputLeft/Right: the same two DACs routed
        # to the AC-coupled audio jack, which cannot run alongside ao0/ao1.
        self.ao_channels = [n for n in (_short(c.name) for c in device.ao_physical_chans)
                            if n in SIM_AO]
        self.do_lines = [_short(c.name) for c in device.do_lines]
        self.ai_channels = ai_channels(self.kind)
        if reset:
            device.reset_device()
        self._open_dc_task()

    # --- DC output ------------------------------------------------------------
    def _open_dc_task(self):
        task = nidaqmx.Task("quantum_controller_ao")
        try:
            task.ao_channels.add_ao_voltage_chan(
                f"{self.name}/ao0:1", min_val=-AO_RANGE_V, max_val=AO_RANGE_V)
            self._task = task
            self.zero()
        except Exception:
            self._task = None
            with contextlib.suppress(DaqError):
                task.close()
            raise

    def _close_dc_task(self):
        task, self._task = self._task, None
        if task is None:
            return
        with contextlib.suppress(DaqError):
            task.write([0.0, 0.0])
        with contextlib.suppress(DaqError):
            task.close()
        self.last_output = (0.0, 0.0)

    @contextlib.contextmanager
    def _dc_task_closed(self):
        """Frees ao0/ao1 for another task inside the block, then goes back to DC
        mode at 0 V. Raises DeviceLost, with the first error, if that fails."""
        self._close_dc_task()
        error = None
        try:
            yield
        except Exception as err:
            error = err
            raise
        finally:
            self._back_to_dc(error)

    def _back_to_dc(self, error=None):
        """Open the DC task again (outputs at 0 V). Raises DeviceLost, with
        `error` (what went wrong before) or else its own error, if that fails."""
        try:
            self._open_dc_task()
        except Exception as err:
            cause = err if error is None or isinstance(error, Stopped) else error
            raise DeviceLost(
                f"{cause}\n\nThe outputs could not be set back to 0 V, so they may "
                f"still be at the last voltage. Check the {self.kind}, then connect it "
                "again in the Instruments tab.") from cause

    def responds(self):
        """Whether the outputs still work: writes the present voltages again."""
        if self._task is None:
            return False
        try:
            self._task.write(list(self.last_output))
        except DaqError:
            return False
        return True

    def set_dc(self, v0, v1):
        v0, v1 = float(v0), float(v1)
        _check_ao(v0, v1)
        if self._task is None:
            raise DeviceLost(f"The {self.kind}'s outputs are closed. Connect it again "
                             "in the Instruments tab.")
        self._task.write([v0, v1])
        self.last_output = (v0, v1)
        time.sleep(AO_SETTLE_S)

    def zero(self):
        self.set_dc(0.0, 0.0)

    # --- Input ----------------------------------------------------------------
    def _ai_task(self, samples, rate, range_v):
        task = nidaqmx.Task("quantum_controller_ai")
        try:
            task.ai_channels.add_ai_voltage_chan(
                ",".join(f"{self.name}/{c}" for c in self.ai_channels),
                # Differential on both: on a mioDAQ aiN's negative input is ai(N+8)
                terminal_config=TerminalConfiguration.DEFAULT,
                min_val=-range_v, max_val=range_v)
            task.timing.cfg_samp_clk_timing(
                rate, sample_mode=AcquisitionType.FINITE, samps_per_chan=samples)
        except Exception:
            task.close()
            raise
        return task

    def read_ai(self, samples=AI_SAMPLES, rate=AI_RATE, range_v=AI_RANGE_V):
        """Raw samples of the two ai_channels: shape (samples, 2)."""
        with self._ai_task(samples, rate, range_v) as task:
            data = task.read(number_of_samples_per_channel=samples,
                             timeout=samples / rate + 5.0)
        return np.asarray(data, dtype=float).T

    def measure(self, range_v=AI_RANGE_V):
        """Averaged DC reading: array([first, second of ai_channels])."""
        return self.read_ai(range_v=range_v).mean(axis=0)

    # --- Waveform output ------------------------------------------------------
    def _ao_wave_task(self, waveform, rate, continuous):
        task = nidaqmx.Task("quantum_controller_ao_wave")
        try:
            task.ao_channels.add_ao_voltage_chan(
                f"{self.name}/ao0:1", min_val=-AO_RANGE_V, max_val=AO_RANGE_V)
            mode = AcquisitionType.CONTINUOUS if continuous else AcquisitionType.FINITE
            task.timing.cfg_samp_clk_timing(rate, sample_mode=mode,
                                            samps_per_chan=len(waveform))
            task.write(waveform.T.tolist(), auto_start=False)
        except Exception:
            task.close()
            raise
        return task

    @staticmethod
    def _stop_close(*tasks):
        for task in tasks:
            if task is None:
                continue
            # A failure must not keep the other tasks from being stopped
            with contextlib.suppress(DaqError):
                task.stop()
            with contextlib.suppress(DaqError):
                task.close()

    @contextlib.contextmanager
    def waveform(self, data, rate):
        """Continuously repeat `data` (N, 2) on ao0/ao1 while inside the block."""
        data = _check_waveform(data)
        with self._dc_task_closed():
            task = None
            try:
                task = self._ao_wave_task(data, rate, continuous=True)
                task.start()
                time.sleep(0.05)  # let the output settle into the waveform
                yield
            finally:
                self._stop_close(task)

    @property
    def outputting(self):
        """Whether start_output() is playing a waveform."""
        return self._wave_task is not None

    def start_output(self, data, rate):
        """Repeat `data` (N, 2) on ao0/ao1 at `rate` until stop_output()."""
        data = _check_waveform(data)
        if self.outputting:
            raise RuntimeError("The outputs are already playing a waveform.")
        self._close_dc_task()
        task = None
        try:
            task = self._ao_wave_task(data, rate, continuous=True)
            task.start()
        except Exception as err:
            self._stop_close(task)
            self._back_to_dc(err)
            raise
        self._wave_task = task

    def stop_output(self):
        """Stop start_output()'s waveform; the outputs go back to 0 V."""
        task, self._wave_task = self._wave_task, None
        if task is not None:
            self._stop_close(task)
            self._back_to_dc()

    # --- Digital output -------------------------------------------------------
    def set_do(self, line, high):
        """Drive digital `line` (e.g. "port0/line0") HIGH (True) or LOW (False).
        A line is only driven once set; the others are left alone."""
        if line not in self.do_lines:
            raise ValueError(f"The {self.kind} has no digital line {line}")
        task = self._do_tasks.get(line)
        if task is None:
            task = nidaqmx.Task(f"quantum_controller_do_{line.replace('/', '_')}")
            try:
                task.do_channels.add_do_chan(f"{self.name}/{line}",
                                             line_grouping=LineGrouping.CHAN_PER_LINE)
            except Exception:
                task.close()
                raise
            self._do_tasks[line] = task
        task.write(bool(high))
        self.do_states[line] = bool(high)

    def _close_do_tasks(self):
        tasks, self._do_tasks = self._do_tasks, {}
        for line, task in tasks.items():
            with contextlib.suppress(DaqError):
                task.write(False)
                self.do_states[line] = False
            with contextlib.suppress(DaqError):
                task.close()

    def play_and_record(self, waveform, rate, oversample=10, on_chunk=None, stop=None):
        """
        Play `waveform` (N, 2) once on ao0/ao1 at `rate` while recording
        ai_channels at rate * oversample (loopback wiring AO0 and AO1 to them).

        Recording starts RECORD_LEAD_S early (by software); the start of the
        output is then found in the recording, so sample 0 lines up.

        on_chunk(chunk (m, 2)), if given, is called from this thread with the
        aligned recording as it arrives (consecutive pieces, starting at the
        first output sample), for live display.

        stop, if given, is a threading.Event that another thread sets to end
        the output early. It is checked between pieces of the recording (every
        CHUNK_S); Stopped is then raised, once the outputs are at 0 V.

        Returns (received (N*oversample, 2), notes: list of str).
        Outputs end at 0 V, also after an error; if they can't be set to 0 V,
        raises DeviceLost.
        """
        waveform = _check_waveform(waveform)
        ai_rate = rate * oversample
        held = np.repeat(waveform, oversample, axis=0)
        n_record = len(held) + int(RECORD_LEAD_S * ai_rate)
        duration = len(waveform) / rate
        aligner = _Aligner(held, n_record, ai_rate, on_chunk)
        step = max(1, int(CHUNK_S * ai_rate))

        with self._dc_task_closed():  # the DC task owns ao0:1
            ao = ai = None
            try:
                ao = self._ao_wave_task(waveform, rate, continuous=False)
                ai = self._ai_task(n_record, ai_rate, AI_RANGE_V)
                ai.start()
                t_ai = time.perf_counter()
                ao.start()
                aligner.fallback_lag = (time.perf_counter() - t_ai) * ai_rate
                while aligner.filled < n_record:
                    if stop is not None and stop.is_set():
                        raise Stopped
                    m = min(step, n_record - aligner.filled)
                    data = ai.read(number_of_samples_per_channel=m, timeout=CHUNK_S + 5.0)
                    aligner.add(np.asarray(data, dtype=float).T)
                ao.wait_until_done(timeout=duration + 5.0)
            finally:
                self._stop_close(ai, ao)
        return aligner.finish()

    def close(self):
        """Stop any waveform; analog outputs to 0 V, driven digital lines LOW."""
        task, self._wave_task = self._wave_task, None
        if task is not None:
            self._stop_close(task)
            # A stopped task leaves the outputs at its last sample: set them to
            # 0 V through the DC task (closing it below writes 0 V)
            with contextlib.suppress(Exception):
                self._back_to_dc()
        self._close_do_tasks()
        self._close_dc_task()


def open_device(name, kind=MYDAQ):
    """Open `name` (a real device name, or SIMULATED as a `kind` device);
    outputs start at 0 V."""
    return SimulatedDaq(kind) if name == SIMULATED else MyDaq(name)
