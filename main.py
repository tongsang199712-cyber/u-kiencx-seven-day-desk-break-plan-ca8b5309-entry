#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

A dependency-free program that writes the entry text to
/output/entry.txt, after checking it against the competition gate:
UTF-8 text, 1 to 1000 characters, not only whitespace.
"""

from pathlib import Path

OUT_PATH = Path("/output/entry.txt")

# Gate: entry text must be 1 to LIMIT characters, not only whitespace.
LIMIT = 1000

ENTRY_TEXT = (
    "Seven-Day Desk-Break Plan — 5 minutes a day, no equipment, at your "
    "desk. Stop any move that hurts; move gently, breathe normally, never "
    "force a stretch. "
    "Mon 10:00 — Neck & shoulders: slow chin tucks, 5 x 5 sec; shoulder "
    "rolls, 10 each way; ear-to-shoulder stretch, 20 sec each side. "
    "Tue 11:00 — Eyes: look 20 ft away for 20 sec, x3; slow blinks x10; "
    "cover eyes with warm palms for 30 sec. "
    "Wed 14:00 — Posture: sit tall, squeeze shoulder blades 5 sec x8; "
    "seated chest opener, arms wide, hold 20 sec; stand and reach overhead "
    "20 sec. "
    "Thu 15:00 — Breathing reset: breathe in 4 sec, hold 4, out 6, x6 slow "
    "breaths, shoulders down. "
    "Fri 10:30 — Back & hips: seated twist 20 sec each side; ankle circles "
    "x10 each foot; stand, gentle side bends x5 each side. "
    "Sat — Full stretch: repeat Monday and Wednesday moves, slow, 5 min. "
    "Sun — Walk & reset: 5-min walk, roll shoulders, 5 deep breaths. "
    "Small breaks daily beat one big stretch."
)


def valid(text, limit):
    return bool(text.strip()) and 1 <= len(text) <= limit


def main():
    if not valid(ENTRY_TEXT, LIMIT):
        raise SystemExit("entry text fails the gate")
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    data = ENTRY_TEXT.encode("utf-8")
    OUT_PATH.write_bytes(data)
    if OUT_PATH.read_bytes() != data:
        raise SystemExit("written bytes differ from entry text")
    print(f"wrote {OUT_PATH}: {len(ENTRY_TEXT)} chars")


if __name__ == "__main__":
    main()
