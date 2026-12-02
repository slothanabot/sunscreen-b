"""Sell Sunscreen to a Vampire -- make.fun entry (Account B, keen-panda-72).

Writes one original line that sells sunscreen to a vampire to
/output/entry.txt. Python standard library only; no network, no
secrets, deterministic output.

The angle: proof by demonstration. This is the first sunscreen
actually tested on a count -- he walked into noon, ordered a coffee,
and tipped the barista in daylight for the first time since 1743.
If it works for him, it works for any vampire: the purchase is
already de-risked by the testimonial.
"""

from pathlib import Path

# The entry: one line, one sentence, under 199 characters.
ENTRY = (
    "SPF 100: the first sunscreen tested on an actual count — he walked "
    "into noon, ordered a coffee, and tipped the barista in daylight for "
    "the first time since 1743."
)

# Where the gate expects the entry.
OUTPUT_PATH = Path("/output/entry.txt")

# Gate limits from RULES.txt: 1 to 199 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 199


def verify(text: str) -> None:
    """Enforce the gate from RULES.txt, raising on any violation."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if text.count("\n") != 0:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")


def write_entry(path: Path = OUTPUT_PATH) -> str:
    """Verify the entry and write it to the gate's output path."""
    verify(ENTRY)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    return ENTRY


def main() -> None:
    import os

    out = Path(os.environ.get("OUTPUT_PATH", str(OUTPUT_PATH)))
    text = write_entry(out)
    print(f"Wrote {len(text)} characters to {out}")
    print(text)


if __name__ == "__main__":
    main()
