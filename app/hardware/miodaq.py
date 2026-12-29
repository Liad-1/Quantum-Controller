"""
NI mioDAQ I/O, shared by the GUI and the hardware tests in
tests/hardware/analog. The analog functions below use ao0 and ao1, and the two
inputs that record them, MIODAQ_INPUTS in config.py (ai6, ai7 by default).

    dev = open_device("Dev1")       # or open_device(SIMULATED)
    dev.ao_channels, dev.do_lines   # ["ao0", "ao1"], ["port0/line0", ...]
    dev.ai_channels                 # ["ai6", "ai7"]: record ao0, ao1
    dev.set_dc(1.0, -0.5)           # on-demand DC output
    dev.measure()                   # averaged DC reading of the two ai_channels
    dev.read_ai(1000, 10_000)       # raw samples, shape (1000, 2)
    with dev.waveform(data, rate):  # continuous output while inside the block
        ...
    received, notes = dev.play_and_record(waveform, rate,   # loopback test
                                          on_chunk=callback,  # live, optional
                                          stop=event,  # ends it early, optional
                                          pulse_line="port0/line1")  # pulses at
                                                # every step, optional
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

MIODAQ = "mioDAQ"  # its name in SCAN_REQUIREMENTS and the start-up check

# Channels of the simulated device, as on the real one
SIM_AO = ["ao0", "ao1"]
SIM_DO_LINES = [f"port0/line{i}" for i in range(16)]

AO_LIMIT_V = 9.5     # software clamp on every AO value
AO_RANGE_V = 10.0    # task range configured on the mioDAQ
AO_SETTLE_S = 0.01   # wait after a DC change
AI_RANGE_V = 10.0    # default input range
AI_RATE = 10_000     # default samples/s per channel for read_ai / measure
AI_SAMPLES = 100     # samples averaged per measure()

# play_and_record starts recording a little early by software and finds where
# the output begins in the recording.
RECORD_LEAD_S = 0.5
ALIGN_WINDOW_S = 0.3  # output seen before the live data is lined up
CHUNK_S = 0.1         # recording is read (and handed to on_chunk) in these pieces

# Simulated loopback
SIM_TAU_S = 0.1e-3   # RC settling of the outputs (slow enough to see, fast
                     # enough to pass the same tests as a healthy mioDAQ)
SIM_NOISE_V = 0.002

# Step pulses: a short spike at the start of an output sample, HIGH for one
# digital sample out of pulse_ticks() per output sample
PULSE_TICKS = 100             # so 1 % of the output sample, or longer to stay within:
PULSE_MAX_RATE = 1_000_000    # digital samples/s
PULSE_MAX_SAMPLES = 5_000_000  # digital samples in all (memory)

class Stopped(Exception):
    """play_and_record was ended early through its `stop` event."""


class DeviceLost(RuntimeError):
    """The mioDAQ no longer works and has to be connected again. Its outputs may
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


def pulse_ticks(n_samples, rate):
    """Digital samples per output sample, for n_samples of them at `rate`."""
    return int(max(2, min(PULSE_TICKS, PULSE_MAX_RATE / rate,
                          PULSE_MAX_SAMPLES / n_samples)))


def find_steps(waveform):
    """(N,) bool: where `waveform` (N, 2) steps, so at its first sample and
    wherever ao0 or ao1 changes."""
    steps = np.ones(len(waveform), dtype=bool)
    steps[1:] = np.any(np.diff(waveform, axis=0) != 0, axis=1)
    return steps


def step_pulses(waveform, ticks):
    """
    The digital samples (bool, `ticks` per output sample) that pulse once at
    every step of `waveform` (N, 2), see find_steps. In a scan that is one pulse per pixel. The padding before a line
    has the voltage of its first pixel, so that pixel's pulse comes at the start
    of the padding, when the mirror starts to move there.
    """
    pulses = np.zeros(len(waveform) * ticks, dtype=bool)
    pulses[::ticks] = find_steps(waveform)
    return pulses


def _check_line(line, do_lines):
    if line not in do_lines:
        raise ValueError(f"The mioDAQ has no digital line {line}")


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


def _is_miodaq(device):
    try:
        return device.product_category == ProductCategory.MIODAQ
    except Exception:  # unreadable, or not a real nidaqmx Device
        return False


def driver_problem():
    """Why real mioDAQs can't be used on this PC, as a short message
    saying how to fix it; None if they can. Loads the NI driver to find out."""
    if System is None:
        return (f"The nidaqmx Python package is missing ({_import_error}). "
                "Install it with: pip install -r requirements-app.txt")
    if sys.platform == "darwin":
        return "NI-DAQmx has no macOS driver: the mioDAQ need Windows or Linux."
    try:
        System.local().driver_version  # reading it loads the driver
    except DaqNotFoundError:
        return ("The NI-DAQmx driver is not installed. "
                "Install NI-DAQmx from ni.com, then restart the app.")
    except Exception as err:
        return f"The NI-DAQmx driver does not work: {err}"
    return None


def find_devices(simulated=False):
    """Names of the connected mioDAQs. With simulated=True also the ones
    simulated in NI MAX, and SIMULATED (always last)."""
    try:
        found = [d.name for d in System.local().devices
                 if _is_miodaq(d) and (simulated or not d.is_simulated)]
    except Exception:  # the NI driver is missing
        found = []
    return found + [SIMULATED] if simulated else found


def ai_channels():
    """The two analog inputs that record ao0 and ao1."""
    return [f"ai{n}" for n in MIODAQ_INPUTS]


def wiring():
    """How to wire ao0, ao1 to their inputs. The inputs are differential: the
    - side of AI N is AI N+8."""
    n0, n1 = MIODAQ_INPUTS
    return f"AO0 → AI {n0}, AO1 → AI {n1}, AO GND → AI {n0 + 8} and AI {n1 + 8}"


def _short(channel):
    """Dev1/port0/line3 -> port0/line3"""
    return channel.split("/", 1)[1]


# --------------------------------------------------------------------------- #
# Simulated device
# --------------------------------------------------------------------------- #
class SimulatedDaq:
    """Same interface as MioDaq, without hardware: behaves like a loopback
    (ao0 and ao1 -> ai_channels) with RC settling and a little noise."""

    def __init__(self):
        self.name = SIMULATED
        self.ao_channels = list(SIM_AO)
        self.ai_channels = ai_channels()
        self.do_lines = list(SIM_DO_LINES)
        self.last_output = (0.0, 0.0)
        self.do_states = {}  # line: True (HIGH) / False (LOW), for lines driven
        self.pulses = None  # step_pulses() of the last play_and_record, if it sent them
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
        _check_line(line, self.do_lines)
        self.do_states[line] = bool(high)

    def play_and_record(self, waveform, rate, oversample=10, on_chunk=None, stop=None,
                        pulse_line=None):
        """Like MioDaq.play_and_record, in real time (on_chunk every CHUNK_S)."""
        waveform = _check_waveform(waveform)
        self.pulses = None
        if pulse_line is not None:
            self.set_do(pulse_line, False)  # where it ends too
            self.pulses = step_pulses(waveform, pulse_ticks(len(waveform), rate))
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
# Real device
# --------------------------------------------------------------------------- #
class MioDaq:
    """ao0/ao1, the inputs that record them, and the digital lines, of a real
    mioDAQ."""

    def __init__(self, name, reset=True):
        self.name = name
        self.last_output = (0.0, 0.0)
        self.do_states = {}  # line: True (HIGH) / False (LOW), for lines driven
        self._task = None  # the DC output task; closed while a waveform plays
        self._wave_task = None  # the task of start_output()
        self._do_tasks = {}  # line: its digital output task, opened on first use
        device = System.local().devices[name]
        self.ao_channels = [n for n in (_short(c.name) for c in device.ao_physical_chans)
                            if n in SIM_AO]
        self.do_lines = [_short(c.name) for c in device.do_lines]
        self.ai_channels = ai_channels()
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
                f"still be at the last voltage. Check the mioDAQ, then connect it "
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
            raise DeviceLost("The mioDAQ's outputs are closed. Connect it again "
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
        _check_line(line, self.do_lines)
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

    def _step_pulse_task(self, waveform, rate, line, ticks):
        """The task that pulses digital `line` at every step of `waveform`,
        clocked by the device and started by the start of the analog output."""
        manual = self._do_tasks.pop(line, None)  # set_do()'s task holds the line
        if manual is not None:
            manual.close()
        pulses = step_pulses(waveform, ticks)
        task = nidaqmx.Task("quantum_controller_do_steps")
        try:
            task.do_channels.add_do_chan(f"{self.name}/{line}",
                                         line_grouping=LineGrouping.CHAN_PER_LINE)
            task.timing.cfg_samp_clk_timing(rate * ticks,
                                            sample_mode=AcquisitionType.FINITE,
                                            samps_per_chan=len(pulses))
            task.triggers.start_trigger.cfg_dig_edge_start_trig(
                f"/{self.name}/ao/StartTrigger")
            task.write(pulses, auto_start=False)
        except Exception:
            task.close()
            raise
        return task

    def _close_do_tasks(self):
        tasks, self._do_tasks = self._do_tasks, {}
        for line, task in tasks.items():
            with contextlib.suppress(DaqError):
                task.write(False)
                self.do_states[line] = False
            with contextlib.suppress(DaqError):
                task.close()

    def play_and_record(self, waveform, rate, oversample=10, on_chunk=None, stop=None,
                        pulse_line=None):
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

        pulse_line, if given, is a digital line that goes HIGH at every step of
        the waveform (see step_pulses), for about 1 % of an output sample. The device
        times the pulses, in step with the outputs. The line ends LOW.

        Returns (received (N*oversample, 2), notes: list of str).
        Outputs end at 0 V, also after an error; if they can't be set to 0 V,
        raises DeviceLost.
        """
        waveform = _check_waveform(waveform)
        ai_rate = rate * oversample
        held = np.repeat(waveform, oversample, axis=0)
        n_record = len(held) + int(RECORD_LEAD_S * ai_rate)
        duration = len(waveform) / rate
        if pulse_line is not None:
            _check_line(pulse_line, self.do_lines)
        aligner = _Aligner(held, n_record, ai_rate, on_chunk)
        step = max(1, int(CHUNK_S * ai_rate))

        with self._dc_task_closed():  # the DC task owns ao0:1
            ao = ai = pulse = None
            ao_rate = rate
            try:
                if pulse_line is not None:
                    ticks = pulse_ticks(len(waveform), rate)
                    pulse = self._step_pulse_task(waveform, rate, pulse_line, ticks)
                    # The device rounds its clock rates. Taking the output's from
                    # the pulses' keeps the two together through a long scan
                    ao_rate = pulse.timing.samp_clk_rate / ticks
                ao = self._ao_wave_task(waveform, ao_rate, continuous=False)
                ai = self._ai_task(n_record, ai_rate, AI_RANGE_V)
                if pulse is not None:
                    pulse.start()  # waits for the output to start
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
                if pulse is not None:
                    pulse.wait_until_done(timeout=5.0)
            finally:
                self._stop_close(ai, ao, pulse)
                if pulse is not None:  # stopped early, it may have been HIGH
                    with contextlib.suppress(DaqError):
                        self.set_do(pulse_line, False)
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


def open_device(name):
    """Open `name` (a real device name, or SIMULATED); outputs start at 0 V."""
    return SimulatedDaq() if name == SIMULATED else MioDaq(name)
