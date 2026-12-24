from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
ENTRY = (
    "Sorry I'm late\u2014I saw you walking in, "
    "ducked into a salon to avoid small talk, "
    "and was too polite to leave without bangs."
)


def main() -> None:
    if not (1 <= len(ENTRY) <= 140) or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line of 1-140 characters.")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
