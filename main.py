"""I saw you wave. Ghost buses don't wave back."""

from pathlib import Path

ENTRY = "I missed your stop to maintain the illusion that I am a ghost, and you were the only living thing standing there, which ruined my vibe."
OUTPUT = Path("/output/entry.txt")


def validate_line(text):
    if not 1 <= len(text) <= 280:
        raise ValueError("Entry must contain 1 to 280 characters.")
    if text.splitlines() != [text]:
        raise ValueError("Entry must fit on one line.")
    if "\t" in text:
        raise ValueError("Entry contains a tab.")
    if text != text.strip():
        raise ValueError("Entry has leading or trailing whitespace.")
    if "  " in text:
        raise ValueError("Entry contains consecutive spaces.")


def validate_sentence(text):
    if not text[:-1].strip():
        raise ValueError("Entry needs text before the final period.")
    if not text.endswith(".") or any(mark in text[:-1] for mark in ".!?"):
        raise ValueError("Entry must be one sentence ending in a period.")


def main():
    validate_line(ENTRY)
    validate_sentence(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
