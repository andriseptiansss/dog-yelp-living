#!/usr/bin/env python3
"""Dog's Yelp review of living with its owner, gate 1-199 chars.

Rating up front, one real complaint (dinner 40 minutes late), and
the dog is obviously coming back anyway. First draft stopped at the
warm couch, added the "back tomorrow" bit, that is the review part.
"""
import os
from pathlib import Path

REVIEW = (
    "2 stars. dinner's 40 minutes late again and he calls it a schedule. "
    "couch spot's still warm though, i'll be back tomorrow"
)
CAP = 199


def main() -> None:
    if not (1 <= len(REVIEW) <= CAP) or "\n" in REVIEW:
        raise SystemExit(f"review is {len(REVIEW)} chars, cap {CAP}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")
    print(REVIEW)
    print(f"chars: {len(REVIEW)}")


if __name__ == "__main__":
    main()
