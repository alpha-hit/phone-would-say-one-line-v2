#!/usr/bin/env python3
"""Phone Would Say v2: a deterministic one-liner generator.

The program reads its own source, counts two things in it, and builds the
phone's complaint from those numbers, then writes the single line to
entry.txt in $MAKEFUN_OUTPUT_DIR. Two runs produce byte-identical output.
"""
# The joke's numbers come from this file itself, never from the network.
# YEARS counts the comment lines; SLIPS counts 'duck' in the template.
# Keep the counts pinned: the asserts fail loudly if a later edit moves them.
# Six years of loyal autocorrect, one slip, and suddenly the phone is the villain.
# The twist is the phone's: it was tired, and thumbs are terrible keyboards.
import os

WORDS = {1: "ONE", 2: "two", 3: "three", 4: "four", 5: "five",
         6: "six", 7: "seven", 8: "eight", 9: "nine"}

TEMPLATE = (
    "I fixed your typos for {years} years and the {slips} time I let "
    "'duck' slip through to your boss, I'm the villain? I was tired. "
    "You type with your thumbs."
)


def build_line():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "main.py"), encoding="utf-8") as handle:
        source = handle.read()
    years = sum(1 for line in source.splitlines() if line.lstrip().startswith("#"))
    slips = TEMPLATE.count("duck")
    total_lines = len(source.splitlines())
    assert years == 6, f"expected 6 comment lines, counted {years}"
    assert slips == 1, f"expected 1 duck, counted {slips}"
    assert total_lines > 30, "source shrank unexpectedly; counts may be stale"
    line = TEMPLATE.format(years=WORDS[years], slips=WORDS[slips])
    assert "\n" not in line and len(line.split()) < 40, "line must stay one tight line"
    return line


def main():
    line = build_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == line + "\n", "entry.txt does not match the built line"
    print(line)


if __name__ == "__main__":
    main()
