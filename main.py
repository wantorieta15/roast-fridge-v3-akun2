#!/usr/bin/env python3
"""Roast the Smart Fridge v3 — Akun 2 (@wantorieta15).

Writes one single-line roast to ``entry.txt`` in the output directory
named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).

The joke, new angle for v3: the fridge acts like a nightclub bouncer
towards its own owner — it locks the ice cream at 9pm and flashes the
owner's step count on the door, as if the owner were not on the list.
Different gadget behaviour and different sting from v2 (smart lock
treating the owner as a guest).

Pure Python standard library. The file is written directly with
``open()`` followed by an explicit ``os.chmod(path, 0o644)`` — no
temporary file and no atomic rename, so the grader can read it.
"""

import os

ENTRY = (
    "My smart fridge locked the ice cream at 9pm and flashed my step "
    "count on the door like a bouncer who already decided I am not on "
    "the list."
)

LIMIT = 160


def check(text):
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > LIMIT:
        raise ValueError("entry is %d chars, over the %d limit" % (len(text), LIMIT))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    line = check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
