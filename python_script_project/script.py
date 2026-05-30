"""A small, testable Python script for debugging practice.

The script analyzes text passed on the command line or read from a file and
prints a JSON summary. The logic is split into functions so tests and debuggers
can exercise the behavior without invoking a shell command.
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Sequence


WORD_PATTERN = re.compile(r"[A-Za-z0-9']+")


@dataclass(frozen=True)
class TextStats:
    """Summary statistics for a block of text."""

    characters: int
    words: int
    lines: int
    longest_word: str


def analyze_text(text: str) -> TextStats:
    """Return simple statistics for text."""

    words = WORD_PATTERN.findall(text)
    longest_word = max(words, key=len) if words else ""

    return TextStats(
        characters=len(text),
        words=len(words),
        lines=len(text.splitlines()),
        longest_word=longest_word,
    )


def read_text_input(text: str | None, file_path: str | None) -> str:
    """Read text from exactly one supported source."""

    if text is not None and file_path is not None:
        raise ValueError("pass either text or --file, not both")

    if file_path is not None:
        return Path(file_path).read_text(encoding="utf-8")

    return text or ""


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""

    parser = argparse.ArgumentParser(
        description="Analyze text and print a JSON summary.",
    )
    parser.add_argument(
        "text",
        nargs="?",
        help="Text to analyze. Omit this when using --file.",
    )
    parser.add_argument(
        "--file",
        dest="file_path",
        help="Path to a UTF-8 text file to analyze.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line interface."""

    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        text = read_text_input(args.text, args.file_path)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    stats = analyze_text(text)
    print(json.dumps(asdict(stats), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
