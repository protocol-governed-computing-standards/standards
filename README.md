# Open Protocol-Governed Computing Standard

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22150615.svg)](https://doi.org/10.5281/zenodo.22150615)

A specification for computing in which the construction and execution of software are governed by
explicit, versioned, machine-consumable declarations rather than by convention, documentation, or
code inspection.

**New to PGC? Read [A Gentle Introduction](spec/0b_gentle_introduction.md)**, one short story about one small shop.

**Ready for the standard? Start with [the Document Set](spec/0z_open_pgc_standard_document_set.md)**, the map of the
family: what it contains, how its documents relate, and where to begin.

**Looking for a word?** [Terms A to Z](projections/terms_a_to_z.md) links each reserved word to its definition.

## Structure

```
spec/0a-0b   Part 0    why this exists, and an introduction  non-normative
spec/0z      Part 0    document set map
spec/1a-1c   Part I    Model
spec/2a-2g   Part II   Governance
spec/3a-3g   Part III  Execution
spec/4a-4e   Part IV   Construction & Transformation
spec/5a-5b   Part V    Interchange
spec/6a-6c   Part VI   Profiles
spec/7a-7b   Part VII  Conformance
```

Parts I–VII are normative. A file identifier is an address, not an identity: documents refer to one
another by name, and an invariant identifier carries its document's prefix — `MB-`, `CA-`, `SM-` —
never a file identifier.

## Status

**`v2`** is the current revision. `VERSION` carries it. `revisions.md` declares that it supersedes `v1`, and lists every
change it makes. The tag `v1` keeps the revision before it.

`v2` adds 108 requirements and removes none, so the family now states 472. It adds the model of a governed system, records and
transactions, interactions, and the federation of domains. It versions snapshots in place of artifacts. A claim discharged
against `v1` keeps standing against `v1`.

A claimant makes a conformance claim about a named subject, under a named profile and a named revision
of this family. There is no unqualified conformance claim.

## Review

**This specification is seeking critical review, not adoption.** Twenty minutes is enough:
read [A Gentle Introduction](spec/0b_gentle_introduction.md) and [Why Protocol-Governed Computing](spec/0a_why_protocol_governed_computing.md), then answer one
question:

> **Where did this stop making sense to you?**

Post the answer in [Discussions](https://github.com/protocol-governed-computing-standards/standards/discussions). A precise point of
confusion helps as much as a counterargument. If something else already does this, we want to know.

Readers who did not build the reference realization supplied eighteen of the twenty-eight changes
that revision `draft-3` declared. A finding that survives review becomes a declared change against a named
predecessor; a finding declined is recorded with the reason.

## Relationship to implementations

This repository contains the standard and nothing else. A reference realization exists separately;
it demonstrates that these documents are satisfiable, and establishes nothing about what conformance
requires. Where a document and a realization disagree, the document governs.

## Licence

Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
