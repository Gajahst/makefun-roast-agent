"""Roast Your Own Agent: writes one roast line to /output/entry.txt."""
import os

ROAST = 'I asked my agent what day it is. It made a to-do list, spawned three subagents, ran a shell command to verify, and replied: "Thursday (approximately)."'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
