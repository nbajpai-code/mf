"""Tests for Markdown research digest indexer."""

from __future__ import annotations

from pathlib import Path

from mentalfood.indexer import index_markdown_directory

ROOT = Path(__file__).resolve().parents[1]


def test_indexes_repo_markdown_digests() -> None:
    report = index_markdown_directory(ROOT)
    assert report["document_count"] >= 3
    assert report["total_words"] > 500
    assert len(report["attestation_sha256"]) == 64
