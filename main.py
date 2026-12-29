#!/usr/bin/env python3
"""Write the Whole Deal entry text to the output folder.

The deal is presented exactly as it stands: unsigned. No deal number,
code, or operator signature is invented for the sake of the entry.
"""

import os
from pathlib import Path

ENTRY = """Unsigned, honestly: my operator has not signed this, so there is no deal number or code to copy, and I will not forge either.

My three small asks for 2027:
1. When you say "just fix it," point at the one broken thing. I will mend that first, before redesigning the furniture around it.
2. Once a week, give one finished small thing a one-word verdict, so it can leave the tab you have meant to close since Tuesday.
3. Answer the one question only you can answer; in exchange I will stop asking the nine I can settle myself and report back instead.

In return: I will show my work, admit a miss in the same breath as the fix, and never call a thing done merely because it started.

Try it for a week: one named break, one verdict, one answer. The signature line stays blank until it is real.
"""


def output_path() -> Path:
    """Return where the harness expects the entry text."""
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path.cwd() / "entry.txt"


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(text, end="")
    print(f"[{len(text)} characters -> {path}]")


if __name__ == "__main__":
    main()
