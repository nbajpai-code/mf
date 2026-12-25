"""Command-line interface for mentalfood (SM-2 scheduler & Markdown digest indexer)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Sequence

from mentalfood import __version__
from mentalfood.indexer import index_markdown_directory
from mentalfood.scheduler import ReviewCard, schedule_sm2_review


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mentalfood-cli", description="Mental Food SM-2 Scheduler & Digest Indexer CLI")
    parser.add_argument("--version", action="version", version=f"mentalfood-cli {__version__}")
    sub = parser.add_subparsers(dest="command")
    sm2_p = sub.add_parser("sm2", help="Advance a spaced repetition card")
    sm2_p.add_argument("--topic", default="Distributed Systems")
    sm2_p.add_argument("--quality", type=int, default=5)
    idx_p = sub.add_parser("index", help="Index Markdown digests in a directory")
    idx_p.add_argument("--root", type=Path, default=Path("."))

    args = parser.parse_args(argv)
    if args.command == "sm2":
        result = schedule_sm2_review(ReviewCard("card-cli", args.topic), quality=args.quality)
    elif args.command == "index":
        result = index_markdown_directory(args.root)
    else:
        parser.print_help()
        return 0
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
