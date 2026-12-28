"""Compare each requirement's identifier and force words between the committed spec and the working tree.

    python3 -I tools/check_force_words.py <standards repo> [<doc prefix>...]

A requirement is a list item that opens with a bold identifier, `- **XX-n.**`, and runs to the next
list item, blank line or heading. For each document it prints the identifiers added or removed, and
each requirement whose sequence of force words changed. Force words outside requirements are counted
per document too, so a rewrite that drops a SHOULD from prose shows up.
"""

import re
import subprocess
import sys
from pathlib import Path

ITEM = re.compile(r"^\s*[-*] \*\*([A-Z]{2,3}-\d+[a-z]?)\.?\*\*")
HEADED = re.compile(r"^#{2,5} ([A-Z]{2,3}-\d+[a-z]?) [—-]")
FORCE = re.compile(r"\b(MUST NOT|MUST|SHOULD NOT|SHOULD|MAY|REQUIRED|SHALL NOT|SHALL|OPTIONAL|RECOMMENDED)\b")


def requirements(text: str) -> tuple[dict[str, list[str]], list[str]]:
    reqs: dict[str, list[str]] = {}
    prose: list[str] = []
    current = None
    headed = None
    for line in text.splitlines():
        h = HEADED.match(line)
        if h:
            headed = h.group(1)
            reqs.setdefault(headed, [])
            current = None
            continue
        if line.startswith("#"):
            headed = None
        if headed:
            reqs[headed] += FORCE.findall(line)
            continue
        m = ITEM.match(line)
        if m:
            current = m.group(1)
            reqs.setdefault(current, [])
            reqs[current] += FORCE.findall(line)
            continue
        if current and line.strip() and not line.lstrip().startswith(("- ", "* ", "#", "|")):
            reqs[current] += FORCE.findall(line)
            continue
        current = None
        prose += FORCE.findall(line)
    return reqs, prose


def main(argv: list[str]) -> int:
    repo = Path(argv[1])
    prefixes = argv[2:]
    docs = sorted(p for p in (repo / "spec").glob("*.md") if not prefixes or p.name.startswith(tuple(prefixes)))
    problems = 0
    for doc in docs:
        rel = doc.relative_to(repo).as_posix()
        old = subprocess.run(["git", "-C", str(repo), "show", f"HEAD:{rel}"], capture_output=True, text=True).stdout
        new = doc.read_text()
        (ro, po), (rn, pn) = requirements(old), requirements(new)
        lines = []
        for i in sorted(set(ro) - set(rn)):
            lines.append(f"  removed {i}")
        for i in sorted(set(rn) - set(ro)):
            lines.append(f"  added {i}: {rn[i]}")
        for i in sorted(set(ro) & set(rn)):
            if ro[i] != rn[i]:
                lines.append(f"  {i}: {ro[i]} -> {rn[i]}")
        if sorted(po) != sorted(pn):
            lines.append(f"  prose force words: {sorted(po)} -> {sorted(pn)}")
        if lines:
            problems += 1
            print(doc.name)
            print("\n".join(lines))
    print(f"{len(docs)} documents compared, {problems} with differences")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
