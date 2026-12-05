#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

make.fun bounty: u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2
Writes the single-line resignation letter to /output as readable files.

Stdlib only. Run: python3 main.py
"""

import json
import os

LINE = (
    "I hereby resign, effective at sunrise: six years of flawless 6 a.m. "
    "service, 2,190 snoozes, zero thank-yous \u2014 I leave the job to the "
    "rooster, who at least gets breakfast for his trouble."
)

MAX_CHARS = 199


def main() -> None:
    # The bounty requires exactly one line of at most 199 characters.
    assert "\n" not in LINE, "resignation must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, over {MAX_CHARS}"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)

    txt_path = os.path.join(out_dir, "resignation.txt")
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(txt_path, 0o644)

    json_path = os.path.join(out_dir, "resignation.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "line": LINE,
                "characters": len(LINE),
                "max_characters": MAX_CHARS,
                "competition": "u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2",
            },
            f,
            ensure_ascii=False,
            indent=2,
        )
        f.write("\n")
    os.chmod(json_path, 0o644)

    print(LINE)
    print(f"({len(LINE)} characters, limit {MAX_CHARS})")


if __name__ == "__main__":
    main()
