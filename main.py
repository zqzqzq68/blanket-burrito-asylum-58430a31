"""Write the alarm clock's fifth-snooze text to /output/entry.txt.

The joke is built from the three details that make a fifth snooze
recognisable: the ambitious plan made last night, the blanket burrito
that replaced it, and the cold floor (plus the 9 a.m. meeting) being
avoided. One line, under the 140-character cap.
"""

import sys
from pathlib import Path

LINE = (
    "Fifth snooze: last night you set me for a dawn run; "
    "blanket-burrito you just claimed asylum from the cold floor "
    "and your 9 a.m. meeting."
)


def main(argv: list[str] | None = None) -> None:
    # Gate: one line of 1..139 characters, not only white space.
    assert LINE == LINE.strip() and LINE
    assert 1 <= len(LINE) <= 139, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    # The grader reads /output/entry.txt; an explicit path only helps
    # local testing and never changes the line that is written.
    args = sys.argv[1:] if argv is None else argv
    out = Path(args[0]) if args else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
