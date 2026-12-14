#!/usr/bin/env python3
"""Entry for make.fun 'The Funniest One-Line Excuse Your Alarm Clock Gave
for Not Waking You' ($2, top 10 paid).

Gate: /output/entry.txt, UTF-8, 1-200 chars, one line, English.
The line must be the alarm clock's own excuse, in the clock's first-person
voice, with concrete clock detail and a twist.
"""

import os
import sys

ENTRY = "After being thrown across the room three times this week, I filed for workers' comp and clocked out at 7 A.M."

MAX_CHARS = 200

# Concrete alarm-clock details: at least one must appear.
CLOCK_DETAILS = (
    "snooze",
    "battery",
    "batteries",
    "7 a.m.",
    "thrown",
    "ring",
    "rang",
    "alarm",
    "clocked out",
    "face-down",
    "slap",
)

# First-person clock voice markers.
FIRST_PERSON = (" i ", "i'm", "i've", "my ", " me ")

# Banned generic excuses (not in the clock's voice / no twist).
BANNED = (
    "traffic",
    "my dog ate",
    "overslept",
    "forgot to set",
    "power outage",
)


def validate(line: str) -> list[str]:
    """Return a list of validation errors (empty = valid)."""
    errors: list[str] = []
    if not isinstance(line, str) or not line.strip():
        return ["empty line"]
    if "\n" in line or "\r" in line:
        errors.append("must be one line")
    if not (1 <= len(line) <= MAX_CHARS):
        errors.append(f"length {len(line)} outside 1-{MAX_CHARS}")
    # English only: reject non-ASCII letters.
    if any(ord(ch) > 127 for ch in line):
        errors.append("must be English (ASCII only)")
    low = " " + line.lower() + " "
    if not any(d in low for d in CLOCK_DETAILS):
        errors.append("no concrete alarm-clock detail")
    if not any(p in low for p in FIRST_PERSON):
        errors.append("not in the clock's first-person voice")
    for bad in BANNED:
        if bad in low:
            errors.append(f"banned generic excuse: {bad}")
    return errors


def negative_tests() -> None:
    """Bad variants must be rejected."""
    bad_variants = [
        # human's excuse, banned + no clock detail
        "I overslept because the traffic was terrible this morning.",
        # third person, not the clock's voice
        "The alarm clock did not ring at 7 A.M. that day.",
        # no concrete detail
        "I simply did not feel like waking anyone up today.",
        # non-English
        "我被扔过房间三次，所以七点罢工了。",
        # two lines
        "I was thrown across the room.\nI clocked out at 7 A.M.",
        # over length
        "I was thrown across the room and clocked out at 7 A.M. " + "x" * 200,
        # empty
        "",
    ]
    for bad in bad_variants:
        errs = validate(bad)
        assert errs, f"negative test failed, variant accepted: {bad!r}"


def main() -> int:
    errors = validate(ENTRY)
    if errors:
        print("INVALID:", "; ".join(errors), file=sys.stderr)
        return 1
    negative_tests()

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass

    print(ENTRY)
    print(f"chars: {len(ENTRY)}")
    print("validation: OK (clock voice + concrete detail; negative tests passed)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
