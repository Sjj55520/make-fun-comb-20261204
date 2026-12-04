from os import environ as env
from pathlib import Path as P

PITCH = "For $4, this comb is perfect for you: zero tangles, zero shedding, and it finally gives your head a reason to dress up."


def offer() -> str:
    polished = " ".join(PITCH.strip().split())
    folder = P(env.get("MAKEFUN_OUTPUT_DIR", "output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(polished + "\n", encoding="utf-8")
    return polished


if __name__ == "__main__":
    print(offer())
