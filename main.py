import os

LINE = "Crack an egg into the broth, add chilli oil and spring onions, and suddenly your 3 a.m. noodles taste like a restaurant in Tokyo."


def write_entry(line: str) -> str:
    """Return the entry as one clean line."""
    # Collapse any extra whitespace so the joke stays a single clean line.
    # Egg, chilli oil, spring onions: instant noodles, restaurant taste.
    # One egg is all it takes to upgrade the whole bowl.
    cleaned = " ".join(line.split())
    if not 1 <= len(cleaned) <= 180:
        raise ValueError(f"entry must be 1-180 chars, got {len(cleaned)}")
    return cleaned


def main() -> None:
    entry = write_entry(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
