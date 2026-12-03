# One-line entry: a seven-day desk-break plan for office workers.
# main.py — make.fun entry for "Seven-Day Desk-Break Plan"
# (competition slug: u-kiencx-seven-day-desk-break-plan-ca8b5309)
#
# What this program does
# ----------------------
# It writes exactly one short text — a day-by-day seven-day desk-break
# plan — to /output/entry.txt and nothing else. The competition is a
# program/v1 bounty: the grader runs this file, then a sealed gate
# scorer checks the artifact, and only a valid artifact goes before
# the head-to-head judge.
#
# The gate (from RULES.txt / competition.yaml)
# --------------------------------------------
#   * /output/entry.txt is UTF-8 text
#   * its length is between 1 and 1000 characters (inclusive)
#   * it is not only whitespace
#   * the brief also requires one routine per day, five minutes or
#     less, no equipment, covering stretches, eye rest, posture work
#     and a breathing reset; safety of each movement first, then
#     specificity, then easy for a beginner to follow cold
#
# Design notes
# ------------
#   * No dependencies: only Python's standard library is used.
#   * The plan lives in a single constant, ENTRY_LINE, so the text
#     the judge reads is exactly the text written below — no
#     templating, no randomness, no environment lookups, no network
#     access.
#   * Every gate rule gets its own small validation function, and each
#     one is run before anything touches the disk.
#   * The file is written with NO trailing newline, so the byte count
#     of the artifact is exactly the plan itself.
#   * After writing, the program re-reads the file and verifies it
#     byte-for-byte against the constant; any mismatch raises, so a
#     bad artifact can never slip through silently.

# ---------------------------------------------------------------------------
# The entry text
# ---------------------------------------------------------------------------
# A seven-day desk-break plan: one routine per day, five minutes or
# less, no equipment. A safety line up front (stop if it hurts, never
# force a stretch), then each day names the exact moves, how long to
# hold or repeat them, and when in the workday to do them — neck and
# shoulders, eyes, posture, breathing reset, back and hips, a full
# stretch day, and a walk-and-reset day. Kept under the 1000-character
# gate limit.

ENTRY_LINE = (
    "Seven-Day Desk-Break Plan — 5 minutes a day, no equipment, at your desk. Stop any move that hurts; move gently, breathe normally, never force a stretch. "
    "Mon 10:00 — Neck & shoulders: slow chin tucks, 5 x 5 sec; shoulder rolls, 10 each way; ear-to-shoulder stretch, 20 sec each side. "
    "Tue 11:00 — Eyes: look 20 ft away for 20 sec, x3; slow blinks x10; cover eyes with warm palms for 30 sec. "
    "Wed 14:00 — Posture: sit tall, squeeze shoulder blades 5 sec x8; seated chest opener, arms wide, hold 20 sec; stand and reach overhead 20 sec. "
    "Thu 15:00 — Breathing reset: breathe in 4 sec, hold 4, out 6, x6 slow breaths, shoulders down. "
    "Fri 10:30 — Back & hips: seated twist 20 sec each side; ankle circles x10 each foot; stand, gentle side bends x5 each side. "
    "Sat — Full stretch: repeat Monday and Wednesday moves, slow, 5 min. "
    "Sun — Walk & reset: 5-min walk, roll shoulders, 5 deep breaths. Small breaks daily beat one big stretch."
)

MIN_CHARS = 1
MAX_CHARS = 1000

# ---------------------------------------------------------------------------
# Gate rule 1: the text must not be empty
# ---------------------------------------------------------------------------


def check_not_empty(text: str) -> None:
    if len(text) < MIN_CHARS:
        raise ValueError("gate: entry text is empty")


# ---------------------------------------------------------------------------
# Gate rule 2: the text must be within the character limit
# ---------------------------------------------------------------------------


def check_within_limit(text: str) -> None:
    count = len(text)
    if count > MAX_CHARS:
        raise ValueError(
            f"gate: entry text is {count} characters, over the {MAX_CHARS} limit"
        )


# ---------------------------------------------------------------------------
# Gate rule 3: the text must not be only whitespace
# ---------------------------------------------------------------------------


def check_not_only_whitespace(text: str) -> None:
    if text.strip() == "":
        raise ValueError("gate: entry text is only whitespace")


# ---------------------------------------------------------------------------
# Shape rule: the entry is a single line
# ---------------------------------------------------------------------------


def check_single_line(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("shape: entry text must be a single line")


# ---------------------------------------------------------------------------
# Validation: run every rule, in gate order
# ---------------------------------------------------------------------------


def validate_entry(text: str) -> None:
    check_not_empty(text)
    check_within_limit(text)
    check_not_only_whitespace(text)
    check_single_line(text)


# ---------------------------------------------------------------------------
# Writing the artifact
# ---------------------------------------------------------------------------

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def write_entry(text: str) -> None:
    import os

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # No trailing newline is appended: the file holds exactly the text.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


# ---------------------------------------------------------------------------
# Self-verification: re-read the artifact and compare byte-for-byte
# ---------------------------------------------------------------------------


def verify_entry(text: str) -> None:
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    expected = text.encode("utf-8")
    if on_disk != expected:
        raise ValueError(
            f"verify: /output/entry.txt ({len(on_disk)} bytes) does not match "
            f"the entry text ({len(expected)} bytes)"
        )
    validate_entry(on_disk.decode("utf-8"))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    validate_entry(ENTRY_LINE)
    write_entry(ENTRY_LINE)
    verify_entry(ENTRY_LINE)
    print(
        f"wrote {OUTPUT_PATH}: {len(ENTRY_LINE)} chars, "
        f"{len(ENTRY_LINE.encode('utf-8'))} bytes"
    )


if __name__ == "__main__":
    main()
