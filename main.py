"""Group-chat peace treaty: print the line, save the line, silence."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 280
MAX_WORDS = 25


def run() -> None:
    reply = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert reply and "\n" not in reply
    assert len(reply) <= MAX_CHARS, f"reply over {MAX_CHARS} chars"
    assert len(reply.split()) <= MAX_WORDS, f"reply over {MAX_WORDS} words"
    assert "Christmas" in reply, "the threat must name Christmas"
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(reply + "\n", encoding="utf-8")
    print(reply)


if __name__ == "__main__":
    run()
