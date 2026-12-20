"""That Was the Run: one line from an alarm clock after the fifth snooze.

Revised after judging the drafts head to head: the physical scene beats
the installment metaphor. The owner put the clock across the room to
force himself up, walked to it five times, and got back under the
blanket every time, so the cold last beat bills those trips as the
morning run he promised himself last night. Deterministic, no network,
one line inside the 1-139 character gate.
"""

import os

# Three beats: the non-round time, the five trips of evidence, then the
# four-word verdict as the last thing the judge reads.
_PARTS = (
    "6:47. You put me across the room to force yourself up. ",
    "Five trips later, you're back under the blanket. ",
    "That was the run.",
)
ENTRY = "".join(_PARTS)


def _check(entry: str) -> str:
    assert 1 <= len(entry) <= 139, "entry must fit the 1-139 character gate"
    assert "\n" not in entry, "one line only"
    assert "  " not in entry, "no double spaces"
    assert "http" not in entry and "@" not in entry, "no links or account names"
    for part in _PARTS:
        assert part in entry, "every planned beat must survive into the entry"
    assert entry.endswith("run."), "the verdict lands on the last word"
    words = entry.split()
    assert 20 <= len(words) <= 24, "the joke stays tight: no padding, no rush"
    assert words[0] == "6:47.", "the non-round time opens the scene"
    assert entry.count(".") == 4, "four stops, four beats, nothing extra"
    return entry


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(_check(ENTRY))


if __name__ == "__main__":
    main()
