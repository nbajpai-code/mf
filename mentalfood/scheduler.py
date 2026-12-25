"""Zero-dependency SuperMemo SM-2 Spaced Repetition & Retention Decay Engine.

Computes updated easiness factors (EF), repetition counts, next review intervals,
and Ebbinghaus forgetting-curve retention estimates.
"""

from __future__ import annotations

import math
from dataclasses import asdict, dataclass
from typing import Any, Dict


@dataclass(frozen=True)
class ReviewCard:
    card_id: str
    topic: str
    repetitions: int = 0
    interval_days: int = 0
    easiness_factor: float = 2.5


def schedule_sm2_review(card: ReviewCard, quality: int) -> Dict[str, Any]:
    """Advance an SM-2 flashcard state given recall quality 0..5."""
    if not (0 <= quality <= 5):
        raise ValueError("quality must be an integer between 0 and 5")

    ef = card.easiness_factor + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02))
    ef = max(1.3, round(ef, 4))

    if quality < 3:
        reps = 0
        interval = 1
    else:
        reps = card.repetitions + 1
        if reps == 1:
            interval = 1
        elif reps == 2:
            interval = 6
        else:
            interval = max(1, int(round(card.interval_days * ef)))

    updated = ReviewCard(
        card_id=card.card_id,
        topic=card.topic,
        repetitions=reps,
        interval_days=interval,
        easiness_factor=ef,
    )
    # Ebbinghaus retention R(t) = exp(-t / S) evaluated at half-interval
    stability = max(1.0, interval * 1.45)
    retention_at_due = math.exp(-interval / stability)
    return {
        "card": asdict(updated),
        "quality": quality,
        "retention_at_due_pct": round(retention_at_due * 100.0, 2),
    }
