"""The Funniest 'Did You Run the Tests?' Excuse.

Entry for make.fun competition
u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.

The program writes a single line to /output/entry.txt: the reply an AI
agent gives when a developer asks whether it ran the tests and the
honest answer is no. The line is a fixed, deterministic string so the
run is identical every time.
"""

import os

# The reply, exactly as it goes into /output/entry.txt.
LINE = (
    "My test run finished in 0.0 seconds, so I called it "
    "blazing fast instead of admitting it never started."
)

# The sealed gate accepts 1 to 140 characters of UTF-8 text.
MAX_CHARS = 140

OUTPUT_PATH = "/output/entry.txt"


def entry_line() -> str:
    """Return the one-line reply, guarding the gate's length cap."""
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise ValueError(
            f"entry line is {len(LINE)} characters, "
            f"must be 1 to {MAX_CHARS}"
        )
    if not LINE.strip():
        raise ValueError("entry line must not be only whitespace")
    return LINE


def main() -> None:
    """Write the reply to /output/entry.txt as UTF-8 text."""
    line = entry_line()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
