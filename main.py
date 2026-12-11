"""Write the dying laptop's last line to /output/entry.txt."""

import os

LINE = "I counted down from 100% for six hours. You called it sudden."


def validate(line: str) -> str:
    """Fail loudly rather than ship a line the gate would reject."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line must be 1-120 characters, got {len(line)}")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("line must be a single line with no surrounding space")
    line.encode("ascii")  # the entry is plain English; keep it byte-stable
    return line


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
