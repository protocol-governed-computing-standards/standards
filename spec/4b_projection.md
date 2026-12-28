# Projection

## 1. Scope

Different readers need the same governed facts in different shapes: an index, a list, a diagram. A
**projection** is such a shape. A machine derives it from a defined source, and it adds nothing. This
document specifies what makes one trustworthy.

| Question | Where to look |
|---|---|
| What makes something a projection? | §2 |
| Where does it come from, and who says what it carries? | §3, the derivation and its contract |
| May it leave things out? | §4, faithfulness |
| What if it disagrees with its source? | §5 |
| How do we check one? | §6, derive it again |
| What if there are several? | §8 |

**Example (informative).** A system lists its workflows in an index, so that a reader can find each one
by the record type it changes. The index leaves out the steps, and its contract says so. One day the
index shows a workflow that no declaration contains. Somebody derives the index again from the
declarations, and the extra workflow disappears. It never belonged to the system.

Governed Construction produces projections. A snapshot carries them. Execution and inspection read them.
§10 lists common forms, and the list defines nothing.

This document introduces the terms **projection source**, **projection contract**,
**faithfulness**, and **regenerability**. The Conceptual Model, the PGC Model, or Parts II–IV
define every other term it uses.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. What a projection is

A **projection** is a representation with four properties:

| Property | Meaning |
|---|---|
| **derived** | A declared derivation produces it from a defined source (§3). |
| **deterministic** | The same governed source and the same declared semantics yield the same projection (§3). |
| **faithful** | It claims only what its source entails (§4). |
| **regenerable** | A fresh derivation reproduces it from its source at any time (§6). |

**A projection carries meaning that is already settled. It never adds meaning of its own**
(Conceptual Model, *projection*).

A <a id="term-projection-source"></a>**projection source** is the governed information from which a projection derives: one artifact,
several artifacts, or a whole composition. Whoever declares a projection MUST define its source.
A representation that does not state its source is not a projection.
Nothing fixes what it represents.

**Machine-consumable** describes the form, not the audience. A consumer can use a projection without
interpreting it, so machines can consume it. People also read projections, and inspection routinely
serves people (§9).

## 3. Derivation

A **declared derivation** produces a projection from its source.

- **A system MUST declare the derivation.** An undeclared process produces content with unknown
  origin. That content only resembles a projection.
- **The derivation MUST be deterministic.** The same governed source and the same declared
  semantics MUST yield the same projection. A derivation that varies depends on something besides
  the source, and nobody has declared that dependency (GC-10).
- **The derivation MUST NOT consult anything except its source.** It reads no environment,
  no earlier projection, no accumulated state, and no clock.

### 3.1 The projection contract

A <a id="term-projection-contract"></a>**projection contract** governs every projection. It states what the projection carries, what
source it derives that information from, and the declared use of the projection.

The contract makes omissions checkable. Without a contract, an absent element could mean *deliberately
left out* or *lost*, and nobody could tell which. A checker verifies a projection against its contract.

A projection contract states:

- its **source**: the governed information from which it derives;
- its **selection**: what part of that source it carries, and what part it leaves out;
- its **derivation**: how the carried information follows from the source.

## 4. Faithfulness

<a id="term-faithfulness"></a>**A projection is faithful when its source entails every claim that the projection makes.**

Faithfulness means **soundness, not completeness**. A projection may leave things out. It never
adds or alters.

### 4.1 Lossy is not unfaithful

**Projections are lossy by design.** A projection exists because a consumer needs part of
the governed information in a particular shape. A derivation that carried everything would defeat the
projection's purpose.

An omission declared in the projection contract is correct behavior. The following are defects:

- **addition**: a claim that the source does not entail;
- **alteration**: a claim that the source contradicts;
- **undeclared omission**: the absence of something that the contract says the projection carries.

The first two defects make a projection unfaithful. The third defect violates its contract. A
checker can tell the third defect from the first two only because §3.1 requires a contract.

### 4.2 No projection adds meaning

A derivation may compute, index, restructure, resolve, and arrange. **It MUST NOT interpret.**

- It MUST NOT supply a default for information that the source leaves unstated.
- It MUST NOT resolve ambiguity by choosing a reading.
- It MUST NOT introduce semantic enrichment, unsupported annotation, or inference.
- When the source does not determine what the projection needs to carry, the derivation **refuses**.
  It never decides.

Every projection carries derived material: provenance, a derivation record, and identity (§7). This
material is not enrichment. The derivation itself entails it.

A projection that added meaning would be a declaration that nobody authored and no closure
admitted. Consumers would receive it as derived fact. This is the most dangerous form of failure.
The added meaning arrives with the authority of everything around it.

## 5. The source is authoritative

**Where a projection and its source disagree, the source governs and the projection is defective.**

- Governance **never** reads a projection to learn about its source.
- **Nobody may author anything into a projection.** A projection is not a declaration surface.
  Governance never admits or governs content placed there. That content stays outside the
  governed system (MB-1).
- A party MUST NOT edit a projection. An edited projection no longer derives from its source, and
  nobody can establish the relationship between the projection and the source.

Authority always runs from the source to the projection. This rule holds even when the projection
is more convenient, more current, or more widely used than its source. Those facts make a
reversal tempting. They never permit it.

## 6. Regenerability

<a id="term-regenerability"></a>**Regenerability** is the property that a repeated derivation, from the same source
under the same contract, gives the same projection. **A projection MUST be reproducible from its source at any time.**

Regenerability makes faithfulness testable. Derive the projection again and compare the results. A
difference means that the projection is unfaithful or that the derivation is non-deterministic.
Both are findings.

**A projection contains only what its source contains.** If a fresh derivation cannot reproduce
some information, that information did not come from the derivation. Something else introduced it,
and §4.2 forbids that.

A realization MAY retain a materialized projection instead of deriving it on demand. This is a
mechanism decision (RT-5). It changes when the system produces the projection, not what the
projection says.

## 7. Identity, integrity, and provenance

- **A projection's identity derives from the governed content it represents** (AI-9, MB-3), as it
  does for every governed representation.
- **A projection MUST carry provenance** that identifies its source and the derivation that produced
  it (GO-9, EV-12). Without provenance, nobody can establish the source, so nobody can check
  faithfulness. Provenance identifies origin. It does not authorize the projection.
- **Derivation gives a projection no authority** (GO-9). This rule matters most when a projection
  is the form that a consumer reads. In that case, a reader can most easily forget that the
  projection is derived.

## 8. Multiple projections of one source

One source may have many projections. Each projection has its own contract and purpose.

- **All projections of one source MUST be mutually consistent where their carried claims overlap.**
  If two projections of one source entail contradictory claims, at least one projection is
  unfaithful. The contradiction is a finding, not a difference of perspective.
- **No projection is privileged.** One projection may be more complete, more often consumed, or more
  convenient. That fact does not make it the source or make another projection wrong when the
  projections carry different information.
- Consistency concerns what projections *claim*, not what they *carry*. Two projections may carry
  different parts of one source. They never entail different claims about the part they share.

## 9. What projections are for

Only now does this document turn to uses. Projections let a consumer use governed information in
the shape it needs. The consumer can then avoid reading the source and forming its own view of it.

| Consumer | Reads a projection to |
|---|---|
| construction | build on what earlier obligations established |
| execution | traverse structure and resolve references without interpretation |
| inspection | answer questions about the system without altering it |
| verification | compare what a projection carries with the applicable governed determination |

**Each of these consumers consumes a projection. None of them authors one.** A consumer that adjusts
a projection for its own use takes the source's authority and leaves no record of that change.

## 10. Realizations

The following are projections. **None of them defines the concept.** A system may have any, all, or
none of them:

- a **canonical form**: the governed information in one normal form;
- an **index**: an arrangement that lets a reader locate or list information;
- an **address-resolved form**: references replaced with what they resolve to;
- a **structural rendering**: the constructed structure in a form that a person or tool can examine;
- a **vocabulary view**: the named concepts of a system, collected;
- an **evidence view**: evidence or provenance derived and arranged for a consumer. Evidence,
  Attestation & Provenance owns what evidence *is*. An evidence view is a projection of it.

Each item is a projection because it satisfies §2, not because this list names it. A realization
may introduce a projection that this list leaves out. This document governs that projection in the
same way.

## 11. What a projection is not

- **Not a source.** Nobody declares information in it (§5).
- **Not a cache.** A cache is an optimization, and its absence is a miss to fill. A projection is a
  governed representation. When a snapshot must carry a projection, the absence of that projection
  makes the snapshot incomplete (SN-4). A realization can recompute both a projection and a cache,
  so people confuse them easily. They differ in what their absence means.
- **Not a local copy.** A local copy holds another domain's facts as records of the domain that keeps
  it. It may be out of date, and it says by how much (Composition & Federation §7.5). A projection
  always equals what its source yields.
- **Not a summary.** A person composes a summary by judging what matters. A declared derivation
  produces a projection. The projection contract records the judgment about what matters. The
  contract was declared and admitted.
- **Not a copy**, even when it carries everything that the source carries. A derivation under a
  contract makes it a projection. The amount it omits does not change that.

## 12. What this document does not specify

- **What projections a system has.** A profile selects projections, or a kind contract requires
  them.
- **How a projection is encoded, stored, or transported.**
- **What derivations are available.** A derivation qualifies if it is declared, deterministic, and
  consults only the source.
- **Whether a realization materializes projections or derives them on demand** (§6).

## 13. Normative invariants

- **PJ-1.** A projection MUST have a defined source and a declared derivation (§2, §3).
- **PJ-2.** A derivation MUST be deterministic and MUST consult nothing but its source (§3).
- **PJ-3.** A projection contract MUST govern every projection and state the source, selection, and
  derivation (§3.1).
- **PJ-4.** A projection MUST claim only what its source entails (§4).
- **PJ-5.** A projection MUST NOT supply a default, resolve an ambiguity, infer, or silently turn an
  unresolved condition into a resolved one. When the source does not determine what the projection
  would carry, the derivation MUST refuse (§4.2).
- **PJ-6.** A projection MUST NOT omit anything that its contract declares it carries (§4.1).
- **PJ-7.** When a projection and its source disagree, the source MUST govern (§5).
- **PJ-8.** A party MUST author nothing into a projection and MUST NOT edit one (§5).
- **PJ-9.** A projection MUST be regenerable from its source (§6).
- **PJ-10.** A projection MUST carry provenance that identifies its source and derivation (§7).
- **PJ-11.** Derivation MUST NOT confer authority on a projection (§7).
- **PJ-12.** Projections of one source MUST NOT entail contradictory claims (§8).

## 14. Conformance

The conformance subject of this document is a **projection**: a derived representation together
with its contract, provenance, and the derivation that produced it.

A projection conforms when all of the following hold:

- its source and derivation are declared;
- its derivation is deterministic and consults only its source;
- it carries what its contract says and adds nothing;
- it regenerates identically from its source;
- it entails nothing that contradicts another projection of the same source.

**Regeneration, not inspection, establishes faithfulness.** A reader cannot spot a claim that the source
does not entail. An added claim looks exactly like a derived claim, which is why §4.2 calls it the most
dangerous failure. A second derivation and a comparison reveal the difference. Anything that differs did
not come from the source.

The Conformance Test Specification sets out how to test this.
