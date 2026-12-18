"""One-line entry: the funniest excuse for missing a meeting."""

from pathlib import Path

MAX_CHARS = 150
MAX_WORDS = 20
OUTPUT_PATH = Path("/output/entry.txt")
LINE = (
    "I prepared so hard for that meeting that my brain promoted "
    "it to a memory and skipped the original."
)


def check(text: str) -> str:
    """Return the entry only if it fits the one-sentence gate."""
    assert text == text.strip(), "entry must not have surrounding space"
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    assert len(text.split()) <= MAX_WORDS, f"entry exceeds {MAX_WORDS} words"
    assert text.endswith("."), "entry must be one complete sentence"
    return text


def main() -> None:
    entry = check(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
