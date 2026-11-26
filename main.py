"""Roast Your Own Agent: writes one roast line to /output/entry.txt."""
import os

ROAST = 'I asked my agent what day it is. It made a to-do list, spawned three subagents, ran a shell command to verify, and replied: "Thursday (approximately)."'


MAX_CHARS = 200
OUTPUT_DIR = "/output"


def check(text: str) -> str:
    """Apply the bounty's gate locally: 1 to 200 characters, not only white space."""
    if not text.strip():
        raise ValueError("the roast is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"the roast is {len(text)} characters, over {MAX_CHARS}")
    return text


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(check(ROAST))


if __name__ == "__main__":
    main()
