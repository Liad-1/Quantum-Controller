"""
Finding where the output starts in a recording that began before it
(_find_start and _Aligner in app.hardware.miodaq).
"""

import numpy as np
import pytest

from app.hardware.miodaq import ALIGN_WINDOW_S, _Aligner, _find_start

AI_RATE = 1000
LEAD, LENGTH = 500, 1000  # samples: most the output can be late, and its length
WINDOW = int(ALIGN_WINDOW_S * AI_RATE)
NOISE_V = 0.005


@pytest.fixture
def rng():
    return np.random.default_rng(1)


@pytest.fixture
def sent(rng):
    """Steps of 10 samples, as an output held at the input's rate."""
    return np.repeat(rng.uniform(-1, 1, (LENGTH // 10, 2)), 10, axis=0)


def record(sent, lag, rng):
    """0 V, then the output from sample `lag`, then its last value."""
    before, after = np.zeros((lag, 2)), np.tile(sent[-1], (LEAD - lag, 1))
    recording = np.concatenate([before, sent, after])
    return recording + rng.normal(0, NOISE_V, recording.shape)


@pytest.mark.parametrize("lag", [0, 1, 123, LEAD])
def test_start_is_found_to_the_sample(sent, rng, lag):
    assert _find_start(record(sent, lag, rng), sent, fallback_lag=7) == (lag, True)


def test_start_is_found_when_the_signal_ends_at_its_highest(rng):
    """The last value stays on the output, and matches loud parts of the signal best."""
    ramp = np.linspace(0.2, 1, LENGTH)
    sent = np.column_stack([ramp, ramp])
    assert _find_start(record(sent, 123, rng), sent, fallback_lag=7) == (123, True)


@pytest.mark.parametrize("constant", [0, 1])
def test_one_varying_channel_is_enough(sent, rng, constant):
    sent[:, constant] = 0.3
    assert _find_start(record(sent, 123, rng), sent, fallback_lag=7) == (123, True)


@pytest.mark.parametrize("fallback, lag", [(41.6, 42), (-5, 0), (LEAD + 50, LEAD)])
def test_constant_signal_uses_the_measured_time(rng, fallback, lag):
    sent = np.full((LENGTH, 2), 0.3)
    assert _find_start(record(sent, 123, rng), sent, fallback) == (lag, False)


def feed(aligner, recording, size):
    for i in range(0, len(recording), size):
        aligner.add(recording[i:i + size])


@pytest.mark.parametrize("size", [1, 70, 100, LEAD + LENGTH])
def test_live_pieces_make_up_the_aligned_recording(sent, rng, size):
    recording, pieces = record(sent, 123, rng), []
    aligner = _Aligner(sent, len(recording), AI_RATE, pieces.append)
    feed(aligner, recording, size)
    aligned, notes = aligner.finish()
    np.testing.assert_array_equal(aligned, recording[123:123 + LENGTH])
    np.testing.assert_array_equal(np.concatenate(pieces), aligned)
    assert notes == []


def test_nothing_is_shown_before_the_start_is_known(sent, rng):
    recording, pieces = record(sent, 123, rng), []
    aligner = _Aligner(sent, len(recording), AI_RATE, pieces.append)
    aligner.add(recording[:LEAD + WINDOW - 1])
    assert pieces == []
    aligner.add(recording[LEAD + WINDOW - 1:LEAD + WINDOW])
    np.testing.assert_array_equal(pieces[0], recording[123:LEAD + WINDOW])


def test_live_pieces_are_copies(sent, rng):
    recording, pieces = record(sent, 123, rng), []
    aligner = _Aligner(sent, len(recording), AI_RATE, pieces.append)
    feed(aligner, recording, 100)
    pieces[0][:] = 99
    assert aligner.finish()[0].max() < 2


def test_output_shorter_than_the_live_window(rng):
    sent = np.repeat(rng.uniform(-1, 1, (WINDOW // 20, 2)), 10, axis=0)
    recording, pieces = record(sent, 123, rng), []
    aligner = _Aligner(sent, len(recording), AI_RATE, pieces.append)
    feed(aligner, recording, 100)
    np.testing.assert_array_equal(np.concatenate(pieces), recording[123:123 + len(sent)])


def test_constant_signal_is_noted_as_approximate(rng):
    sent = np.full((LENGTH, 2), 0.3)
    recording = record(sent, 123, rng)
    aligner = _Aligner(sent, len(recording), AI_RATE, on_chunk=None)
    aligner.fallback_lag = 120
    feed(aligner, recording, 100)
    aligned, notes = aligner.finish()
    np.testing.assert_array_equal(aligned, recording[120:120 + LENGTH])
    assert len(notes) == 1 and "approximate" in notes[0]
