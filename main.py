"""make.fun text-judge entry: the worst advice I ever followed, in one line.

Sandbox contract: `python3 -P -s /bot/main.py`, 60s wall, no network, user
65534. The whole job is to place one comedy line in /output/entry.txt where
the judge can read it - no stdin, no arguments, no side effects.
"""
import os
from pathlib import Path

# One line, <= 140 chars: subject-fit (followed terrible advice), a twist,
# and a concrete cost ("professional ... with no salary") for the punchline.
LINE = (
    "Follow your passion, they said. My passion was sleeping in "
    "and now I am a professional at it with no salary."
)

# Grader mounts a writable /output; local tests override via MAKEFUN_OUTPUT_DIR.
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

entry = OUTPUT_DIR / "entry.txt"
entry.write_text(LINE, encoding="utf-8")
entry.chmod(0o644)  # /output files must stay readable by sandbox user 65534
