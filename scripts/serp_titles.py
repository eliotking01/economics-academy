"""The <title> of every generated past-paper and practice topic page.

Approved by Eliot on 2026-11-28 (health check item 6; the proposal, the
measurements and the ten-page before/after are in
seo/24-generated-titles-proposal.md). Until then both families wrote the
whole spec-point name, an em dash, "Edexcel A A-Level Economics" and the
brand, so all 493 titles ran past the ~600px Google shows and the board and
the brand were always the part cut off.

The formula reuses what the notes pages already settled (D54,
seo/tools/notes_titles.py), so a student sees one name for one topic across
the three families:

- the topic is the notes page's own display name: the part of its <title>
  before " – " - its <h1>, or for the long ones the short name Eliot
  approved in August;
- the board is the notes' short label (Edexcel, Edexcel B, AQA), from
  boards.json;
- the first of the four RUNGS that fits BUDGET_PX wins, and the last is used
  even when it does not fit. Eliot chose on 2026-11-28 to leave those few
  slightly long rather than write new shorter names.

Width is measured, not counted, because Google truncates on pixels: desktop
result titles are set in 20px Arial. ADVANCE is Arial's advance width for
each character the titles use, in font units (2048 to the em), measured
once in Chrome with canvas measureText - every value came back a whole
number of units, so the table is exact, not rounded. Summing advances
ignores kerning, which Chrome applies ("AV" is 1.5px narrower than "A" plus
"V"), so width_px() can only over-measure, by up to 3px on these titles:
a title it says fits does fit. scripts/tests/test_serp_titles.py pins the
table against Chrome's own whole-title figures.

A character with no entry raises rather than guessing; measure it and add it.
A generator imports this; a verifier may (seo/tools/verify_seo.py check 24),
but this never imports a verifier.
"""

from __future__ import annotations

import html
import json
from pathlib import Path

import board_data

ROOT = Path(__file__).resolve().parent.parent
NOTES_TOPICS = ROOT / "notes-data" / "topics"

BUDGET_PX = 600
FONT_PX = 20
UNITS_PER_EM = 2048

# Arial advance widths in font units, grouped by width. Measured in Chrome
# 158 on macOS, 2026-11-28: printable ASCII plus every other character in a
# notes <title>.
_ADVANCES = {
    391: "'",
    455: "ijl‘’",
    532: "|",
    569: " !,./:;I[\\]ft",
    682: "()-`r“”",
    684: "{}",
    727: '"',
    797: "*",
    961: "^",
    1024: "Jcksvxyz",
    1139: "#$0123456789?L_abdeghnopqué–",
    1196: "+<=>~",
    1251: "FTZ",
    1366: "&ABEKPSVXY",
    1479: "CDHNRUw",
    1593: "GOQ",
    1706: "Mm",
    1821: "%",
    1933: "W",
    2048: "—",
    2079: "@",
}
ADVANCE = {c: units for units, chars in _ADVANCES.items() for c in chars}

PAST_PAPER = "Past Paper Questions"
PRACTICE = "Practice Questions"

# Longest first; the first that fits wins.
RUNGS = (
    "{topic} {kind} – {board} A-Level Economics | Economics Academy",
    "{topic} {kind} – {board} A-Level Economics",
    "{topic} {kind} – {board} A-Level",
    "{topic} {kind} – {board}",
)


def width_px(text: str) -> float:
    """The width of `text` in 20px Arial, kerning ignored (so never under)."""
    missing = sorted({c for c in text if c not in ADVANCE})
    if missing:
        raise ValueError(
            f"no Arial width for {missing!r} in {text!r}: measure it in "
            "Chrome and add it to serp_titles._ADVANCES")
    return sum(ADVANCE[c] for c in text) * FONT_PX / UNITS_PER_EM


def candidates(topic: str, kind: str, board: str) -> list[str]:
    return [r.format(topic=topic, kind=kind, board=board) for r in RUNGS]


def title(topic: str, kind: str, board: str) -> str:
    """The first rung that fits BUDGET_PX, else the shortest rung."""
    rungs = candidates(topic, kind, board)
    for t in rungs:
        if width_px(t) <= BUDGET_PX:
            return t
    return rungs[-1]


def board_label(notes_dir: str) -> str:
    """"Edexcel", "Edexcel B" or "AQA" for a notes directory, from boards.json."""
    for _key, board, group in board_data.groups("notes"):
        if group["notesDir"] == notes_dir:
            return board["names"]["short"]
    raise KeyError(f"{notes_dir!r} is not a notes directory in boards.json")


def notes_topic_name(notes_dir: str, slug: str) -> str:
    """The notes page's display name: its <title> before " – ", unescaped."""
    rec = NOTES_TOPICS / notes_dir / f"{slug}.json"
    full = html.unescape(json.loads(rec.read_text(encoding="utf-8"))["head"]["title"])
    if " – " not in full:
        raise ValueError(f"{rec.relative_to(ROOT)}: title {full!r} has no ' – '")
    return full.split(" – ", 1)[0]


def for_notes_page(notes_dir: str, slug: str, kind: str) -> str:
    """The <title> for the bank or practice page of one notes topic."""
    return title(notes_topic_name(notes_dir, slug), kind, board_label(notes_dir))
