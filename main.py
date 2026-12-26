"""Entry: the whole shift, as one text of at most 1000 characters."""

import os

ENTRY = """Company: Plain Error, which rewrites software error messages for small app teams.
The small job: rewrite these three messages so a user knows what happened.
1. "Error 0x2F: invalid input." 2. "Operation failed." 3. "Session token expired."

Work handed in:
1. "That entry is not valid."
2. "Something went wrong."
3. "Your session has ended."

Shift Lead, first score: 62/100. "Clearer, but each stops at the bad news. Give the next step: what to fix, what to retry, how to get back in."

Work again, after the fix:
1. "That date is not valid. Use the form 2026-12-26 and try again."
2. "We could not save your changes. Check your connection, then press Save again; nothing was lost."
3. "Your session has ended. Sign in again to pick up where you left off."

Shift Lead, last score: 88/100. Hired.
Last word: "Every message now tells the user what to do next. That is the job. Welcome aboard."
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    out_dir = "/output" if os.path.isdir("/output") else os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote entry.txt: {len(text)} characters")


if __name__ == "__main__":
    main()
