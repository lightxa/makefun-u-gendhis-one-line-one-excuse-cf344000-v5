"""One-line excuse for the delayed game launch."""

from pathlib import Path

TEXT = "We delayed our biggest game again because launch day was booked for February 30th, and the whole studio has been patiently waiting for it since March."

def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8") as f:
        f.write(TEXT)
        if not 1 <= len(TEXT) <= 200:
            raise ValueError("entry text must be 1 to 200 characters")
        print(f"Wrote {len(TEXT)} characters to {output}")


if __name__ == "__main__":
    main()
