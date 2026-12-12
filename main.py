"""Dog reviews living with you, Yelp style, one line. Gate: 199 max."""

import os
from pathlib import Path

TEXT = "2 stars. dinner's 40 minutes late again and he calls it a schedule. couch spot's still warm though, i'll be back tomorrow"
LIMIT = 199


def main() -> None:
    count = len(TEXT)
    if count > LIMIT:
        raise SystemExit(f"review is {count} chars, gate is {LIMIT}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(count, "characters")


if __name__ == "__main__":
    main()
