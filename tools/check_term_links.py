"""Check every link of projections/terms_a_to_z.md against the documents.

It shares no code with vocab_index.py, which writes the page. It reads the finished page and
the raw documents, and asks what a reader would ask:

  - does each link open a document that exists, at a mark that exists once?
  - does the link show the title of the document it opens?
  - does the word stand close to its mark?
  - does the page list every mark in the documents?
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "projections" / "terms_a_to_z.md"
ROW = re.compile(r"^\| (.+?) \| \[(.+?)\]\((.+?)#(.+?)\) \|$")
ANCHOR = re.compile(r'<a id="(term-[a-z0-9-]+)"></a>')


def main() -> int:
    problems, listed = [], set()
    for line in PAGE.read_text(encoding="utf-8").splitlines():
        row = ROW.match(line)
        if not row:
            continue
        word, shown, target, ident = row.groups()
        listed.add(ident)
        path = (PAGE.parent / target).resolve()
        if not path.is_file():
            problems.append(f"{word}: {target} does not exist")
            continue
        text = path.read_text(encoding="utf-8")
        if text.count(f'id="{ident}"') != 1:
            problems.append(f"{word}: {path.name} holds the mark {ident} {text.count(ident)} times")
            continue
        title = text.splitlines()[0].removeprefix("# ")
        if not shown.startswith(title):
            problems.append(f"{word}: the link shows '{shown}' and opens '{title}'")
        near = re.sub(r"<[^>]+>|[^a-z]+", " ", text[text.index(ident):][:320].lower())
        stem = re.sub(r"[^a-z]+", " ", word.lower().split(" (")[0]).split()[-1][:5]
        if stem not in near:
            problems.append(f"{word}: the word does not stand near its mark in {path.name}")
    marks = [m for p in sorted((ROOT / "spec").glob("*.md")) for m in ANCHOR.findall(p.read_text(encoding="utf-8"))]
    problems += [f"{m}: marked in the documents, and missing from the page" for m in sorted(set(marks) - listed)]
    if not listed:
        problems.append("the page lists no term")
    for p in problems:
        print(f"  {p}")
    print(f"{len(listed)} links, {len(marks)} marks, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
