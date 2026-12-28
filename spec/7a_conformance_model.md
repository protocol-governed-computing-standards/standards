# Conformance Model

## 1. Scope

Somebody says: "Our system conforms." What exactly does that mean, and why should anyone believe it? This
document specifies what a claim of conformance must say, and what settles it.

| Question | Where to look |
|---|---|
| What must a claim name? | §2, four things |
| What can a claim be about? | §3 |
| When is a claim settled? | §4 |
| Must my system look like the reference? | §5, no |
| Which kind of evidence fits which rule? | §7, four classes |
| How do we show that something can never happen? | §§7.2, 8 |
| What if there are more cases than anyone can test? | §7.6, a proof |
| Can a system conform "mostly"? | §9, no |
| When do two systems count as equivalent? | §10 |

**Example (informative).** A vendor claims that its applicant system conforms. The claim names the system,
the platform profile, revision `v2` and the vendor itself. The evaluator takes none of it on trust, and
checks three things:

- The evaluator works one recorded refusal out again, from the evidence.
- The evaluator searches the sealed declarations for any path by which a mere question could change a
  record.
- The evaluator runs the same requests on a second runtime and compares.

Each check settles a different kind of rule. A hundred good runs would have settled neither the second nor
the third.

Every document of Parts I to VI states obligations and names the subject they bind. **This document does not
restate them.** The Conformance Test Specification specifies the demonstrations themselves.

```
Parts I–VI                       what must be true of a subject          obligation
Conformance Model                what a claim is, and what discharges it  evaluation
Conformance Test Specification   what demonstrations establish it         method
```

This document introduces the terms **conformance claim**, **claimant**, **evaluator**, **discharge**,
**discharge class**, **proof obligation** and **checked proof**.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. There is no unqualified conformance claim

**An unqualified statement of "PGC conformant" is not a conformance claim.** It names no subject, no
profile and no revision, and an evaluator has nothing to check.

A <a id="term-conformance-claim"></a>**conformance claim** states that one subject meets the obligations that bind it. A conformance
claim MUST name:

| Names | Because without it |
|---|---|
| **a subject** | different subjects are discharged differently (§3) |
| **a profile** | the family leaves decisions open that a profile closes (NP-8) |
| **a revision** | obligations change between revisions of this family |
| **a claimant** | a claim is made by someone, and stands or falls with what they supplied |

A claim that lacks any of these is not a weaker claim. It is not a claim.

**The revision identifies the family obligations against which discharge is evaluated.** It does not
identify an implementation revision, a platform version or a software release. Those are facts about
the subject, not about what the subject was judged against.

**The profile is one that the subject did not author** (NP-7). A domain also writes a profile about itself.
That domain profile adds obligations, so a claim about the domain covers them too. It never takes the place
of the profile that the claim names (DP-15).

## 3. Conformance subjects

**A conformance subject is what a claim is about.** The subjects differ in kind. A claim about an
implementation, discharged by evidence about an execution, establishes nothing about either.

Parts I–VI identify the subjects they evaluate. These subjects fall into seven
**conformance subject classes**. Part VII evaluates the claim and its demonstrations (§14 and
Conformance Test Specification §13).

| Class | Is | Evaluated by |
|---|---|---|
| **family document** | a document of this family | Conceptual Model, PGC Model |
| **artifact** | a declaration and what it declares | Machine Block, Governance Ontology, Kind Vocabulary, Component, Identity & Addressing |
| **governed representation** | something derived and carried: a snapshot with the specification it seals (PGC Model §2.3), a projection or an evidence record | Snapshot, Projection, Evidence |
| **determination** | an act of deciding and its result, or an activity made of such acts | Governance Closure & Authority, Execution Model, Records & Transactions, Interaction, Governed Construction, Governed Transformation |
| **arrangement** | what a system says about itself structurally | Governance Standard, Enforcement & Refusal, Composition & Federation, Supersession |
| **realization** | a built mechanism | Architectural Invariants, Runtime, Interaction Boundary, Governed Inspection |
| **profile** | a selection over the family | Normative Platform Profile, Execution Environment Profiles, Domain Profiles |

### 3.1 The system instance

A **system instance** is a composite subject. It is a governed system composed under a
named profile, and running.

A claim about a system instance is a claim about **all applicable subject classes represented in that
system**. **It is discharged only by discharging each one.** Not every system contains every class.
What a system does contain, it must discharge. **Which classes a system contains is a fact about the
system, established at claim time. Its profile does not settle it in advance.** A profile cannot know
what a system that claims it will be built from. A profile that enumerates subject classes states a
floor. A claimant whose system contains more discharges more.

**The evaluator reads that fact off the system. The claimant does not assert it.** The applicable set
is determined from the two sources together:

- the accepted snapshot's own self-description, whose constituent enumeration must be total, and
  under which an undeclared constituent is refused at acceptance (SN-5, SN-8);
- the claimed profile.

A claimant does not select the classes it will be evaluated on.

The reason is the one behind NP-12: **an applicable set that the constrained party enumerates is a claim
defeatable by omission.** A claimant that leaves a class out has not honestly made a smaller claim. It
has made the largest claim available while excluding the part it would fail, and nothing in the claim
shows that it did. A set derived from the sealed enumeration removes the choice. What the snapshot
declares it contains is what must be discharged. A class present in the system and absent from that
enumeration was already a defect at acceptance. It is not a narrowing of the claim.

So a system instance claim is never a shortcut. It is the largest claim available and the most
expensive to establish. A claimant that asserts one without the constituent discharges has asserted a
summary of work not done.

**An instance is bounded by the snapshot it accepted.** It begins at acceptance (RT-3). It ends when
another snapshot is accepted or the system stops. Two snapshots are two instances, however
continuous the mechanism between them. Idleness does not end an instance. A claim is about the
instance, not about any execution within it. A profile that parameterizes anything over an
instance's lifetime, such as retention, parameterizes over that period and no other.

### 3.2 Subjects are not interchangeable

- **A discharge for one subject does not discharge another.** A conforming runtime says nothing about
  the snapshots it accepts. A conforming snapshot says nothing about any execution against it.
- **An evaluator MUST NOT discharge a claim with evidence about a different subject.** The taxonomy
  exists to prevent this failure, and it is usually accidental. An evaluator holding execution evidence
  concludes something about the implementation that produced it.

## 4. What discharges a claim

An <a id="term-evaluator"></a>**evaluator** is the party that determines whether a claim is discharged. A claim stands between
two roles, claimant and evaluator. The <a id="term-claimant"></a>**claimant** is the party that makes the claim and supplies
what supports it. The evaluator judges what that material supports.

A claim is <a id="term-discharge"></a>**discharged** when an evaluator, using the evidence and representations the claimant
supplied, establishes that the subject satisfies the obligations binding it.

Discharge has three normative properties:

- **The evaluator need not trust the claimant** (EV-16). Discharge rests on what can be established,
  not on what is asserted. Where an evaluator must accept an assertion instead of establishing it,
  that reliance is an attestation and MUST be visible as one (EV-9).
- **The evaluator need not have observed the subject.** Evidence, the representation, or what can be
  re-derived from them carries everything required.
- **Discharge is against a stated revision and profile.** If an obligation changed between revisions,
  it was discharged against the claimed revision, and stays discharged against that one only.

## 5. Conformance is over guarantees, not similarity

**Conformance is established over observable semantic guarantees, never over resemblance to any
implementation.**

- Two conforming realizations may share no code, no language, no architecture, and no vocabulary
  beyond this family's.
- **Resembling a reference realization establishes nothing.** A conformance regime that tests for
  such resemblance tests a choice, not a property (Architectural Invariants §2.2).
- Conversely, **a realization that resembles a conforming one is not thereby conforming.** What was
  established is the property, not what it looks like.

## 6. How obligations become evaluations

Each document states obligations. This document specifies how an evaluation is derived from them.
**The derivation adds nothing and removes nothing.** It restates an obligation as the question an
evaluator asks.

| Document states | Evaluation asks |
|---|---|
| *a runtime consumes only an accepted snapshot, an interaction, and governed state* (RT-2) | what did it consume, and what establishes that nothing else reached it? |
| *a construction produces nothing on refusal* (GC-6) | what did a refused construction leave behind? |
| *evidence distinguishes determinative from observational content* (EV-5) | which content is declared determinative, and is it identical across the same determination? |

**An obligation with no derivable evaluation is a defect in the obligation** (EN-1). Suppose nothing
an evaluator could examine would tell a subject that satisfies the obligation from one that does not.
Then the obligation constrains nothing, and the finding belongs against the document that states it.

## 7. Discharge classes

A <a id="term-discharge-class"></a>**discharge class** is one means of establishing an obligation, such as observing what a subject
did. Different means establish different obligations. **The most consequential thing this document
specifies is which obligations are established how.** An evaluator who applies the wrong class reaches
a confident conclusion that establishes nothing.

### 7.1 Observational

**Established by observing what a subject did.** The evaluator exercises the subject and compares its
behavior against the obligation.

This class suits obligations about what happens: that a refusal occurred and reported its grounds
(EN-8), that an unrouted outcome refused (EX-5), or that acceptance preceded execution (RT-3).

**Limit:** observation establishes what happened, never what could not happen (§8).

### 7.2 Structural

**Established by examining a subject for the absence of a path.** Nothing is run. The evaluator
examines the representation, the declarations or the realization for whether something is reachable
at all.

Every obligation of the form *X cannot occur* requires this class:

| Obligation | What must be shown absent |
|---|---|
| a non-effecting component produces no effect (CP-7) | any path, direct or transitive, from realization to effect |
| inspection introduces no execution (IN-2) | any path from a read operation to an executable target |
| no ungoverned read path exists (IN-13) | any reach into system contents outside a declared read operation |
| a runtime exposes no extension point for domain behavior (RT-11) | any admitted path by which behavior enters |

**Observation cannot substitute.** A non-effecting declaration is satisfied on every run that does not
take the effect path. So no number of successful runs establishes it.

### 7.3 Comparative

**Established by substitution**: varying something that must not matter, and comparing governed
consequences.

| Obligation | Substitute |
|---|---|
| replacing a conforming runtime changes no governed consequence (RT-12) | a second runtime |
| a boundary is protocol-neutral (Governed Interaction Boundary §16) | a second external protocol |
| governed consequences do not vary with environment (EE-6) | a second environment |
| construction is reproducible (GC-9) | a different time, place, and party |
| a caller does not derive (Governed Inspection §16) | a second, independently written client |

**A subject exercised in only one configuration has not been comparatively discharged**, however
thoroughly that configuration was tested. That is why a realization that supports one protocol, one
environment or one runtime has not established the properties those obligations name.

### 7.4 Derivational

**Established by re-deriving from what was supplied**, and comparing with what was recorded.

| Obligation | Re-derive |
|---|---|
| a determination over an established closure was correct (SM-12, PGC Model §14) | the determination, from the closure and rules the evidence carries |
| a refusal for closure failure was correct (SM-12, PGC Model §14) | the failure, from the recorded basis: the prerequisite stays unestablished, no rule ran and nothing changed |
| the path taken was in the sealed representation (EX-15) | the path, against the representation |
| a projection is faithful (PJ-4, PJ-9) | the projection, from its source |
| a snapshot's identity is derived from its content (SN-2) | the identity, from the constituents |

Each re-derivation proceeds **according to the declarations and rules available for that derivation**:
the closure the evidence carries, the recorded basis of a closure failure, the source a projection
names, or the constituents an identity covers. It never proceeds according to anything the evaluator
supplies.

Derivational discharge makes conformance checkable **without access to the producing system**. The
evaluator re-does the derivation instead of trusting its result.

### 7.5 Selecting a class

An evaluation MUST use a class capable of establishing the obligation:

- an obligation about **what happened** → observational;
- an obligation about **what cannot happen** → structural;
- an obligation about **what must not vary** → comparative;
- an obligation about **what must be re-establishable** → derivational.

An obligation over more histories than anyone can run may also need a proof (§7.6).

**The characteristic failure is using observation where structure is required.** It produces evidence
and passes, and it establishes nothing (Enforcement & Refusal §4.2).

### 7.6 When there are more cases than anyone can test

Some rules speak about every possible history. "No two applicants ever hold the same address" must hold
in whatever order the runs commit. No test tries every order. No single run shows what two histories have
in common.

A <a id="term-proof-obligation"></a>**proof obligation** is the need to show a rule by argument, because no number of observed cases
can establish it. A <a id="term-checked-proof"></a>**checked proof** meets it: an argument about a model of the system, in a form
that a machine can check. It states six things.

| Part | What it says |
|---|---|
| **Claim** | what the proof shows |
| **Model** | the description of runs, operations and records that it reasons about, at a fixed version |
| **Premises** | everything it takes as true, each with the rule or the test that establishes it |
| **Argument** | the steps from the premises to the claim |
| **Checker** | the program that checks the steps, at a fixed version |
| **Left open** | what the claim does not cover |

**A proof speaks about the model. The premises connect the model to the system.** Suppose a premise says
that a commit finds the record as the run read it. In a system where that fails, the proof is still valid,
and it says nothing about that system. So each premise needs a discharge of its own. A specification that
relies on a proof declares that it does (SM-17).

**One proof can serve many releases.** Construction checks the premises about declarations in each release.
When the model changes, or something the proof reasons about, someone must check the proof again.

**A checked proof is no fifth class.** The evaluator runs the checker again, which is a derivation (§7.4).
Each premise then takes the class that fits it.

**Two weaker means can stand in while a proof is missing.** A **search** tries every history up to a stated
size. A **review** relies on people (Evidence, Attestation & Provenance §14). Both can find mistakes, and
both leave something open. The claim says which one it used and how far it reached.

A proof here is an argument. In Governed Transformation §14, the word means a run against real state. A
proof also cannot show that a rule says what people meant. People judge that.

The PGC Model §2.10 defines a **correct implementation** through three claims: sound design, faithful
realization and progress. Each one speaks about every possible case, so each one gives rise to proof
obligations.

## 8. Negative properties

An obligation stating that something *cannot* occur is a **negative property**. A run that goes well
never establishes a negative property.

This family states many of them:

- no effect from a non-effecting component (CP-7);
- no execution reachable from inspection (IN-2);
- no undeclared input to construction (GC-10);
- no behavior entering execution from outside a snapshot (SN-10);
- no environmental dependency (EE-4);
- no ungoverned read path (IN-13);
- no override of a refusal (EN-10);
- no path by which a profile weakens governance (NP-1).

Each is discharged structurally (§7.2) or comparatively (§7.3). A checked proof can support either one
(§7.6). **A system that worked discharges none of them.**

## 9. Levels

**This family admits no partial conformance to an obligation.** An invariant is satisfied or it is not
(Architectural Invariants §10). There is no degree, no percentage, and no level at which an obligation
is partly met.

Where "level" has meaning, it names **scope of claim**, never depth of satisfaction:

- **which subjects** a claim covers. A runtime claim is narrower than a system instance claim, and
  both are complete claims about what they name;
- **which profile** the claim is against. A claim under a demanding profile establishes more than one
  under a permissive profile, because the profile required more.

**A document or profile MUST NOT define a conformance level that means "most obligations were
met".** It would turn invariants into targets. A breach is not
a degree of non-conformance. It is the system ceasing to be governed with respect to everything
downstream of the breach.

## 10. Equivalence

**Equivalence is always relative to a stated profile and revision.** This relation cannot compare two
systems under different profiles. A finding that they differ establishes nothing.

Two independently produced systems that conform to the same profile and revision are **equivalent in
governed consequence**. Given the same snapshot, inputs and initial state, they produce the same
governed consequences (SN-11, RT-12).

- They are equivalent in **what they determine**, not in how they are built, how fast they are, or
  what they cost.
- **Equivalence is the interoperability claim** this family exists to support. A snapshot means the
  same thing to any conforming system that accepts it.
- Suppose two conforming systems produce different governed consequences from the same inputs. Then
  **at least one does not conform**. Three things together make that decidable, not a matter of
  interpretation: derived identity, execution closure, and declared determinative evidence.

## 11. What conformance is not

- **Not enforcement.** Enforcement is what a governed system does when a requirement applies.
  Conformance is a judgment about the system, made from outside. A system may enforce perfectly and
  fail to conform. It may also conform while enforcing badly chosen obligations (Enforcement &
  Refusal §1).
- **Not correctness.** Conformance says nothing about whether a system's declarations express what
  anyone wanted. Correctness in that sense is judged against declared intent, elsewhere (Component §7). A
  *correct implementation* is a narrower thing: it is judged against the specification (PGC Model §2.10).
- **Not certification.** This family defines no certifying authority, issues no marks and confers no
  status. **A conformance claim is a claim. Its weight is the weight of the evidence supplied.**
- **Not quality.** A conforming system may be badly designed, and a well-designed one may not
  conform. The two are unrelated judgments.

## 12. What this document does not specify

- **The demonstrations themselves**: what tests exist, how they are constructed, and what fixtures
  they require. That is the Conformance Test Specification's subject.
- **Who evaluates**, or by what process a claim is reviewed, accepted or disputed.
- **How claims are published**, registered or discovered.
- **Any obligation.** The document that owns each obligation states it. This document neither adds
  nor relaxes one.

## 13. Normative invariants

- **CF-1.** A conformance claim MUST name its subject, its profile, its revision, and its claimant
  (§2).
- **CF-2.** An evaluator MUST NOT discharge a claim with evidence about a different subject (§3.2).
- **CF-3.** An evaluator MUST discharge a system instance claim by discharging every constituent
  class (§3.1).
- **CF-4.** Discharge MUST NOT require the evaluator to trust the claimant. Reliance on an assertion
  MUST be visible as an attestation (§4).
- **CF-5.** An evaluator MUST establish conformance over semantic guarantees, and MUST NOT establish
  it by resemblance to any realization (§5).
- **CF-6.** An evaluation MUST derive from a stated obligation, and MUST NOT add to or relax one
  (§6).
- **CF-7.** An obligation with no derivable evaluation MUST be a finding against the document stating
  it (§6).
- **CF-8.** An evaluation MUST use a discharge class capable of establishing the obligation (§7.5).
- **CF-9.** An evaluator MUST NOT discharge a negative property observationally (§7.2, §8).
- **CF-10.** An evaluator MUST discharge an obligation about what must not vary by substitution. It
  MUST NOT treat a subject exercised in one configuration as having discharged it (§7.3).
- **CF-11.** A document or profile MUST define no conformance level that denotes partial
  satisfaction of an obligation (§9).
- **CF-12.** Two conforming systems under one profile and revision producing different governed
  consequences from the same inputs MUST be a finding against at least one (§10).
- **CF-13.** A conformance claim MUST identify, for each discharge, whether it is observational,
  structural, comparative, or derivational (§7).
- **CF-14.** An evaluator MUST determine the subject classes applicable to a system-instance claim
  from the accepted snapshot's self-description and its claimed profile. The claimant MUST NOT
  enumerate them (§3.1).
- **CF-15.** A claim that rests on a checked proof MUST state what the proof shows, its model, its premises,
  its checker and what it leaves open (§7.6).
- **CF-16.** An evaluator MUST discharge each premise of a checked proof for the subject of the claim. Where
  one premise fails or stays unestablished, the evaluator MUST NOT accept the proof as support. Construction
  MUST check each premise about declarations in every release that relies on the proof (§7.6).
- **CF-17.** Where a bounded search or a review stands in for a proof, a claim MUST say so. It MUST
  state how far the search reached or what the review left open (§7.6).

## 14. Conformance of this document

The conformance subject of this document is a **conformance claim**: what was claimed, about what,
against what, by whom, and what was supplied to discharge it.

A claim conforms when all of the following hold:

- it names its four elements;
- its discharges use classes capable of establishing what they address;
- its negative properties are established structurally or comparatively;
- nothing in it rests on the evaluator's trust in the claimant;
- each proof it uses states its premises, and each premise holds for the subject.

**Look for a discharge that establishes something adjacent.** Picture a claim supported by extensive
evidence, all of it observational, about a set of obligations half of which are negative. That claim
has been thoroughly and expensively not established. It will still look more rigorous than one that
ran a single structural check.
