"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """Follow your passion, they said. My passion was sleeping in and now I am a professional at it with no salary."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
