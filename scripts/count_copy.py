#!/usr/bin/env python3
"""Validate copy length, opening lock, duplicate and near-duplicate risk."""
import argparse
import json
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path


def count_chars(text: str, include_punctuation: bool = False) -> int:
    return sum(
        1 for char in text
        if not char.isspace()
        and (include_punctuation or not unicodedata.category(char).startswith("P"))
    )


def normalize(text: str) -> str:
    return "".join(
        char.casefold() for char in text
        if not char.isspace() and not unicodedata.category(char).startswith("P")
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="UTF-8 JSON array of copy strings")
    parser.add_argument("--target", type=int, help="Required exact character count")
    parser.add_argument("--min-chars", type=int, help="Minimum characters per copy")
    parser.add_argument("--max-chars", type=int, help="Maximum characters per copy")
    parser.add_argument("--lines", type=int, help="Required number of nonblank lines; reject blank lines")
    parser.add_argument("--equal", action="store_true", help="Require identical total lengths")
    parser.add_argument("--opening-chars", type=int, help="Exact character count required on the opening line")
    parser.add_argument("--opening-line", type=int, default=1, help="1-based line containing the opening; default: 1")
    parser.add_argument("--unique-openings", action="store_true", help="Reject repeated opening lines")
    parser.add_argument("--similarity-threshold", type=float, default=0.90,
                        help="Fail when normalized copy similarity reaches this ratio; default: 0.90")
    parser.add_argument("--no-similarity-check", action="store_true",
                        help="Skip near-duplicate similarity checks (exact duplicates still fail)")
    parser.add_argument("--include-punctuation", action="store_true")
    args = parser.parse_args()

    if any(n is not None and n < 0 for n in (args.target, args.min_chars, args.max_chars)):
        parser.error("Character limits must be nonnegative")
    if args.min_chars is not None and args.max_chars is not None and args.min_chars > args.max_chars:
        parser.error("--min-chars must not exceed --max-chars")
    if args.lines is not None and args.lines < 1:
        parser.error("--lines must be positive")
    if args.opening_chars is not None and args.opening_chars < 1:
        parser.error("--opening-chars must be positive")
    if args.opening_line < 1:
        parser.error("--opening-line must be positive")
    if not 0 < args.similarity_threshold <= 1:
        parser.error("--similarity-threshold must be greater than 0 and at most 1")

    try:
        copies = json.loads(args.file.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        parser.error(str(error))
    if not isinstance(copies, list) or not copies or not all(isinstance(c, str) for c in copies):
        parser.error("Input must be a non-empty JSON array of strings")

    lengths = [count_chars(copy, args.include_punctuation) for copy in copies]
    equal = len(set(lengths)) == 1
    target_ok = args.target is None or all(length == args.target for length in lengths)
    range_ok = all(
        (args.min_chars is None or length >= args.min_chars)
        and (args.max_chars is None or length <= args.max_chars)
        for length in lengths
    )
    rows = [copy.replace("\r\n", "\n").replace("\r", "\n").split("\n") for copy in copies]
    lines_ok = args.lines is None or all(
        len(row) == args.lines and all(line.strip() for line in row) for row in rows
    )

    opening_values = []
    opening_lengths = []
    opening_present = all(len(row) >= args.opening_line for row in rows)
    if opening_present:
        opening_values = [row[args.opening_line - 1] for row in rows]
        opening_lengths = [count_chars(value, args.include_punctuation) for value in opening_values]
    opening_ok = (
        args.opening_chars is None
        or (opening_present and all(length == args.opening_chars for length in opening_lengths))
    )
    normalized_openings = [normalize(value) for value in opening_values]
    unique_openings_ok = (
        not args.unique_openings
        or (opening_present and len(set(normalized_openings)) == len(normalized_openings))
    )

    normalized_copies = [normalize(copy) for copy in copies]
    duplicate_pairs = []
    similarity_pairs = []
    for left in range(len(copies)):
        for right in range(left + 1, len(copies)):
            a, b = normalized_copies[left], normalized_copies[right]
            if a == b:
                duplicate_pairs.append([left + 1, right + 1])
                continue
            if not args.no_similarity_check and a and b:
                ratio = SequenceMatcher(None, a, b, autojunk=False).ratio()
                if ratio >= args.similarity_threshold:
                    similarity_pairs.append({
                        "items": [left + 1, right + 1],
                        "similarity": round(ratio, 3),
                    })

    similarity_ok = not duplicate_pairs and not similarity_pairs
    passed = (
        target_ok and range_ok and lines_ok and opening_ok and unique_openings_ok
        and (not args.equal or equal) and similarity_ok
    )
    result = {
        "lengths": lengths,
        "all_equal": equal,
        "target": args.target,
        "range_ok": range_ok,
        "line_counts": [len(row) for row in rows],
        "lines_ok": lines_ok,
        "opening_line": args.opening_line,
        "opening_lengths": opening_lengths,
        "opening_target": args.opening_chars,
        "opening_ok": opening_ok,
        "unique_openings_ok": unique_openings_ok,
        "duplicate_pairs": duplicate_pairs,
        "similarity_threshold": None if args.no_similarity_check else args.similarity_threshold,
        "similarity_pairs": similarity_pairs,
        "similarity_ok": similarity_ok,
        "include_punctuation": args.include_punctuation,
        "pass": passed,
    }
    print(json.dumps(result, ensure_ascii=False))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
