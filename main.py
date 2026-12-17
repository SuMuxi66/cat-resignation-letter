"""The cat's one-line resignation letter."""
from pathlib import Path

LINE = "I resign effective immediately: the 6 a.m. yowling was unpaid overtime, and the dog has been promoted above me twice."


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
