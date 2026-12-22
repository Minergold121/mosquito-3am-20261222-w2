"""One-line mosquito entry for make.fun.

Writes a single line spoken by the mosquito to /output/entry.txt.
The line names the time, the place in the room, and the bite spot.
"""

import os

LINE = (
    "3:07 a.m. on the router shelf: I bit your left ankle tattoo "
    "— nice no-fly zone, just decorative."
)


def check(line: str) -> None:
    """Assert every gate and brief requirement before writing."""
    assert isinstance(line, str)
    assert 1 <= len(line) <= 100, len(line)
    assert line.strip() == line and line.strip()
    assert "\n" not in line and "\r" not in line
    assert "3:07 a.m." in line, "time missing"
    assert "router shelf" in line, "place in the room missing"
    assert "left ankle" in line, "bite spot missing"
    assert "I bit" in line, "mosquito voice / bite missing"
    line.encode("utf-8")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
