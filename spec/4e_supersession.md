# Supersession

## 1. Scope

Things get replaced. Then someone asks: what does the old name mean now, and who still relies on it?
**Supersession** is the relation that answers. It says that one governed thing stands down in favor of
another.

| Question | Where to look |
|---|---|
| What does "X supersedes Y" say, and who says it? | §§2–3 |
| May anything still refer to the old thing? | §4 |
| Can we still look at it? | §5 |
| May anyone delete it? | §6 |
| Do I need a new name for my change? | §7 |
| What about those who depend on the old thing? | §7.1, §8 |
| How does this standard itself change? | §9 |

**Example (informative).** One workflow both accepted applicants and opened their accounts. Its owner
splits it in two. Two new workflows appear, and one of them declares that it supersedes the old one.
Every reference to the old workflow moves in the same change. Nobody can start the old workflow again.
An auditor can still read it, because last year's decisions ran under it.

The subject is **any governed thing**: an artifact, a kind, a category, a profile, a snapshot and a
document of this family (§9). Identity & Addressing specifies what an identity is. Governed
Transformation specifies how a system changes.

This document introduces the terms **successor**, **predecessor**, **referential closure**,
**retirement**, and **retention condition**.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. What supersession is

**Supersession is a declared relation between two exact identities.** Where `X` supersedes `Y`, `X`
is the <a id="term-successor"></a>**successor** and `Y` the <a id="term-predecessor"></a>**predecessor**. The relation is a governed fact like any other:
declared, admitted, determined and evidenced.

Supersession is **not a resolution rule.** A reference names an exact identity and keeps naming it.
Supersession never makes a reference resolve somewhere else. It silently redirects, upgrades or
aliases nothing.

A resolution rule would make a reference mean different things at different times.

**A deletion, a rename, a deprecation in prose or abandonment does not supersede a thing**
(Conceptual Model, *supersession*). Those are events. Supersession is a declaration.

## 3. Supersession is declared on the successor

The relation is stated **once, on the thing being authored**. The successor names its predecessor.

- Construction establishes both sides from that one declaration: the successor's claim and the
  predecessor's stood-down state. **A relation stated twice can disagree with itself.** One of the two
  statements would then be authoritative, with nothing saying which.
- A successor that names no predecessor supersedes nothing. A predecessor recorded as superseded by
  nothing is a defect, and a realization MUST refuse it.
- This document does not specify what form the declaration takes.

**A snapshot that replaces another names it, on the successor, in the same way.** The artifacts whose
canonical forms differ between the two follow from the two snapshots. Nobody declares them by hand.

## 4. Referential closure

<a id="term-referential-closure"></a>**Referential closure** is the property that nothing in a governed system refers to a superseded
thing, except the supersession declaration that names it.

> **Where `X` supersedes `Y`, nothing in the governed system may reference `Y`.**

This rule makes supersession mean something rather than merely record something. Without it, a
stood-down thing is annotated and still carries weight. The annotation then misleads every reader who
trusts it.

- The requirement is **strict**: *no* reference, not just *no executable reference*. **A system that
  mentions a retired identity has not finished retiring it.**
- **The rule forbids a dependency on the predecessor, not the record of its retirement.** The
  supersession declaration that SU-3 requires necessarily names `Y`. It is the one reference that does
  not make `Y` carry weight. It is what establishes that `Y` does not. Its exclusion leaves the strictness
  above intact. Every other mention stays forbidden, including a mention in prose. A realization
  that cannot tell the two apart has not implemented referential closure.
- Construction MUST determine closure, together with every other reference obligation (AI-5,
  GC-3). A dangling reference to a superseded thing MUST refuse the composition.
- Closure is a **composition obligation** (GC-11). It quantifies over the whole, and no part can
  discharge it. Each domain may be free of such references and still compose into a system that is
  not.

So retiring something is **not complete when the successor exists.** It is complete when nothing
refers to the predecessor. Re-pointing the referrers is part of the transformation that retires it,
not follow-up work.

## 5. Unreachable is not absent

A superseded thing is **excluded from what can be reached** and **retained in what can be examined**.

| | Superseded thing |
|---|---|
| reachable by execution | no — excluded from every projection execution consumes |
| reachable by reference | no — referential closure forbids it (§4) |
| present in the canonical record | **yes**, while a retention condition holds (§6) |
| visible to inspection | **yes**, while a retention condition holds (§6) |

**Reachability is determined within the composition.** The rows above state what the composition's own
closure establishes. A party outside the composition may name a superseded identity directly. That
closure does not constrain such a party. The reason is not that the supersession is incomplete. The
composition cannot enumerate parties it does not carry. Such a party is informed, not prevented (§8).

**The record of what a system once contained is evidence.** Removing it destroys the ability to
establish what the system was at some earlier point. Evidence exists to preserve exactly that (EV-1).
A system that cannot answer *what was authoritative last year* has lost something no current
correctness can recover.

So a superseded thing stops being reachable. It does not stop having existed. It stays in the record
for as long as anything can still ask about it. §6 states when that is.

## 6. Retirement is not deletion

**No mechanism deletes.** Construction, sealing, the agent performing execution and inspection all
leave retired things in place.

<a id="term-retirement"></a>**Retirement** is the declared withdrawal of a governed thing from use. A retired thing stays where
it is, with its stood-down state declared. **Deletion is a separate, deliberate human act.** Deletion
is not supersession. It produces no supersession relation and leaves no successor.

A mechanism that deleted on supersession would make retirement and destruction the same act. Every
retirement would then be irreversible by default.

### 6.1 When deletion is not permitted

A <a id="term-retention-condition"></a>**retention condition** is a standing reference that obliges a system to keep a superseded thing.
A system MUST keep a superseded thing while any retention condition holds. A retention condition holds
while any of the following names the superseded thing, or names a sealed snapshot that contains it:

- a sealed snapshot that is still a system's baseline;
- a conformance claim that has not itself been withdrawn or superseded;
- an evidence record still within the retention period its profile declares (Evidence, Attestation &
  Provenance §11).

Each condition marks something that can still ask about the superseded thing. A baseline may be
inspected. A claim may be evaluated. Retained evidence may be re-derived, and a re-derivation needs
what the evidence names (EV-16). A deletion while any of these stands would leave a question that the
record can no longer answer.

### 6.2 How deletion is permitted

When no retention condition holds, a person MAY decide to delete a superseded thing. The deletion is
governed like any other change:

- **A deliberate human act decides it.** A realization may carry out a deletion that a person
  decided. It never decides one (SU-8).
- **It is a governed transformation** of the system that holds the thing (TR-1). It is determined
  under the closure in force, and it is evidenced.
- **Its record names** the deleted identity, the party that decided the deletion, and the
  determination that no retention condition held.

The deletion record outlives the deleted thing. A party that later meets the identity can establish
that it existed, that it was superseded, and that someone deliberately removed it when nothing still
depended on it.

## 7. Supersession and amendment

Supersession and amendment are **both available**, and they are different acts:

| | Changes | Predecessor |
|---|---|---|
| **amendment** | the thing itself, in place — a whole redeclaration (TR-19) | there is none; there is one thing, changed |
| **supersession** | nothing; a new thing exists and the old is stood down | retained, unreachable |

- **Amendment is the ordinary case.** Nothing here mandates supersession. A system that supersedes on
  every change has made every change a cascade.
- A system chooses supersession where the predecessor's identity must stay distinguishable. That is
  the case when something claimed it, executed under it, or must be able to name it later.
- **A change of declared semantics arrives in a new snapshot** (ID-5). The artifact keeps its
  identity there. A designer still supersedes one identity with another when the old name must go,
  such as when one artifact splits in two. That supersession stays declared, and SU-1 to SU-10
  govern it. Disuse is not supersession (§2).

**What amendment may change follows from this, and is worth stating outright.** Within one
snapshot, amendment covers everything about a declaration except its declared semantics. That
includes representation, encoding, presentation, correction of a rendering, and anything KV-8 says
leaves the canonical form unchanged. **An in-place change to declared semantics within one snapshot
is not an amendment.** It would give one identity two meanings in one snapshot. Every reference to
it would then resolve to something it was not admitted against.

How much text moved does not tell the two apart. A whole redeclaration that leaves the declared
semantics identical is an amendment. A single field change that alters what the artifact means is
not, however small the edit looks in a diff.

### 7.1 A change and those who depend on it

A declaration often has dependents: a workflow that calls a contract, a domain that listens to an event,
records that fit a record type. A change has three honest ways to treat them.

| The change | What happens to dependents |
|---|---|
| **keeps everything they use** | nothing. A new optional value is an example |
| **moves them in the same release** | each one changes together with what it uses |
| **takes a new identity** | the old declaration stays, and dependents move when they are ready |

In the third way, both identities stay in use for a while. The new declaration names the old one as
superseded only when the last dependent has moved, because nothing may refer to a superseded thing (§4).

Any other change breaks somebody without telling them. Construction can find each dependent inside a
composition, so it refuses such a change. Members of a composition release on their own schedules. The
manifest pins the releases that work together, and construction judges each listener against the release
that the manifest pins (Composition & Federation §5).

### 7.2 When the purpose changes

An identity belongs to a purpose. Suppose a workflow starts to serve another business capability. Its
name would then mislead every reader. The designer gives the new purpose a new identity and declares
what it supersedes. So an atomic workflow keeps one identity from its first design to its retirement.

## 8. What supersession invalidates

Supersession has a blast radius, and it differs by subject. **Each one is a determination to make,
not a consequence to discover afterwards:**

| Superseded | Invalidates |
|---|---|
| **an artifact** | every reference to it, which MUST be re-pointed or itself retired (§4) |
| **a kind** | every artifact declared under it, every contract referencing it, and every projection derived from those artifacts (Kind Vocabulary §6) |
| **a semantic category** | every category contract, every kind classification, and every cross-cutting obligation stated in terms of it (Governance Semantic Ontology §9) |
| **a profile** | nothing retroactively — systems that claimed the predecessor claimed what they claimed; whether they satisfy the successor is a fresh question (Normative Platform Profile §9) |
| **a snapshot** | nothing already executed; the successor becomes the baseline, and the predecessor remains what it was |

People most often get the profile row wrong. **A superseded profile does not reach backwards.** A
claim discharged against it was discharged against it, and stays so. Re-evaluating that claim against
the successor is a new evaluation with a new result (CF-1).

**A blast radius is determined over the composition.** A supersession MUST determine what within the
composition it affects. It cannot determine what outside the composition holds the predecessor's
identity. A composition that cannot enumerate its callers cannot enumerate what to include.
**Supersession does not redirect a caller. The caller moves.** A party that keeps naming a
predecessor meets a refusal. That is correct behaviour: the caller still names something retired,
because nobody has told it.

This is a limit on what a supersession can determine. It does not permit leaving the blast radius
undetermined. Where a system does know its external callers, informing them is that system's
obligation. It is not a property of the supersession relation.

## 9. This family supersedes itself the same way

The documents of this family are governed things. **Their revision is supersession in exactly the
sense above.** It is the same reflexive move that makes governance govern itself (Governance Standard
§6).

- **A revision of a document supersedes the revision it replaces.** The relation is declared, not
  inferred from a number or a date.
- **Referential closure applies.** A family document that refers to a superseded revision of another
  is a defect in this family, found the same way.
- **The blast radius applies.** Revising a term in Part I invalidates every document that used it.
  Revising an invariant invalidates every conformance claim discharged against it.
- **A claim is against a named revision** (CF-1). A later revision does not reach backwards into
  claims discharged against an earlier one. Profiles follow the same rule (§8).
- **A snapshot supersedes the snapshot it replaces** in the same way a revision of this family
  supersedes its predecessor.

No outer mechanism governs the family's evolution. There is this document, applied to itself.

## 10. What this document does not specify

- **The form of the declaration**: how a successor names a predecessor, or how a stood-down state is
  expressed.
- **What projections a system carries**, and so which ones exclusion operates over. A profile selects
  them (Projection Standard; Normative Platform Profile §7).
- **Whether any particular thing should be superseded or amended.** A system determines that under
  its own governance.
- **Retention periods** for what is retained but unreachable. That is a profile's question (Evidence,
  Attestation & Provenance §11).
- **How a revision of this family is proposed, reviewed and admitted.** That is process, not
  semantics. It belongs with the family's own membership rules (Open PGC Standard — Document Set §5).
- **How a system informs parties outside the composition** that an identity they hold has been
  superseded (§8).

## 11. Normative invariants

- **SU-1.** Supersession MUST be a declared relation between two exact identities, and MUST NOT cause
  any reference to resolve to a different identity (§2).
- **SU-2.** A realization MUST treat a thing as superseded only through a declared relation, never
  through deletion, renaming, deprecation in prose, or disuse (§2).
- **SU-3.** The successor MUST declare the relation, once. A realization MUST establish both sides
  from that declaration (§3).
- **SU-4.** A realization MUST refuse a predecessor recorded as superseded by nothing (§3).
- **SU-5.** Where `X` supersedes `Y`, the governed system MUST NOT reference `Y` except in the
  supersession declaration SU-3 requires. Construction MUST determine that closure (§4).
- **SU-6.** A realization MUST determine referential closure over the whole composition (§4).
- **SU-7.** Every projection that execution consumes MUST exclude a superseded thing. The canonical
  record MUST keep it, reachable by inspection, while any retention condition of §6.1 holds (§5,
  §6.1).
- **SU-8.** A mechanism MUST NOT delete a superseded thing (§6).
- **SU-9.** A supersession MUST determine its blast radius over the composition rather than leave
  it for someone to discover. A reader MUST NOT treat it as determining the state of parties the
  composition does not carry (§8).
- **SU-10.** A superseded profile or family revision MUST NOT retroactively alter claims discharged
  against it (§8, §9).
- **SU-11.** An amendment MUST NOT change an artifact's declared semantics within one snapshot. Such
  a change MUST arrive in a new snapshot (§7, ID-5).
- **SU-12.** A superseded thing MAY be deleted only by a deliberate human act, decided when no
  retention condition of §6.1 holds. The deletion MUST be a governed transformation, and its record
  MUST name the deleted identity, the deciding party, and the determination that no retention
  condition held (§6.2).
- **SU-13.** A snapshot that replaces another MUST name it, and the successor MUST declare the
  relation. A realization MUST work out from the two snapshots which artifacts' canonical forms
  differ, and never take that list from a declaration by hand (§3, §9).
- **SU-14.** A change MUST keep everything its dependents use, move them in the same release, or take a
  new identity. Construction MUST refuse any other change that a dependent in the composition relies on
  (§7.1).

## 12. Conformance

The conformance subject of this document is a **supersession**: a declared relation between two
identities, together with the state of the composition that carries it.

A supersession conforms when all of the following hold:

- it is declared on the successor;
- both sides are established from that declaration;
- nothing in the composition references the predecessor;
- the predecessor is unreachable, and retained while any retention condition holds;
- nothing was deleted while a retention condition held, and every deletion was recorded;
- the invalidation its subject implies was determined, and no dependent in the composition was left behind.

**The dangling reference is the demonstration.** A party establishes a supersession by exhibiting a
composition in which a reference to the predecessor survives, and showing that it is refused. A system
whose supersessions have never refused anything has not established that its closure check can fire.
The first real retirement is a poor moment to discover that (CD-4).
