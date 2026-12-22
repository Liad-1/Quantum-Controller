import numpy as np
import nidaqmx
from nidaqmx.constants import AcquisitionType, RegenerationMode

DEV = "myDAQ1"
rate_ao = 10000                  # AO sample rate (S/s)
X = 100                          # marker period, in AO samples
chunk = 1000                     # AO samples per write (0.1 s)
buf_chunks = 4                   # AO buffer depth, in chunks (0.4 s ahead)
rate_ai = 100000                 # AI rate for the loopback measurement
ai_chunk = chunk * rate_ai // rate_ao   # AI samples covering one AO chunk

calib_chunks = 10                # ~1 s of calibration pattern before correcting
total_chunks = 40                # total run length (~4 s)

# Wiring (loopback, kept connected during the run):
#   AO0  -> AI0+,  AI0- -> AGND   (records the AO0 signal)
#   DIO3 -> AI1+,  AI1- -> DGND   (records the counter output, PFI3 = DIO3)


# ---------------- Signals ----------------

def square(idx):
    """Square wave, period X samples, high (2 V) for the first half."""
    return np.where((idx % X) < X // 2, 2.0, 0.0)

def user_ao0(j):
    """Your real AO0 waveform, as a function of user-frame sample index j.
    j = 0, X, 2X, ... falls exactly on a counter rising edge.
    Here it is the same square wave, so the final alignment can be checked.
    Replace with your own signal."""
    return square(j)

def user_ao1(j):
    """Your real AO1 waveform. Replace with your own signal."""
    return np.sin(2 * np.pi * 10 * j / rate_ao)


# ---------------- Stream generator ----------------

state = {"pos": 0,           # total AO samples written so far (stream index)
         "user_start": None} # stream index where the user signal begins

def next_chunk():
    """Build the next AO chunk: calibration pattern until user_start is set,
    then zeros (padding) until user_start, then the user signals."""
    idx = np.arange(state["pos"], state["pos"] + chunk)
    if state["user_start"] is None:
        ao0 = square(idx)                    # calibration: edges at k*X
        ao1 = np.zeros(chunk)
    else:
        j = idx - state["user_start"]        # user-frame sample index
        ao0 = np.where(j >= 0, user_ao0(j), 0.0)
        ao1 = np.where(j >= 0, user_ao1(j), 0.0)
    state["pos"] += chunk
    return np.vstack([ao0, ao1])


# ---------------- Offset measurement ----------------

def rising(x, th):
    """Indices where x crosses th upward."""
    return np.where((x[:-1] < th) & (x[1:] >= th))[0]

def measure_offset(a0, a1):
    """Mean and std of counter-edge offset vs nearest AO0 edge, in AO samples."""
    e_ao = rising(a0, 1.0)       # AO0 edges (0 -> 2 V)
    e_do = rising(a1, 1.65)      # counter edges (0 -> 3.3 V)
    idx = np.array([np.argmin(np.abs(e_ao - e)) for e in e_do])
    off = (e_do - e_ao[idx]) * rate_ao / rate_ai
    return off.mean(), off.std()


# ---------------- Run ----------------

with nidaqmx.Task() as ai, nidaqmx.Task() as ao, nidaqmx.Task() as co:

    # AI: continuous loopback recording
    ai.ai_channels.add_ai_voltage_chan(f"{DEV}/ai0:1", min_val=-10, max_val=10)
    ai.timing.cfg_samp_clk_timing(rate_ai, sample_mode=AcquisitionType.CONTINUOUS,
                                  samps_per_chan=ai_chunk * 20)

    # AO: streaming mode, every sample is written once (no regeneration),
    # so we can insert the correction pad mid-stream
    ao.ao_channels.add_ao_voltage_chan(f"{DEV}/ao0:1", min_val=-10, max_val=10)
    ao.timing.cfg_samp_clk_timing(rate_ao, sample_mode=AcquisitionType.CONTINUOUS,
                                  samps_per_chan=chunk * buf_chunks)
    ao.out_stream.regen_mode = RegenerationMode.DONT_ALLOW_REGENERATION
    ao.out_stream.output_buf_size = chunk * buf_chunks   # room for the full prefill

    # Counter: internal timebase, exactly rate_ao / X -> rate-locked to AO
    co.co_channels.add_co_pulse_chan_freq(f"{DEV}/ctr0",
                                          freq=rate_ao / X, duty_cycle=0.5)
    co.timing.cfg_implicit_timing(sample_mode=AcquisitionType.CONTINUOUS)

    # Prefill the AO buffer before starting
    for _ in range(buf_chunks):
        ao.write(next_chunk(), auto_start=False)

    ai.start()
    ao.start()
    co.start()

    ai_data = []
    for i in range(total_chunks):
        ao.write(next_chunk(), timeout=10)   # blocks until buffer has room
        ai_data.append(np.array(
            ai.read(number_of_samples_per_channel=ai_chunk, timeout=10)))

        # After calibration: measure offset and schedule the aligned start
        if i == calib_chunks and state["user_start"] is None:
            rec = np.hstack(ai_data[2:])     # skip startup (counter not yet running)
            off, sd = measure_offset(rec[0], rec[1])
            d = int(round(off)) % X          # counter edges sit at stream index k*X + d
            pos = state["pos"]               # next stream index not yet written
            state["user_start"] = pos + ((d - pos) % X)
            print(f"Calibration: offset {off:.2f} AO samples (std {sd:.2f}), "
                  f"padding {state['user_start'] - pos} samples")

    ao.stop()
    co.stop()

# ---------------- Verify ----------------
rec = np.hstack(ai_data)
off_after, sd_after = measure_offset(rec[0, -10 * ai_chunk:],
                                     rec[1, -10 * ai_chunk:])
print(f"After correction: offset {off_after:.2f} AO samples "
      f"({off_after / rate_ao * 1e6:.1f} us), std {sd_after:.2f}")