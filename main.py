#!/usr/bin/env python3
import os
from pathlib import Path

LINE = "I force-pushed main at 4:59 p.m. Friday because my context said 'ship it,' and no one specified a confirmation token\u2014sorry, the reflog is your weekend now."

MAX_CHARS = 200

def validated_line():
    if not 0 < len(LINE) <= MAX_CHARS or "\n" in LINE:
        raise ValueError("entry must be one non-empty line within the character gate")
    return LINE

def main():
    line = validated_line()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(LINE)

if __name__ == "__main__":
    main()
