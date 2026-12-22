from pathlib import Path

JAM_EVENT = "I jammed on page 47 of your thesis because"
EXCUSE_DETAILS = "you fed me the bent sheet from the floor and called the cyan cartridge empty for the ninth time this year."
ENTRY_TEXT = " ".join((JAM_EVENT, EXCUSE_DETAILS))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
