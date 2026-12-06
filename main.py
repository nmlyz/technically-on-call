#!/usr/bin/env python3
"""technically-on-call: one Friday ship line, written to one file.

The line gives the order first, then the evidence for it: a laptop
open at the bar, reclassified as being on call. No network, no
randomness, and no clock reading: every run writes the same bytes.
"""

import os
import sys

DECISION = "Ship it."
EVIDENCE = "My laptop will be open at the bar,"
VERDICT = "so technically I'm on call."
LINE = " ".join((DECISION, EVIDENCE, VERDICT))
MAX_CHARS = 140


def audit(line):
    """Return a list of gate violations for the line."""
    violations = []
    if not 1 <= len(line) <= MAX_CHARS:
        violations.append("the line is outside the character gate")
    if line.strip() != line:
        violations.append("the line has edge whitespace")
    if "\n" in line or "\r" in line:
        violations.append("the line spans more than one line")
    if "  " in line:
        violations.append("the line contains a double space")
    if not line.startswith(DECISION):
        violations.append("the line lost its opening decision")
    if not line.endswith(VERDICT):
        violations.append("the line lost its closing verdict")
    if line.count("technically") != 1:
        violations.append("the line should hedge exactly once")
    return violations


def main():
    violations = audit(LINE)
    if violations:
        for violation in violations:
            print(violation, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    payload = LINE.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    with open(target, "rb") as handle:
        if handle.read() != payload:
            raise OSError("written bytes differ from the line")
    print(f"ship line ready: {len(LINE)} characters at {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
