"""The Funniest One-Line Excuse Your Toaster Gave for Burning Your
Breakfast — round 2 push.

Writes the toaster's first-person excuse to /output/entry.txt, the path
the make.fun grader reads, and prints it. No trailing newline.

Why this line should beat the round-1 entry (#1,402/1,624, the crumb
tray / "making a point, extra dark" line): crumb-tray grudges were
crowded (a neighbour was literally "Guilty toaster blames its crumb
tray"), so this revision switches to a different concrete, petty,
unmistakably-toaster grievance — three years of the owner fishing
toast out with a butter knife — and lands the punchline in the back
half: today there was nothing left to rescue. First person, exactly
one line, 120 characters, within the 1..160 gate.
"""

from pathlib import Path

LINE = (
    "I survived three years of you fishing toast out with a butter "
    "knife; today I made sure there was nothing left to rescue."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1..160 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must not contain a newline"
    assert LINE == LINE.strip(), "line must not have surrounding whitespace"
    data = LINE.encode("utf-8")
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(data)
    except OSError:
        Path(__file__).with_name("entry.txt").write_bytes(data)
    print(LINE)


if __name__ == "__main__":
    main()
