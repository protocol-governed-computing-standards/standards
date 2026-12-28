# Snapshot

## 1. Scope

Execution needs something fixed to run from. That is the **snapshot**: the sealed, complete and
self-identifying form of a governed system. This document specifies what a snapshot is, what it carries
and when a party may accept one.

| Question | Where to look |
|---|---|
| What is a snapshot? | §2 |
| Can anyone change it, and how do we recognize it? | §§3–4, sealing and identity |
| What must it hold? | §§5–6 |
| When may a party run from it? | §7, acceptance |
| Can anything else add behavior? | §8 |
| Does it work the same elsewhere? | §9 |
| How does a system change, and where does the first snapshot come from? | §§10–11 |

**Example (informative).** Somebody receives a snapshot of the applicant system on a memory stick. They
compute its identity from its content, and it matches the identity it bears. They check that nothing is
missing or extra. They now know exactly which rules the system follows, and they never met its builder.
If one byte of the acceptance rule differed, the identity would differ too.

Related subjects belong to other documents. Governed Construction specifies what produces a snapshot.
The Projection Standard, Identity & Addressing, and Evidence, Attestation & Provenance specify
projections, identities and attestations.

This document introduces the terms **constituent**, **self-description**, **execution closure**,
and **acceptance**, and refines the Conceptual Model's **snapshot**. The Conceptual Model, the
PGC Model or Part II defines every other term it uses.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. What a snapshot is

*Refining the Conceptual Model's* **snapshot**: a snapshot is a representation of a governed
system that is:

| Property | Meaning |
|---|---|
| **sealed** | immutable from the moment it is constituted (§3) |
| **complete** | its specification is complete (PGC Model §2.3), and everything required to execute is present in it (§5) |
| **self-identifying** | its identity is derived from its content (§4) |
| **self-describing** | it states what it contains and what it claims (§6) |
| **verifiable** | its integrity and identity can be checked by a party that did not build it (§7) |

A <a id="term-constituent"></a>**constituent** is anything the snapshot carries as part of itself: a projection of a
declaration, an index over those projections, an integrity value, a provenance record, or the
self-description. The snapshot's identity covers every constituent.

**A snapshot is the baseline of the system it represents.** It is what the system currently *is*
(Conceptual Model, *baseline*), and it is the subject that a transformation transforms.

## 3. Sealing

**Sealing** is the act that constitutes a snapshot. It makes the representation immutable and
derives its identity from its content.

- Before sealing, there is a representation under construction. After sealing, there is a snapshot.
  The act is the boundary, not a location or a stage.
- **A sealed snapshot MUST NOT change.** There is no amendment, no patch, no append and no
  correction. A representation that changed after sealing was not sealed.
- **Any change produces a different snapshot**, with a different identity (§4). The two are two
  snapshots, and neither is a revision of the other in place.

**This document leaves open when sealing occurs.** A realization may seal long before execution,
just before it, or when an interaction is admitted. This document requires an order: execution
consumes something already sealed and already verified (§7). The sealing must have happened. When it
happened does not matter.

## 4. Identity

**A realization derives a snapshot's identity from its content, and never assigns it** (AI-9).

- Two snapshots bearing the same identity MUST have identical content.
- Any difference in content MUST produce a different identity.
- A realization MUST NOT allocate, reserve, choose, or carry forward an identity from a predecessor.

Derived identity makes the other properties checkable. An assigned identity attests to whatever the
assigner intended. A derived identity attests to what is actually there, and anyone holding the
content can recompute it.

Identity & Addressing owns how an identity is structured, expressed and resolved. This document
requires only that identity be derived and total over the snapshot's constituents. Equivalent
representations of the same governed content may need to yield one identity. Whether and how they do
is a question for Identity & Addressing, together with the canonical-form rule of the Machine Block
Standard. This document imposes no canonicalization scheme.

## 5. Completeness — execution closure

<a id="term-execution-closure"></a>**Execution closure** is the property of a snapshot that holds all the governed behavior and every
declared dependency its execution needs. **A snapshot has execution closure: everything required to
execute is present within it.**

Execution closure concerns **governed behavior and declared dependencies**. It does not concern the
physical substrate on which a conforming agent performs execution. Compute, storage, scheduling and
network availability are properties of an environment. A snapshot does not carry them as
constituents. If they are missing, the environment has failed. The snapshot is not incomplete.

At execution time, the agent takes all governed behavior and every declared dependency from the accepted
snapshot. It never discovers, fetches or supplies one, and never takes one from the environment. Reaching for
one that the snapshot lacks is a refusal (AI-12). A run's own inputs arrive through declared references
(EX-7). A value from a declared non-deterministic component enters the run as a captured input.

This property makes every other execution guarantee possible:

- determinism, because only the snapshot and the inputs can vary;
- replay, because reproducing an execution requires the snapshot, not an environment;
- portability, because what travels carries its behavior with it;
- verifiability, because anyone can examine what a system can do without running it.

**Completeness is a property of the snapshot, not of the environment it happens to run in.** Suppose
a snapshot executes correctly because a particular agent supplies something the snapshot lacks. That
snapshot is not complete. It has an undeclared dependency, and the dependency is invisible exactly
where it matters.

## 6. Self-description

The <a id="term-self-description"></a>**self-description** is the constituent that states what the snapshot contains and
what it claims. The self-description MUST carry:

| Carries | Establishing |
|---|---|
| **identity** | what this snapshot is (§4) |
| **constituents** | what it contains, enumerably |
| **integrity** | a value over each constituent, and over the whole |
| **provenance** | what it was derived from, and by what construction |
| **claimed profile** | the profile against which it claims evaluation |

- The enumeration MUST be total. A constituent present in the snapshot and absent from the
  self-description is undeclared content, and acceptance MUST refuse it.
- The self-description is itself a constituent, and the snapshot's identity covers it. Suppose the
  self-description sat outside the identity. It would not be part of what the snapshot identifies.
  The claims made about a snapshot could then change while its identity stayed the same, and every
  claim in it would be unfounded.
- **The claimed profile is not self-authored.** A snapshot claims evaluation against a profile it
  does not define. The profile states requirements from outside the system being represented
  (PGC Model §11). A snapshot carries a claim. It does not determine that the claim holds. That
  determination comes from outside it. Without an externally authored profile, the claim
  would be a claim about itself.

**The integrity value over the whole MUST NOT cover itself.** A value computed over a set that
contains that value has no determinate result. Two realizations might resolve the circularity
differently. They would produce incompatible snapshots that both appear to conform. So a snapshot
declares **what the whole-integrity value covers**: a canonically determined set that excludes the
value itself. The exclusion is part of the declaration. Whatever computes the
value follows it.

The coverage leaves out the value itself and nothing else. It keeps every constituent and every claim the
self-description makes. No derived value may count among its own inputs, even through another derived value.

This is a requirement on the declaration, not a choice of mechanism. This document does not specify
which function computes the value, how constituents are serialized, or how the set is ordered (§10).
It does require the covered set to be determinate and declared, and to exclude the value.

This document does not specify what form the self-description takes. It requires that the
self-description exists, is total, is covered by the identity, and declares what its integrity value
covers.

## 7. Verification and acceptance

<a id="term-acceptance"></a>**Acceptance** is the determination by which an execution agent takes a snapshot as its input, once
it has verified the snapshot's integrity, identity, contents and profile. Acceptance is a governed
determination, not a load.

Before anything executes against a snapshot, the accepting party MUST establish all of the following:

1. **Integrity.** Each constituent matches the integrity value the self-description carries for it.
2. **Identity.** The identity derived from the content matches the identity the snapshot bears.
3. **Totality.** The self-description enumerates every constituent present, and every constituent
   it enumerates is present.
4. **Profile.** The accepting execution context conforms to the profile the snapshot claims.

**If any check fails, the accepting party MUST refuse the snapshot. Execution MUST NOT proceed against it.**
There is no partial acceptance, no acceptance with warnings, and no acceptance of the constituents that
did verify.

**Anyone can verify a snapshot.** The four checks need the snapshot and nothing from its producer. So a
party that distrusts the producer can still perform them.

**A snapshot may consist of parts.** One party may seal the behavior and another may seal the bindings
later. Each part then names the parts it rests on. A snapshot runs only when all its parts are present
and fit together.

A snapshot that fails verification is not a damaged snapshot to work around. Nobody can establish
its relationship to what was constructed. An execution of it would produce evidence attesting to a
determination that never happened.

## 8. The sole-input rule

**Only behavior present in the snapshot may enter execution.**

- The snapshot is the sole source of governed behavior for the executions performed against it.
- An agent MUST NOT supplement it: not with configuration, not with defaults, not with anything found
  in an environment, and not with anything carried over from a previously accepted snapshot.
- Interactions and their payloads are inputs to execution, not sources of behavior. **An interaction
  may select among declared alternatives. It MUST NOT introduce one.** It selects among what the
  snapshot already contains, and never extends it.

This is the execution-time face of AI-1. If behavior can enter from outside the snapshot, the
snapshot is no longer the authority. It has become a default that something else may override.

## 9. Portability and equivalence

A snapshot is a governed artifact, and it **travels**. It is bound neither to the mechanism that
produced it, nor to the agent that executes it, nor to the environment either one ran in.

- **The same snapshot, the same inputs and the same initial state produce the same governed
  consequences on any conforming agent** (SM-10, AI-9). Observations that are not governed
  consequences, such as timings and environmental measurements, may differ. The equivalence still
  holds. The inputs include every captured input (Conceptual Model, *captured input*).
- **A deployment decision changes where execution happens. It MUST NOT change what execution
  means.**

Suppose two agents execute one snapshot and reach different governed consequences. That establishes
that at least one of them does not conform. Derived identity and execution closure together make
this detectable. It is not a matter of opinion about implementations.

## 10. Change

**A snapshot changes by being replaced, never by being modified.**

A governed transformation produces the next snapshot from the current one (PGC Model §10). That
act leaves the predecessor unchanged, exactly what it was. The successor supersedes it. Supersession
covers what becomes of references to the predecessor.

- **To correct a snapshot, construction builds another one.** There is no repair in place. A
  realization that offers one has an ungoverned path into what execution consumes.
- A snapshot's identity says nothing about its order relative to another. That one snapshot
  supersedes another is a declared relation. Nobody can derive it from their identities.

## 11. The first snapshot

Genesis constitutes a system's first snapshot from the empty governed state. The proposal's declared
governance and the profile it claims compose its closure (PGC Model §11).

It is a snapshot in every respect this document requires: sealed, complete, self-identifying,
self-describing and verifiable. **Genesis constrains where its closure came from. It relieves it of
nothing.** A party may not accept a first snapshot that is incomplete, unverifiable, or
self-certifying against a profile it authored.

## 12. What a snapshot is not

People often mistake a snapshot for four other things. Each mistake has a consequence:

- **Not a build artifact.** It is a governed representation that construction happens to produce. If
  someone treats it as a build output, they assume rebuilding it is routine and its identity
  incidental.
- **Not a serialization of the source.** It contains projections of declarations. Those carry what
  the kind contracts project, not a copy of everything declared (MB-13). Nobody can recover a
  snapshot into its sources, and it is not meant to be recoverable.
- **Not a cache.** Nothing in it is a materialized convenience that could be recomputed if absent.
  Absence is not a miss to fill. It is incompleteness (§5).
- **Not a package.** Its constituents are not independently meaningful units to select among. A
  party accepts a snapshot whole or refuses it whole (§7). **A constituent's presence grants no independent
  authority to consume, modify or replace it.**

## 13. What this document does not specify

- **How construction produces a snapshot.** Governed Construction covers that. It permits one mechanism or
  several, ahead of time or on admission.
- **What its constituents look like.** The Projection Standard owns projections, indexes and their
  faithfulness.
- **What integrity mechanism is used.** Any mechanism is admissible that lets a party who did not
  build the snapshot detect a difference in content.
- **How identity is structured or resolved.** Identity & Addressing covers that.
- **What profiles exist.** A snapshot claims one. Part VI owns which profiles exist.

## 14. Normative invariants

- **SN-1.** A snapshot MUST be immutable from the moment of sealing. Any change MUST produce a
  different snapshot (§3).
- **SN-2.** A realization MUST derive a snapshot's identity from its content. The identity MUST cover
  every constituent, and the realization MUST NOT assign it (§4).
- **SN-3.** Two snapshots bearing the same identity MUST have identical content (§4).
- **SN-4.** A snapshot MUST have execution closure: it MUST hold all the governed behavior and every declared
  dependency its execution needs. A run's declared inputs and the physical substrate lie outside this
  requirement (§5).
- **SN-5.** A snapshot MUST carry a self-description enumerating its constituents, their integrity,
  its provenance, and the profile it claims (§6).
- **SN-6.** The self-description MUST be a constituent and MUST be covered by the snapshot's identity
  (§6).
- **SN-7.** The claimed profile MUST NOT be authored by the snapshot that claims it (§6, §11).
- **SN-8.** A snapshot MUST be verified for integrity, identity, totality, and claimed profile before
  anything executes against it (§7).
- **SN-9.** A snapshot that fails any acceptance check MUST be refused whole. Partial acceptance
  MUST NOT occur (§7).
- **SN-10.** Execution MUST NOT acquire behavior from outside the accepted snapshot (§8).
- **SN-11.** The same snapshot, inputs, and initial state MUST produce the same governed consequences
  on any conforming agent (§9).
- **SN-12.** A snapshot MUST NOT be modified in place. Change MUST proceed by constructing a successor
  (§10).
- **SN-13.** A first snapshot MUST satisfy every requirement above. Genesis MUST NOT relieve it of
  any (§11).
- **SN-14.** A snapshot MUST declare what its whole-integrity value covers, and that covered set
  MUST NOT contain the value itself (§6).
- **SN-15.** Where a realization seals a snapshot in parts, each part MUST name the parts it rests on. A
  party MUST refuse a snapshot with a part missing (§7).
- **SN-16.** A snapshot MUST let a party perform every check of §7 without its producer (§7).

## 15. Conformance

The conformance subject of this document is a **snapshot**, together with the acceptance
determination made about it.

A snapshot conforms when two conditions hold:

- it is sealed, content-identified over every constituent, complete for execution, and
  self-describing in the terms §6 requires;
- the party accepting it can establish all four checks of §7 without access to whatever produced it.

**Successful execution is weak evidence of any of this.** The reason lies in snapshots, not in test
design. A snapshot with an undeclared environmental dependency executes successfully in the
environment that supplies the dependency. To check closure, examine every reachable dependency
against the sealed contents. To check independent verification, perform all four acceptance checks
without the producer, and include a corrupted or substituted constituent. One refusal does not show that
every required check works.

The Conformance Test Specification owns which demonstrations a claim requires, how to design them,
and how to evaluate their results. This document says what a snapshot must be.
