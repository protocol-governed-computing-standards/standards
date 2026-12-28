"""Flag sentences that break the standard's writing rules a script can see.

    python3 -I tools/check_style.py <file>... [--list]

Rules checked: a sentence over 25 words (rule 2), a passive verb (rule 1), a sentence that opens
with an "-ing" word (rule 4), and a double negative such as "not ... unless" (rule 3). Code blocks,
tables and headings are skipped. Prints counts per file, and with --list each flagged sentence.
"""

import re
import sys
from pathlib import Path

PASSIVE = re.compile(r"\b(is|are|was|were|be|been|being)\s+(\w+ly\s+)?(\w+ed|made|done|given|taken|known|shown|held|found|built|written|seen|kept|set|put|brought|chosen|drawn|met|run|sent|bound|stated|meant)\b", re.I)
ING = re.compile(r"^(\*\*)?[A-Z][a-z]+ing\b")
DOUBLE = re.compile(r"\b(not\b[^.]{0,60}\bunless|nothing\b[^.]{0,60}\bexcept|\bno\b[^.]{0,40}\bwithout|does not fail to|not un\w+)\b", re.I)


def sentences(text: str):
    body, fence = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            fence = not fence
            continue
        if fence or line.startswith(("#", "|")) or not line.strip():
            body.append("\n")
            continue
        body.append(line.strip())
    joined = " ".join(body)
    for para in re.split(r"\s*\n\s*", joined):
        for s in re.split(r"(?<=[.!?])\s+(?=[*A-Z(`])", para):
            s = re.sub(r"^[-*]\s+", "", s.strip())
            if s:
                yield s


def main(argv):
    show = "--list" in argv
    files = [a for a in argv[1:] if a != "--list"]
    for f in files:
        counts = {"long": 0, "passive": 0, "ing": 0, "double": 0}
        flagged = []
        for s in sentences(Path(f).read_text()):
            plain = re.sub(r"[*_`]", "", s)
            words = len(plain.split())
            tags = []
            if words > 25:
                tags.append("long")
            if PASSIVE.search(plain):
                tags.append("passive")
            if ING.match(plain):
                tags.append("ing")
            if DOUBLE.search(plain):
                tags.append("double")
            for t in tags:
                counts[t] += 1
            if tags:
                flagged.append((tags, s))
        n = sum(1 for _ in sentences(Path(f).read_text()))
        print(f"{Path(f).name[:40]:40} {n:5} sentences  long {counts['long']:3}  passive {counts['passive']:3}  ing {counts['ing']:3}  double {counts['double']:3}")
        if show:
            for tags, s in flagged:
                print(f"   [{','.join(tags)}] {s}")


if __name__ == "__main__":
    main(sys.argv)
