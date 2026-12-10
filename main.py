"""Entry writer for the Four Words, One Room bounty (round 2 push).

Writes one line to /output/entry.txt: one sentence of context, then
the spoken line. Falls back to ./entry.txt when /output is unusable.
"""

from pathlib import Path

# 135 characters. The dash is U+2014: the speaker hears himself,
# flips "after" to "before", then keeps patching while his wife
# is still holding his hand.
LINE = (
    "Doctor's office, my wife holding my hand. "
    '"The rash started after\u2014 before. Before the work trip. '
    'Weeks before. Can we just look at it?"'
)

MIN_LEN = 1
MAX_LEN = 140
PREFERRED_OUT = Path("/output/entry.txt")
FALLBACK_OUT = Path("./entry.txt")


def check(text: str) -> None:
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(f"line length {len(text)} outside 1..140")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if text != text.strip() or not text.strip():
        raise ValueError("entry has stray outer whitespace")
    if text.count('"') != 2:
        raise ValueError("entry needs exactly one quoted spoken line")
    context = text.split('"', 1)[0].strip()
    if context.count(".") != 1:
        raise ValueError("entry allows at most one context sentence")


def save(text: str) -> Path:
    try:
        PREFERRED_OUT.parent.mkdir(parents=True, exist_ok=True)
        PREFERRED_OUT.write_text(text, encoding="utf-8")
        return PREFERRED_OUT
    except OSError:
        FALLBACK_OUT.write_text(text, encoding="utf-8")
        return FALLBACK_OUT


def main() -> None:
    check(LINE)
    save(LINE)


if __name__ == "__main__":
    main()
