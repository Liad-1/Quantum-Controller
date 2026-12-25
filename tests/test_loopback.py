"""
The loopback analysis (app.hardware.loopback): gain, offset, noise and clarity
from a sent waveform and its recording.
"""

import numpy as np
import pytest

from app.hardware.loopback import analyze, clarity_word, format_table

N, OVERSAMPLE = 200, 10
SENT = np.column_stack([np.linspace(-1, 1, N), np.sin(np.linspace(0, 4 * np.pi, N))])


def record(sent):
    return np.repeat(sent, OVERSAMPLE, axis=0)


def test_perfect_recording():
    result = analyze(SENT, record(SENT), 400, OVERSAMPLE)
    np.testing.assert_array_equal(result.received_mid, SENT)
    np.testing.assert_array_equal(result.error, 0)
    for channel in result.channels:
        assert channel.gain == pytest.approx(1)
        assert channel.offset_mV == pytest.approx(0, abs=1e-6)
        assert channel.clarity == "excellent"


def test_gain_and_offset_of_each_channel():
    received = SENT * [0.98, 1.05] + [0.005, -0.02]
    first, second = analyze(SENT, record(received), 400, OVERSAMPLE).channels
    assert (first.gain, second.gain) == pytest.approx((0.98, 1.05))
    assert (first.offset_mV, second.offset_mV) == pytest.approx((5, -20))
    assert first.max_error_mV == pytest.approx(25), "0.02 * 1 V + 5 mV"
    assert first.residual_max_mV == pytest.approx(0, abs=1e-6), "calibration is not noise"


def test_only_the_middle_of_each_step_counts():
    received = record(SENT)
    settling = np.arange(len(received)) % OVERSAMPLE != OVERSAMPLE // 2
    received[settling] += 5
    np.testing.assert_array_equal(analyze(SENT, received, 400, OVERSAMPLE).error, 0)


def test_noise_and_signal_to_noise():
    noise = 0.01 * np.where(np.arange(N) % 2, 1, -1)[:, None]  # 10 mV rms
    channel = analyze(SENT, record(SENT + noise), 400, OVERSAMPLE).channels[1]
    percent = 100 * 0.01 / np.std(SENT[:, 1])
    assert channel.residual_rms_mV == pytest.approx(10, rel=0.01)
    assert channel.noise_pct == pytest.approx(percent, rel=0.01)
    assert channel.snr_db == pytest.approx(-20 * np.log10(percent / 100), abs=0.1)
    assert channel.clarity == "fair", "about 37 dB"


def test_constant_channel_has_an_offset_but_no_gain():
    sent = np.column_stack([SENT[:, 0], np.full(N, 0.5)])
    ripple = 0.002 * np.where(np.arange(N) % 2, 1, -1)
    received = sent + np.column_stack([np.zeros(N), 0.01 + ripple])
    channel = analyze(sent, record(received), 400, OVERSAMPLE).channels[1]
    assert np.isnan([channel.gain, channel.snr_db, channel.noise_pct]).all()
    assert channel.offset_mV == pytest.approx(10)
    assert channel.residual_rms_mV == pytest.approx(2)
    assert channel.clarity == "n/a"


def test_recording_of_the_wrong_length_is_refused():
    with pytest.raises(ValueError, match="1999 samples, expected 2000"):
        analyze(SENT, record(SENT)[:-1], 400, OVERSAMPLE)


@pytest.mark.parametrize("snr_db, word", [
    (60, "excellent"), (59.9, "good"), (40, "good"), (39.9, "fair"), (20, "fair"),
    (19.9, "poor"), (-10, "poor"), (float("nan"), "n/a")])
def test_clarity_words(snr_db, word):
    assert clarity_word(snr_db) == word


def test_table_shows_each_channel_and_the_notes():
    sent = np.column_stack([SENT[:, 0], np.zeros(N)])
    received = sent * [0.98, 1] + [0.005, 0]
    result = analyze(sent, record(received), 400, OVERSAMPLE, notes=["Start is approximate."],
                     names=("ao0->ai6", "ao1->ai7"))
    rows = format_table(result).splitlines()
    assert rows[2].split()[:3] == ["ao0->ai6", "0.9800", "+5.0"]
    assert rows[3].split()[:2] == ["ao1->ai7", "--"]
    assert "ao1->ai7: n/a (constant signal)" in "\n".join(rows)
    assert rows[-1] == "Start is approximate."
