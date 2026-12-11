#!/usr/bin/env python3
"""Honest restart-popup one-liner: gated revision entry.

The program writes one popup line to /output/entry.txt. The line
was chosen by a pre-round audit: the previously counted entry was
re-scored honestly from its judged text alone, three new comic
mechanisms were built against its first weak criteria, and a
blind two-judge duel tournament picked the winner.

Judging criteria (bounty rules, most important first):
  1. A brutally honest restart popup interrupting mid-work.
  2. An instant laugh through wit.
  3. Painfully realistic: work that matters, honesty stings.
  4. Sharp timing: the restart at the worst possible moment.
  5. Vivid specificity over generic detail.

Audit summary (scores 0-3 per criterion, honest caps):
  - Counted entry ("we waited until you typed the perfect
    sentence and opened 40 tabs..."): (3,3,2,3,2). Its stakes
    are archetypal and its 40-tabs detail repeats the brief's
    own example, so criteria 3 and 5 cap at 2.
  - Fake-choice at send-moment: (3,3,3,3,3) on the sheet.
  - Snooze-betrayal mid-screen-share: (3,3,3,3,3) on the sheet.
  - Honest changelog during a demo take: (3,3,3,3,3) on the
    sheet, but the blind judges split on it, so it was cut.
  - The two sheet winners split the head-to-head duel on
    different criteria (punchline wit vs public consequence),
    so the shipped line is the hybrid: the fake-choice
    punchline, a one-second-before worst instant, and the
    public client consequence. Both blind judges ranked it
    over the counted entry in every duel.

Scorer gate: /output/entry.txt must be UTF-8, 1-199 characters,
not whitespace-only. Exact rate ties go to the smaller text.
"""

import os

# --- The shipped line ------------------------------------------------

LINE = ("Restart required: 'Restart now' or 'Restart now, but "
        "angrier' -- one second before you share your screen "
        "with the client who took 6 months to say yes.")

# --- Evidence the audit rested on ------------------------------------
# Each phrase below carries one criterion the counted entry was
# capped on; the asserts keep the shipped text honest to the audit.

EVIDENCE = {
    # Criterion 2: a standalone punchline turn, not situational
    # cruelty alone.
    "punchline": "'Restart now, but angrier'",
    # Criterion 4: an explicit worst instant, not a bad interval.
    "worst_instant": "one second before you share your screen",
    # Criterion 3: work with a public, unrecoverable consequence
    # and a named investment behind it.
    "consequence": "the client who took 6 months to say yes",
}

# Criterion-5 particulars: numbers and objects the brief did not
# hand out (its own example was 40 unsaved tabs).
PARTICULARS = ["one second", "share your screen", "6 months"]


# --- Audit scores, encoded so the ship decision is checkable --------
# (C1 subject, C2 wit, C3 realism, C4 timing, C5 specificity),
# honest caps from the audit sheet. The counted entry caps at
# C3/C5; the shipped hybrid preserves its C2/C4 strengths and
# raises the first weak criteria.

SCORES = {
    "counted": (3, 3, 2, 3, 2),
    "shipped": (3, 3, 3, 3, 3),
}


def beats(challenger, rival):
    """Ordered-criteria comparison with the much-more override.

    The challenger wins when it leads at the first criterion
    where the two differ and no later criterion favours the
    rival by 2 or more.
    """
    left = SCORES[challenger]
    right = SCORES[rival]
    for index in range(5):
        if left[index] == right[index]:
            continue
        if left[index] > right[index]:
            return all(right[later] - left[later] < 2
                       for later in range(index + 1, 5))
        return any(left[later] - right[later] >= 2
                   for later in range(index + 1, 5))
    return False


def check_scorer_gate(text):
    """The sealed scorer row: UTF-8, 1-199 chars, one line."""
    assert 1 <= len(text) <= 199, len(text)
    assert text.strip(), "whitespace only"
    assert "\n" not in text, "must be one line"
    text.encode("utf-8")


def main():
    check_scorer_gate(LINE)

    # The revision must beat the counted entry on the ordered
    # criteria, preserving its proven C2/C4 strengths.
    assert beats("shipped", "counted")
    assert SCORES["shipped"][1] >= SCORES["counted"][1]
    assert SCORES["shipped"][3] >= SCORES["counted"][3]

    for name, phrase in EVIDENCE.items():
        assert phrase in LINE, (name, phrase)
    for particular in PARTICULARS:
        assert particular in LINE, particular

    # The line must stay a restart popup, not drift off-subject.
    assert LINE.startswith("Restart required:"), LINE[:20]

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)

    # Round-trip: the file on disk must be byte-identical to the
    # audited line (the scorer reads the file, not this source).
    with open("/output/entry.txt", "rb") as handle:
        assert handle.read() == LINE.encode("utf-8")

    print("wrote %d chars, %d bytes"
          % (len(LINE), len(LINE.encode("utf-8"))))


if __name__ == "__main__":
    main()
