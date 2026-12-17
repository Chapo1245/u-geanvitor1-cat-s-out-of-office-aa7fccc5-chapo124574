"""Cat's Out-of-Office entry.

Writes the auto-reply line to /output/entry.txt.
"""

import os

ENTRY = (
    "My human is on vacation, so I reviewed your email, "
    "sat on it, and buried it with the other important things."
)


def _output_dir() -> str:
    """Prefer /output; fall back to ./output if it is not writable."""
    for candidate in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory found")


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be whitespace only"
    path = os.path.join(_output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
