# Projection contract — Terms A to Z

The contract `4b` PJ-3 requires for the terminology projection of this family, declared under
`0z` §5.2. It governs `terms_a_to_z.md`.

**This document is not a document of the family.** It declares no part, states no requirement, and
carries no file identifier.

---

## Source

`spec/` at a named revision. **The revision is part of the source identity**: a terminology index of
`draft-3` is not one of `v0`, and one carrying no revision identifies nothing (`7a` CF-1).

## Selection — what it carries

- every **PGC term** that carries a **mark**. A PGC term is a term a document declares it introduces, or that `1a` defines. A
  term is a PGC term because a document declares it (`1a` §2) — never because a word is bolded,
  capitalized, or load-bearing. Outside `1a` an undeclared paragraph-leading bold is as often an
  emphasised sentence (`7b` §3, "**CD-4 applies unchanged.**") as a definition, and is not carried;
- for each, the **document that defines it**, the section, and a link to the mark.

## Selection — what it does not carry

**`terms_a_to_z.md` does not claim to be complete.** A document leaves a term off the list by giving it no mark.
`tools/vocab_index.py` prints each term left off.

Declared explicitly, because `4b` §3.1 exists so that an absent element is never ambiguous between
deliberately excluded and lost:

- **the meaning of any term.** The index states where a term is defined, never what it means. This
  is the whole of the distinction between an index and a glossary: a glossary would be a second
  statement of the vocabulary, and the family would then have two.
- **any judgment of a definition's quality.** The index locates a definition; it does not grade the
  sentence. A term sited in a section named for it is carried as defined, whatever its prose does.
- **terms of ordinary English**, however load-bearing, that no document declares or defines.
- **the prose that gives a term its force** — the exclusions, the *distinguish from* reasoning, the
  worked consequences — which is the majority of each definition's value and the reason the prose is
  the source rather than a rendering of the index.

**Consequence, stated so no consumer has to infer it:** *this projection is an index of where terms
are defined, not a statement of what they mean.* A consumer that reads a carried entry as the
definition has made a claim the source does not entail — which is the consumer's defect, not the
projection's, because this contract says otherwise.

## Derivation

Mechanical extraction from the Markdown source. Deterministic, consulting nothing but `spec/`
(PJ-2), and regenerable from it alone (PJ-9).

The derivation depends on conventions of the source, and **states that dependence rather than
assuming it**:

- a document declares its terms in a sentence of the form *"This document introduces the terms
  `**x**`, `**y**`, and `**z**`"*;
- a **mark**, `<a id="term-x"></a>`, stands in front of the words that define term *x* (`0z` §4). The
  tool reads the mark and guesses nothing. A definition may move, and its mark moves with it;
- a section heading carries a number.

**A change to any of these changes what this projection carries, silently.** That is the
characteristic failure of a derived index. Earlier derivations looked for definitions by their
wording and by section headings, and sent some terms to the wrong section. The marks replace that
search. The guards are below.

## Verification

The contract is checkable, and a projection that cannot be checked against its contract is the
defect `4b` §3.1 describes:

| Check | Property |
|---|---|
| every mark names a term that its document declares | CM-3, no misplaced ownership |
| no term is marked twice | CM-2, a concept is defined once |
| each A to Z link opens a document that holds the mark once, shows that document's title, and lands near the word | `tools/check_term_links.py`, which shares no code with the extractor |
| the A to Z lists every mark in the documents | the same guard |
| a term a document introduces is marked in that document | CM-3, no misplaced ownership |
| the page equals a fresh derivation | PJ-2, PJ-9; `tools/vocab_index.py --check` |
| — | CM-8 is not checked: ownership is a semantic determination, not a derivable fact |

`tools/checks.sh` runs both tools. If the extractor stops reading some marks, the page loses their terms, and
`check_term_links.py` reports each mark that the page lacks.

## Status against `v2`

```
225 terms · 225 marked, and listed in the A to Z
0 defects · 225 links checked, 0 problems
```

**A clean run is not a claim that the vocabulary is right.** It says the declarations and the
definitions agree — nothing declared and undefined, nothing defined twice.

**CM-8 is not among the checks and cannot be.** Whether a term sits with the document whose subject
matter principally establishes it is a semantic determination: settling it for `candidate` meant
reading `1b` §4 and finding that a Part I document defines **proposal** in terms of it. Nothing
mechanical reaches that. This projection reports where terms are defined; it does not judge whether
that is where they belong.

**Authority.** None. `0z` §5.2 and PJ-7: where this projection and the documents disagree, **the
documents govern.**
