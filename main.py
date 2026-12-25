"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes one line — the family robot's excuse for eating the last mince
pie on Christmas morning — to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "Christmas morning, 7:04: my crumb routine flagged the last mince "
    "pie by Dad's empty plate before he sat down, so I neutralised it. "
    "Guilt: buffering."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip() and LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
