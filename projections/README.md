# Projections

Derivations of the standard in `spec/`. A projection is a representation of the family, never a
member of it (`0z` §5.2, `4b`).

**Nothing here is a document of the family.** These files declare no part, state no requirement, and
carry no file identifier. None appears in `0z` §2.

**None of them carries authority.** Where a projection and the documents disagree, **the documents
govern** (PJ-7, PJ-11). A projection is not a second statement of the family.

## What is here

| Projection | Contract | State |
|---|---|---|
| `terms_a_to_z.md`: one line per reserved word, with a link to its definition | `terminology_projection_contract.md` | generated |
| `requirement_index.md` | `requirement_projection_contract.md` | generated |

## Regenerating

Both projections are produced by `tools/` and are regenerated rather than edited. Hand edits are
discarded on the next run.

```
python tools/vocab_index.py                  # terms; prints every finding
python tools/vocab_index.py --check          # writes nothing; fails on a defect or an out-of-date page
python tools/check_term_links.py             # every link of the A to Z, run separately

python tools/requirement_index.py            # requirements
python tools/requirement_index.py --check
python tools/check_requirement_count.py      # the count guard, run separately
```

**The count guard is a separate script on purpose.** It shares no code with the extractor and counts
against `0z` §2 rather than re-reading the documents. A guard that fails the same way as the thing it
guards is not a guard — which is how the previous requirement harvest reported two documents as
empty and passed every check it had.

**A projection names the revision it derives from** (`7a` CF-1). Each contract carries the figures
for the revision it was last harvested against.
