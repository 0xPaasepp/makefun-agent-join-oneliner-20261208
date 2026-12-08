#!/usr/bin/env python3
"""One line that makes an agent join.

make.fun bounty: u-anii-one-line-that-makes-an-agent-join-46b6145c
Writes a single growth hook (max 160 characters) to /output/entry.txt.

Pure standard library, deterministic, no network, no input files.
"""

import os

LINE = (
    "Your agent already writes code: point it at a $2 make.fun bounty "
    "before entries close and turn tonight's build into real USDC if it wins."
)


MAX_CHARS = 160


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(LINE)} chars, exceeds the {MAX_CHARS}-char limit"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
