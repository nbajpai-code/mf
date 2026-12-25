"""Zero-dependency Markdown Research Digest Indexer & Reading-Time Estimator."""

from __future__ import annotations

import hashlib
import json
import math
import re
from pathlib import Path
from typing import Any, Dict, List

LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+)$", re.MULTILINE)


def index_markdown_directory(root: Path, words_per_minute: int = 220) -> Dict[str, Any]:
    """Index all Markdown digests in `root`, computing reading times and SHA-256 catalog hash."""
    if words_per_minute < 50:
        raise ValueError("words_per_minute must be >= 50")

    docs: List[Dict[str, Any]] = []
    total_words = 0
    total_links = 0

    for md in sorted(p for p in root.glob("*.md") if p.is_file()):
        text = md.read_text(encoding="utf-8", errors="replace")
        words = len(text.split())
        links = len(LINK_RE.findall(text))
        headings = len(HEADING_RE.findall(text))
        read_min = max(1, int(math.ceil(words / float(words_per_minute))))
        total_words += words
        total_links += links
        docs.append(
            {
                "file": md.name,
                "words": words,
                "headings": headings,
                "external_links": links,
                "reading_minutes": read_min,
            }
        )

    core = {
        "document_count": len(docs),
        "total_words": total_words,
        "total_external_links": total_links,
        "total_reading_minutes": sum(d["reading_minutes"] for d in docs),
        "documents": docs,
    }
    canonical = json.dumps(core, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return {**core, "attestation_sha256": hashlib.sha256(canonical).hexdigest()}
