"""The excuse you blurt out after wiping production.

Writes a single fixed line to ``entry.txt`` in the output directory
named by the ``MAKEFUN_OUTPUT_DIR`` environment variable (``/output``
when unset). Standard library only, deterministic, no network,
no randomness, no file reads outside this program.
"""

import os

LINE = "Good news: the deploy worked. Bad news: so did the DROP TABLE."

MAX_CHARS = 140


def validate(text: str) -> None:
    """Validate the exact bytes-to-be-written text against the gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"line must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if text != text.strip() + "\n":
        raise ValueError(
            "line must have no leading/trailing whitespace "
            "except a single trailing newline"
        )
    if text.count("\n") != 1 or not text.endswith("\n"):
        raise ValueError("entry must be exactly one line")
    for ch in text:
        if ch != "\n" and ord(ch) < 0x20:
            raise ValueError(f"control character U+{ord(ch):04X} not allowed")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE constant must be a single line with no newline")
    text = LINE + "\n"
    validate(text)
    # Encode explicitly so an encoding failure is caught here, not by
    # an implicit default, and so the written bytes are known UTF-8.
    payload = text.encode("utf-8")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(payload)
    # Re-read the file from disk and re-validate what was actually
    # written, so a silent write error cannot slip through.
    with open(path, "rb") as f:
        written = f.read()
    if written != payload:
        raise ValueError("written bytes differ from expected payload")
    validate(written.decode("utf-8"))


if __name__ == "__main__":
    main()
