"""Write projections/terms_a_to_z.md from the marks in spec/, and check the marks.

    python3 tools/vocab_index.py            write the page, and print every finding
    python3 tools/vocab_index.py --check    write nothing; fail on a defect or an out-of-date page

projections/terminology_projection_contract.md governs the page.

Everything here is derived, never authored. The documents declare three things:

  introduction  "This document introduces the terms **x**, **y**, and **z**."
  definition    in 1a, a paragraph opening with "**Term.**"
  mark          <a id="term-x"></a>, invisible, in front of the words that say what x means

The mark declares two facts: x is a reserved word, and here is its definition. This tool
never guesses either one. It reads no section number and no line number, so a definition
may move within a document or to another one, and its mark moves with it.

A term is a PGC term because a document declares or defines it (1a Sec 2, Sec 12). A term
without a mark stays off the page, and the tool prints its name. That is a choice the
documents make: a word whose meaning is plain needs no entry.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

FENCE = re.compile(r"^\s*(```|~~~)")
HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
SECTION = re.compile(r"^##\s+(\d+[a-z]?)\.\s+(.*)$")
BOLD = re.compile(r"\*\*(.+?)\*\*", re.S)
INTRO = re.compile(
    r"introduces?\s+(?:the\s+)?terms?\b(.*?)(?:,?\s+and\s+refines\b|\.\s|\.$|$)", re.S | re.I
)
LEAD_DEFN = re.compile(r"^\*\*([^*]{2,80}?)\.\*\*")
ABBREV = re.compile(r"\s*\(([A-Z][A-Za-z0-9-]{1,12})\)\s*$")

# A bolded lead-in is a definition only if it names a thing. These reject the
# far more common use of paragraph-leading bold: an emphasised full sentence.
SENTENCE_MARKERS = re.compile(
    r"\b(is|are|was|were|be|been|has|have|had|does|do|must|may|shall|should|"
    r"can|cannot|will|would|not|never|always|no|nothing|every|each|MUST|MAY|SHOULD)\b"
)
LEADING_ARTICLE = re.compile(r"^(a|an|the)\s+", re.I)
MAX_TERM_WORDS = 6

MARK = re.compile(r'<a id="(term-[a-z0-9-]+)"></a>')


def slug(term: str) -> str:
    """The identifier a term's mark carries."""
    return "term-" + re.sub(r"[^a-z0-9]+", "-", term.lower()).strip("-")


def normalize(term: str) -> str:
    return re.sub(r"\s+", " ", term.strip().lower())


def variants(term: str) -> list[str]:
    """Surface forms of a term: the term, and the term with its last word pluralized."""
    forms = {term}
    head, _, last = term.rpartition(" ")
    prefix = f"{head} " if head else ""
    if last.endswith("y") and len(last) > 2 and last[-2] not in "aeiou":
        forms.add(f"{prefix}{last[:-1]}ies")
    elif last.endswith(("s", "x", "z", "ch", "sh")):
        forms.add(f"{prefix}{last}es")
    else:
        forms.add(f"{prefix}{last}s")
    return sorted(forms, key=len, reverse=True)


@dataclass
class Site:
    doc: str
    section: str


@dataclass
class Term:
    name: str
    abbrev: str | None = None
    marked: bool = False
    declared_in: list[str] = field(default_factory=list)
    sites: list[Site] = field(default_factory=list)
    occurrences: dict[str, list[int]] = field(default_factory=lambda: defaultdict(list))

    @property
    def definition(self) -> Site | None:
        """The marked site, or the 1a definition of a term without a mark."""
        return self.sites[0] if self.sites else None

    @property
    def home(self) -> str | None:
        site = self.definition
        if site:
            return site.doc
        return self.declared_in[0] if self.declared_in else None


@dataclass
class Doc:
    stem: str
    title: str
    path: Path
    lines: list[str]
    prose: list[bool]
    marks: list[tuple[str, int]] = field(default_factory=list)  # (identifier, line)


def load(spec_dir: Path) -> list[Doc]:
    docs = []
    for path in sorted(spec_dir.glob("*.md")):
        raw = path.read_text(encoding="utf-8").splitlines()
        marks = [(m, i) for i, line in enumerate(raw, start=1) for m in MARK.findall(line)]
        lines = [MARK.sub("", line) for line in raw]
        prose, in_fence = [], False
        for line in lines:
            if FENCE.match(line):
                in_fence = not in_fence
                prose.append(False)
                continue
            prose.append(not in_fence)
        title = next(
            (m.group(2).strip() for m in (HEADING.match(l) for l in lines[:5]) if m),
            path.stem,
        )
        docs.append(Doc(path.stem.split("_")[0], title, path, lines, prose, marks))
    return docs


def sections_by_line(doc: Doc) -> dict[int, str]:
    """Map every line number to the numbered section heading it falls under."""
    mapping, current = {}, ""
    for i, line in enumerate(doc.lines, start=1):
        m = SECTION.match(line)
        if m:
            current = f"Sec {m.group(1)}"
        mapping[i] = current
    return mapping


def paragraphs(doc: Doc):
    """Yield (start_line_number, text) for each prose paragraph."""
    buf, start = [], 0
    for i, (line, is_prose) in enumerate(zip(doc.lines, doc.prose), start=1):
        if not is_prose:
            continue
        if line.strip():
            if not buf:
                start = i
            buf.append(line)
        elif buf:
            yield start, "\n".join(buf)
            buf = []
    if buf:
        yield start, "\n".join(buf)


def harvest(docs: list[Doc]) -> tuple[dict[str, Term], list[tuple[str, str]]]:
    """The terms the documents declare, and the marks that name no declared term."""
    terms: dict[str, Term] = {}
    strays: list[tuple[str, str]] = []

    def get(name: str) -> Term:
        key = normalize(name)
        if key not in terms:
            terms[key] = Term(name=name.strip())
        return terms[key]

    # First, each document's declaration of the terms it introduces, and the definitions of
    # 1a, "**Term.**" opening a paragraph.
    for doc in docs:
        sections = sections_by_line(doc)
        for start, text in paragraphs(doc):
            intro = INTRO.search(text)
            if intro:
                for bolded in BOLD.findall(intro.group(1)):
                    name = re.sub(r"\s+", " ", bolded.strip().rstrip(",.")).strip()
                    if name:
                        term = get(name)
                        if doc.stem not in term.declared_in:
                            term.declared_in.append(doc.stem)

            m = LEAD_DEFN.match(text)
            if not m:
                continue
            raw = re.sub(r"\s+", " ", m.group(1).strip())
            abbrev_match = ABBREV.search(raw)
            name = ABBREV.sub("", raw).strip()
            looks_like_sentence = (
                len(name.split()) > MAX_TERM_WORDS
                or SENTENCE_MARKERS.search(name)
                or LEADING_ARTICLE.match(name)
                or name.endswith("(informative)")  # a label on an example, not a term
            )
            if not name or looks_like_sentence:
                continue
            term = get(name)
            term.abbrev = term.abbrev or (abbrev_match.group(1) if abbrev_match else None)
            term.sites.append(Site(doc.stem, sections.get(start, "")))
    # Outside 1a, a paragraph-leading bold is as often an emphasised sentence as a
    # definition ("**CD-4 applies unchanged.**"). No heuristic separates them
    # reliably, and none should: a term is a PGC term because a document declares
    # it (1a Sec 2), so an undeclared lead site outside 1a is not a term at all.
    for key in list(terms):
        term = terms[key]
        if term.declared_in:
            continue
        term.sites = [site for site in term.sites if site.doc == "1a"]
        if not term.sites:
            del terms[key]

    # Then the marks, which say where each reserved word is defined.
    by_slug = {slug(t.name): t for t in terms.values()}
    placed: dict[str, list[Site]] = defaultdict(list)
    for doc in docs:
        sections = sections_by_line(doc)
        for ident, line in doc.marks:
            placed[ident].append(Site(doc.stem, sections.get(line, "")))
    for ident, sites in placed.items():
        if ident in by_slug:
            by_slug[ident].marked = True
            by_slug[ident].sites = sites
        else:
            strays.extend((ident, site.doc) for site in sites)
    return terms, strays


def count_occurrences(docs: list[Doc], terms: dict[str, Term]) -> None:
    patterns = [
        (
            key,
            re.compile(
                r"(?<![\w-])(?:%s)(?![\w-])" % "|".join(re.escape(v) for v in variants(key)),
                re.I,
            ),
        )
        for key in terms
    ]
    for doc in docs:
        for i, (line, is_prose) in enumerate(zip(doc.lines, doc.prose), start=1):
            if not is_prose or not line.strip():
                continue
            stripped = re.sub(r"`[^`]*`", " ", line)
            for key, pattern in patterns:
                if pattern.search(stripped):
                    terms[key].occurrences[doc.stem].append(i)


def find_defects(terms: dict[str, Term], strays) -> list[tuple[str, str, str]]:
    """Return (severity, invariant, message) for every disagreement found."""
    out = [
        ("defect", "CM-3", f"the mark '{ident}' in {doc} names no term that a document declares.")
        for ident, doc in strays
    ]
    for key in sorted(terms):
        term = terms[key]
        name = term.name

        if term.marked and len(term.sites) > 1:
            out.append((
                "defect", "CM-2",
                f"'{name}' is marked as defined in {', '.join(s.doc for s in term.sites)} — a term is "
                "defined once; a later document refines the concept, it does not redefine the term.",
            ))

        if not term.marked:
            out.append((
                "warning", "-",
                f"'{name}' carries no mark, so the A to Z list leaves it off.",
            ))

        misplaced = [d for d in term.declared_in if term.marked and d != term.home]
        if misplaced:
            out.append((
                "defect", "CM-3",
                f"'{name}' is declared introduced by {', '.join(misplaced)} but marked as defined in "
                f"{term.home}.",
            ))

        if term.marked and not term.declared_in and term.home != "1a":
            out.append((
                "defect", "CM-3",
                f"'{name}' is marked in {term.home} but that document does not declare it "
                "among the terms it introduces.",
            ))

        used_elsewhere = {d for d in term.occurrences if d != term.home}
        if term.home and not used_elsewhere:
            out.append((
                "warning", "-",
                f"'{name}' appears only in {term.home} — vocabulary carried by no other document.",
            ))
    return out


def render_a_to_z(terms: dict[str, Term], docs: list[Doc]) -> str:
    by_stem = {d.stem: d for d in docs}
    letters = defaultdict(list)
    for key in sorted(terms):
        term = terms[key]
        if term.marked:
            letters[key[0].upper()].append(term)
    lines = [
        "# Terms A to Z",
        "",
        "The words this standard reserves for one exact meaning. Each link names the document that",
        "defines the word and opens at the definition.",
        "",
        "The list helps readers find a word. It gives no meanings, and it does not claim to be complete.",
        "The documents govern.",
        "",
        " · ".join(f"[{c}](#{c.lower()})" for c in sorted(letters)),
        "",
    ]
    for letter in sorted(letters):
        lines += [f"## {letter}", "", "| Term | Defined in |", "|---|---|"]
        for term in letters[letter]:
            doc = by_stem[term.home]
            name = f"{term.name} ({term.abbrev})" if term.abbrev else term.name.lower()
            section = term.definition.section.replace("Sec ", " §")
            lines.append(f"| {name} | [{doc.title}{section}](../spec/{doc.path.name}#{slug(term.name)}) |")
        lines.append("")
    lines += ["*`tools/vocab_index.py` writes this page from the marks in the documents. Nobody edits it.*", ""]
    return "\n".join(lines)


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--spec", type=Path, default=root / "spec")
    ap.add_argument("--out", type=Path, default=root / "projections")
    ap.add_argument("--check", action="store_true", help="write nothing; fail on a defect or an out-of-date page")
    args = ap.parse_args()

    docs = load(args.spec)
    if not docs:
        print(f"no documents found in {args.spec}", file=sys.stderr)
        return 2

    terms, strays = harvest(docs)
    count_occurrences(docs, terms)
    defects = find_defects(terms, strays)

    page = args.out / "terms_a_to_z.md"
    text = render_a_to_z(terms, docs)
    n_defects = sum(1 for severity, _, _ in defects if severity == "defect")
    failed = args.check and n_defects > 0
    if args.check:
        if not page.is_file() or page.read_text(encoding="utf-8") != text:
            print(f"  {page.name} is out of date: run python3 tools/vocab_index.py")
            failed = True
    else:
        args.out.mkdir(parents=True, exist_ok=True)
        page.write_text(text, encoding="utf-8")
        print(f"wrote {page}")

    for severity, invariant, message in sorted(defects):
        if severity == "defect" or not args.check:
            print(f"  {severity}{'' if invariant == '-' else ' ' + invariant}: {message}")
    print(f"{len(terms)} terms in {len(docs)} documents, {sum(t.marked for t in terms.values())} marked")
    print(f"{n_defects} defects, {len(defects) - n_defects} warnings")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
