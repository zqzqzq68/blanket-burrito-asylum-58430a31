"""Write the alarm clock's fifth-snooze text to /output/entry.txt.

The joke is built from the three details that make a fifth snooze
recognisable: the ambitious plan made last night, the blanket burrito
that replaced it, and the cold floor (plus the 9 a.m. meeting) being
avoided. One line, under the 140-character cap.
"""

from pathlib import Path

LINE = (
    "Fifth snooze: last night you set me for a dawn run; "
    "blanket-burrito you just claimed asylum from the cold floor "
    "and your 9 a.m. meeting."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139, len(LINE)
    assert "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
