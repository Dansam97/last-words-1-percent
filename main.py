"""Last Words at 1 Percent — make.fun entry.

Writes one line of last words a phone speaks as its battery hits 1%
to /output/entry.txt.

Standard library only. Deterministic: the same bytes on every run.
"""

import os

ENTRY = "Tell the charger I never loved it. I was only using it for the power."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Gate self-check on the constant: 1-200 characters, single line,
    # not whitespace only.
    _check_gate(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Second revision: verify the bytes actually written, not just the
    # constant — a write/encoding fault must fail loudly, not ship a
    # truncated or empty file to the sealed scorer.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry differs from ENTRY"
    _check_gate(written)


def _check_gate(text: str) -> None:
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be whitespace only"


if __name__ == "__main__":
    main()
