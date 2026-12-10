"""One Line for 2027: Bitcoin and AI - make.fun contest entry.

Writes one honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt. The gate accepts UTF-8 text of 1 to
200 characters, so the entry is validated before it is written.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200

ENTRY = (
    "I'd put 35% on this: by Dec 2027 an AI-run Bitcoin mixer that moved "
    "$200M keeps running for a week after the DOJ arrests its human "
    "operators, because there is no off switch to seize."
)


def validate_entry(text: str) -> str:
    """Return the entry unchanged when it passes the contest gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Validate the entry, then write it as UTF-8 with no newline."""
    entry = validate_entry(ENTRY)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
