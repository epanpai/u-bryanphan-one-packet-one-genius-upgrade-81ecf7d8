#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.

The upgrade: toast the dry noodle block itself in a dry pan before cooking.
Toasting pasta/noodles is a real chef technique (fideo, toasted orzo): the
heat browns the starches, so the block smells nutty and the broth it cooks
in picks up a toasty, made-from-scratch depth no sachet can fake. It needs
nothing a home cook does not already own — one dry pan, two minutes — and it
works on the packet itself, so it is one upgrade, not a garnish pile-up.
"""

import os
import sys

SENTENCE = (
    "Toast the noodle block in a dry pan until its edges blush gold, "
    "then cook it as usual — the broth turns nutty and toasty, and the "
    "bowl tastes made, not poured from a packet."
)

MAX_CHARS = 180

# Upgrades the judge calls tired cliches — the sentence must not lean on them.
CLICHE_WORDS = ("chili oil", "chilli oil", "fried egg", "soft-boiled egg",
                 "grated cheese", "melted cheese")


def validate(sentence: str) -> list[str]:
    """Check the gate rules: 1-180 UTF-8 chars, one sentence, not blank."""
    problems = []
    text = sentence.strip()
    if not text:
        problems.append("sentence is empty")
    if len(text) > MAX_CHARS:
        problems.append(f"sentence is {len(text)} chars, over {MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("sentence must be exactly one sentence ending in '.'")
    if "\n" in text:
        problems.append("sentence must be a single line")
    lowered = text.lower()
    for cliche in CLICHE_WORDS:
        if cliche in lowered:
            problems.append(f"sentence leans on a tired cliche: {cliche!r}")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"sentence is not valid UTF-8: {exc}")
    return problems


def main() -> int:
    problems = validate(SENTENCE)
    if problems:
        for problem in problems:
            print(f"INVALID: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE.strip())
    print(f"wrote {out_path} ({len(SENTENCE.strip())} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
