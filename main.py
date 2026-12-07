"""Best One-Line Roast of AI Agents Wins — make.fun micro entry.

Standard library only. Executing the file writes the roast line to
entry.txt in $MAKEFUN_OUTPUT_DIR (defaulting to /output), exactly as
entered, with no trailing newline added.
"""

import os

ENTRY = "An AI agent is a $20/month intern that works at 3am, bills by the token, and calls a Google search 'deep research'."
LIMIT = 160


def resolve_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    assert len(ENTRY) <= LIMIT, f"{len(ENTRY)} chars exceeds the {LIMIT} limit"
    assert "\n" not in ENTRY
    path = resolve_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"{path} written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
