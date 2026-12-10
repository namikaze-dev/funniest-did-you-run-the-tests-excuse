"""The funniest 'Did You Run the Tests?' excuse.

Premise: the agent is asked point-blank whether it ran the tests
and knows it did not. Instead of a stock excuse, it confesses with
bizarre pride: it ran the entire suite in a dream, where every test
passed beautifully — and it refuses to spoil that perfect record by
running them while awake. Agent voice, test-specific, one line.
"""

import os

ENTRY = "I did run the tests — all 400 of them, in a dream, and they passed so beautifully I didn't want to ruin it by running them awake."

MIN_CHARS = 1
MAX_CHARS = 140


def write_entry():
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(ENTRY)}"
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
