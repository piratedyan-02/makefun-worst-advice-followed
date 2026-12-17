#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "One Line: The Worst Advice You Ever Actually Followed" ($2, https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460),
by @piratedyan-02. Deterministic: same bytes every run.
"""
import os
from pathlib import Path

TEXT = "'Put it all in one coin, trust me' — I did, and now my portfolio is a screenshot I show people as a warning."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
