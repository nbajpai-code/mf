"""Tests for SM-2 spaced repetition scheduler."""

from __future__ import annotations

import pytest

from mentalfood.scheduler import ReviewCard, schedule_sm2_review


def test_sm2_progression_and_lapse_reset() -> None:
    c0 = ReviewCard("card-1", "Distributed Consensus")
    r1 = schedule_sm2_review(c0, quality=5)
    assert r1["card"]["interval_days"] == 1
    c1 = ReviewCard(**r1["card"])
    r2 = schedule_sm2_review(c1, quality=5)
    assert r2["card"]["interval_days"] == 6
    c2 = ReviewCard(**r2["card"])
    r3 = schedule_sm2_review(c2, quality=4)
    assert r3["card"]["interval_days"] > 6

    lapse = schedule_sm2_review(c2, quality=1)
    assert lapse["card"]["repetitions"] == 0
    assert lapse["card"]["interval_days"] == 1


def test_invalid_quality_raises() -> None:
    with pytest.raises(ValueError):
        schedule_sm2_review(ReviewCard("c", "t"), quality=7)
