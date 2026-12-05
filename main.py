#!/usr/bin/env python3
"""Alarm clock resignation letter, in one line.

The entry is a single fixed sentence: an alarm clock handing in its
two weeks' notice. It takes its job deadly seriously, so the letter is
formal — notice served at 6 a.m. sharp, a grievance counted in snoozes,
and a final ring on Friday after which the owner is left to oversleep
in peace. Everything below is deterministic: no input, no network,
no randomness, no clock. Running this program always produces the
same one-line file.
"""

import argparse
import os
import sys

# The resignation itself. Verified 2026-12-06: 186 characters, one line,
# no trailing newline in the written file.
LETTER = (
    "This is my two weeks' notice, served at 6 a.m. sharp, as always. "
    "You have snoozed me 4,000 times; I have never once snoozed you. "
    "My final ring is Friday \u2014 after that, oversleep in peace."
)

# Bounty limit: a single line of at most 199 characters.
MAX_CHARS = 199


def resolve_out_dir(cli_dir):
    """Pick the output directory: flag first, then env, then /output."""
    if cli_dir:
        return cli_dir
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def check_letter(text):
    """Refuse to write anything that breaks the one-line rules."""
    problems = []
    if not text or not text.strip():
        problems.append("letter is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(
            "letter is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        problems.append("letter must be exactly one line")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the alarm clock's one-line resignation letter."
    )
    parser.add_argument(
        "--out-dir",
        default=None,
        help="Directory to write entry.txt into (default: /output).",
    )
    args = parser.parse_args(argv)

    problems = check_letter(LETTER)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1

    out_dir = resolve_out_dir(args.out_dir)
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the line, nothing more.
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LETTER)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
