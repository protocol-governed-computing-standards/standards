# Evidence, Attestation & Provenance

## 1. Scope

After the fact, someone asks: what did the system do, and was it right to do it? This document specifies
the records that answer. It keeps three of them apart:

| Record | Answers |
|---|---|
| **Evidence** | What did the system determine, and what occurred? |
| **Attestation** | Who vouches for this? |
| **Provenance** | Where did this come from? |

| Question | Where to look |
|---|---|
| What must evidence show? | §§3–4 |
| What must match when a run is repeated? | §5 |
| What are attestation and provenance worth? | §§6–8 |
| Can a stranger check the records? | §§9–11 |
| Can a given claim be settled at all? | §12, claims |
| Who may see what? | §13, protected values |
| What do we take on trust? | §14 |

**Example (informative).** A rejected applicant complains that no reviewer ever looked at the case. An
auditor opens the evidence. It names the reviewer, the rule that gave the reviewer standing, the rules
that applied, what each one found and the outcome. The auditor works the decision out again and gets the
same result. The evidence shows no address and no phone number, because the auditor has no need of them.

This document introduces the terms **determinative content**, **observational content**, **attesting
party**, **trust root**, **claim**, **verifier**, **protected value**, **disclosure** and **review**.
The Conceptual Model, the PGC Model or Parts II–III defines every other term it uses.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. Three records, never merged

| | Answers | About |
|---|---|---|
| **Evidence** | what was determined, and what occurred | an event or a determination |
| **Attestation** | who vouches for this, and for what property | a record or an artifact |
| **Provenance** | where did this come from, and by what derivation | a governed thing |

People often lump the three together as "the audit trail". Each merger loses something specific:

- **Evidence merged into attestation** loses the difference between something happening and someone
  saying it happened. The system can then no longer tell a determination it made from a claim it
  received.
- **Attestation merged into provenance** loses the difference between origin and endorsement. A thing
  that came from a trusted source then looks the same as a thing that source vouched for. These are
  different assurances, with different failure modes.
- **Provenance merged into evidence** loses the difference between derivation and occurrence. The
  system then treats "this was produced from that" as if it meant "this was determined correctly".

**None of the three establishes correctness**, and none is a source of authority (§8).

## 3. Evidence

**Evidence is the semantic record that lets a party who did not observe a governed determination,
construction or execution establish it afterwards.**

Evidence is not an audit log, not a diagnostic byproduct, and not a trace kept in case something goes
wrong. A system produces it as a governed obligation, because a determination that cannot be
established did not govern anything (PGC Model §8, AI-14).

### 3.1 What evidence must establish

PGC Model §13 names two cases. In both, evidence MUST be sufficient to answer every question for its case.

**When the system established the closure,** evidence MUST be sufficient to establish:

1. **which closure applied**, and by what authority each governing element in it applied;
2. **which rules that closure supplied**;
3. **what each predicate yielded**;
4. **what the dominant consequence was**;
5. **that the resulting state is what that consequence permitted**;
6. **which principal presented the proposal**, by name or by class, and which governing element gave
   it standing (SM-13).

**When the system could not establish the closure,** evidence MUST be sufficient to establish what
someone proposed and on whose behalf, the state and the pinned sources the system used, the missing
prerequisite, the basis for finding it missing, and that no rule ran and nothing changed (PGC Model
§13.2).

For an execution, the evidence MUST also be sufficient to establish **the path taken**, so a party
can check the path against the sealed representation (EX-15).

Evidence that records outcomes without the closure and rules that produced them establishes that
something happened, not that it was governed. The family exists to separate those two things.

**Evidence MUST identify the sealed representation it was produced under** (SN-2), and the subject the
determination was about. Re-evaluating a record establishes that the record is internally
consistent. It establishes that the record is *about* a particular system only if the record says
which one. A record that does not name its snapshot can be checked against itself and against
nothing else. A producer could supply a permissive closure and a matching determination, and the
record would re-evaluate clean. §10 says a checking party must never have to extend exactly that
confidence.

Whether anyone can forge that identification is a question of integrity mechanism and trust root.
This document does not settle it (§15). It belongs to a profile (Normative Platform Profile §7).
**That the record states what it is about is not a mechanism question. This document settles it.**

### 3.2 Evidence is output only

**Evidence is never an input to a determination** (AI-15, RT-10).

- No determination consults the record of earlier determinations to reach a present one.
- No system replays evidence into itself as governed state.
- A system whose behavior changes when prior evidence is withheld has made its history its
  governance.

People, checkers and analyses may of course read evidence. What evidence may not do is take part in
determining what the system does next.

### 3.3 Refusals are evidenced as fully as admissions

A system that records what it permitted and not what it refused has no record of its governance at work.
It has a record only of its work proceeding (EN-12). A refusal's evidence MUST establish what was
proposed, what refused it, under what closure and authority, and that nothing proceeded. For a closure
failure, it MUST establish the missing prerequisite and the basis for finding it missing instead (EN-8).

## 4. Completeness

- **Every determination produces evidence.** No determination is too small, too routine or too
  internal to evidence. The exceptions are exactly where an ungoverned determination would sit
  unobserved.
- **A system produces evidence as it makes the determination.** It does not reconstruct evidence
  afterwards from what it can still recall. A reconstruction is an account of what probably
  happened. Its accuracy depends on exactly the mechanism under examination.
- **Every level of composition is evidenced.** A composed step's outcome is a determination, and so
  is the continuation it selects. Evidence records both, including where the composition proceeds
  (EV-19). A record of the enclosing contract's outcome alone cannot show what each composed step
  decided.
- **Absence proves something only in a complete record.** Once a party establishes that evidence is
  complete for its scope, an absent occurrence did not happen within that scope. Evidence that lacks a
  required entry is inadequate, and it proves nothing by its silence (Conceptual Model, *trace*).

## 5. Determinative and observational content

This section settles what earlier documents left open.

Evidence carries two kinds of content, and **a conforming system distinguishes them**:

<a id="term-determinative-content"></a>**Determinative content** establishes a determination: its basis, its path and its result.
<a id="term-observational-content"></a>**Observational content** describes the circumstances in which something ran or was recorded, and no
determination depends on it.

| | Content | Across two executions of the same transition |
|---|---|---|
| **Determinative** | the facts §3.1 requires for the applicable case, including the basis for closure failure where applicable | MUST be identical |
| **Observational** | when it occurred, how long it took, where it ran, what the environment measured, what was recorded about the recording | MAY differ |

### 5.1 The rule

- **Determinative content MUST be identical** for the same `(S, π, C)`. If it differs, the
  determination differed, and the system violated SM-10. The variance is the finding, not noise to
  tolerate.
- **Observational content MUST NOT be determinative.** No determination may depend on it. Suppose a
  timestamp, a duration, a node identifier or an environmental reading can change a consequence. At
  that moment it stops being observational, and the system is no longer deterministic. A value that
  must be able to affect a consequence is captured as an input instead (§5.3).
- **A system MUST declare the distinction, not infer it.** Evidence must state which of its content is
  determinative, so a checker can compare that content and ignore the rest.

### 5.2 Why the distinction must be declared

Without a declared distinction, replay comparison fails in every direction:

- A checker that compares everything fails on every timestamp and learns nothing.
- A checker that compares nothing establishes nothing.
- A checker that guesses, comparing whatever looks stable, decides for itself what governance meant.
  The whole family is arranged against that failure.

**Observational content is still evidence.** It is not discardable metadata. It supports
attestation, forensics and operational understanding. It never takes part in establishing that a
determination was correct.

### 5.3 Captured inputs

A captured input is a governed input, not evidence (Conceptual Model, *captured input*). Evidence
must still account for it:

- **Evidence MUST identify every captured input the determination consumed.** A party re-deriving
  the determination needs the same captured inputs, or the re-derivation proves nothing.
- **A system holds a captured input in its own record, separate from evidence.** Evidence refers to that
  record. Replay reads the record, never the evidence, so evidence stays output only (§3.2).
- **Captured inputs are determinative.** They belong to the content that must be identical across
  two executions of the same transition. Two executions that captured different values are two
  different transitions.

## 6. Attestation

An **attestation** is a statement by an identified party that a named artifact or record has a stated
property.

An attestation MUST identify:

- <a id="term-attesting-party"></a>**the attesting party**: the identified party that makes the statement and answers for it;
- **the subject**: what the assertion is about, by identity;
- **the property asserted**: integrity, origin, or another stated property;
- **the basis**, where the assertion rests on something other than the party's own observation.

### 6.1 An attestation is a claim, not a proof

**An attestation does not establish that what it asserts is true.** It moves the question from *is
this so?* to *do I accept this party's assertion that it is so?* That move is real and useful. It is
how anything is established across a boundary where the checker cannot observe directly. But it moves
the question. It does not remove it.

A system that treats an attestation as proof has silently adopted the attesting party's judgment. It
has no way to state what it relies on.

### 6.2 Chains and the trust root

An attestation may be about another attestation. Such a chain ends in a trust root. A <a id="term-trust-root"></a>**trust root**
is something the checking party accepts without further attestation.

- **A chain MUST terminate.** An attestation chain with no root establishes nothing, however long it
  is.
- **This family does not supply a trust root.** What a checking party accepts as an axiom is a
  property of that party and of the profile it operates under. It is not a property of governed
  computation.
- A system MUST be able to state what its chains terminate in. A system that relies on a trust root
  it cannot name relies on it without acknowledging it.

### 6.3 Attestation is not governance

An attestation asserts something about a thing. **It does not govern the thing, and it confers no
authority on what it attests** (GO-6, GO-9). An attestation of an artifact does not make it
admissible. An attestation of a realization does not make it satisfy its contract.

A profile or an obligation may *require* an attestation. Then the requirement governs, and the
attestation satisfies it.

## 7. Provenance

**Provenance is the derivation relation** between a governed thing and what it came from.

- Provenance MUST identify **the source** and **the derivation** that produced the thing.
- Provenance is a property of the **semantic element**. It is established when the element comes into
  existence, and later representations do not change it (GO-2).
- Everything derived or produced MUST carry provenance sufficient to identify its source or producing
  operation (GO-9).

### 7.1 Provenance is neither authority nor correctness

Two inferences are forbidden, and both are tempting:

- **Derivation from an authoritative source does not confer authority.** A thing computed from a
  governing element does not thereby govern. A derived thing is not thereby authorized (GO-9).
- **Known provenance does not establish correctness.** A thing may come from a stated source by a
  stated derivation. That says nothing about whether the derivation was right, or whether the result
  is what was wanted. Provenance answers *where from*, and only that.

A system that reads provenance as either one is treating lineage as a substitute for determination.

## 8. None of the three is a source of authority

This section states the point once, because each record is separately tempting:

| Record | Tempting inference | Why it fails |
|---|---|---|
| Evidence | it happened, so it is permitted | occurrence is not authorization; an ungoverned transition also occurs |
| Attestation | it is vouched for, so it is admissible | admission is a determination under a closure, not an endorsement |
| Provenance | it came from something authoritative, so it inherits authority | authority is declared, never inherited by derivation |

**Evidence records the past. It does not govern the future.** Evidence may *inform* a normative
element: someone may read a record and decide to change a rule. That change is a governed
transformation. The evidence was an input to a person's judgment, not to a determination (GO-6,
§3.2).

## 9. Four identities, kept apart

Four distinct identities appear in these records, and a system MUST NOT conflate them:

| Identity | Identifies |
|---|---|
| **snapshot identity** | the sealed representation executed against (SN-2) |
| **evidence identity** | the record of a particular determination or execution |
| **attestation identity** | the assertion, distinct from what it asserts about |
| **principal identity** | the principal: the party on whose behalf something occurred |

Each may reference the others, and none substitutes for another. Evidence always refers to the
snapshot it was produced under. That reference is required, not optional (§3.1, EV-17). In
particular, **a principal identity is not an authority** (GO-7). A record that names who acted says
nothing about what they were entitled to do. The closure applicable to that determination establishes that.

## 10. Independent checkability

Every requirement above serves one property: **a party with no access to the system that produced
these records, and no reason to trust it, can establish what was determined** (AI-16).

- When the system established closure, the checker re-evaluates the recorded closure and rules.
  When closure failed, the checker re-examines the recorded basis for failure. It verifies that
  the prerequisite remained unestablished, no rule ran and the proposal had no effect.
  In both cases the checker uses the recorded authority and profile information for that case.
  It never reconstructs closure from the current environment (SM-12).
- Where a checker must rely on an assertion instead of re-deriving, that reliance is an attestation
  and MUST be visible as one (§6.1).
- A record does not satisfy this document if verifying it requires querying the live system,
  reconstructing its environment, or accepting an unsupported claim.

## 11. Retention

This document requires that evidence be **produced** and **sufficient**. It does not specify how long
evidence is kept, where, or in what form.

Retention does have a governed consequence, and one rule follows: **a party can establish a
determination for exactly as long as the system retains its evidence.** A system that discards evidence
has not made past determinations ungoverned. They were governed when they were made. But it has made
them unestablishable, and nobody can check a claim about them any more. Whether that is acceptable is a
profile's question. The profile should answer it, not reach an answer by default.

## 12. Claims

A <a id="term-claim"></a>**claim** is a statement about what happened that some party relies on. A <a id="term-verifier"></a>**verifier** is a party that
may read some of the records and wants to settle a claim. A caller, another member, the person
concerned, an auditor and a stranger may each be one.

### 12.1 An obligation to prove

An evidence obligation is a binding (PGC Model §2.5). It exists before the run, and it states:

- the claim;
- the verifier;
- the observations that settle the claim, and how long they stay available;
- what follows when proof is missing;
- the basis: why those observations settle it.

The basis is a list of every path a run can take, a proof, or a review (§14).

**A claim says only what its records can settle.** A receipt from a mail server settles "the server
accepted the letter". It leaves open "the person read it". So the system claims only the first.

### 12.2 Can this verifier settle it?

**A verifier can settle a claim when everything that looks the same to them has the same answer.**
Suppose two runs look alike to a caller. In one the address was missing. In the other the lookup got no
answer. The caller cannot settle the claim "the lookup got no answer". An operator who sees the lookup's
own outcome can.

Write `O_v(h)` for what verifier `v` sees of history `h`, and `c(h)` for the answer to claim `c`:

```text
O_v(h) = O_v(h′)  ⇒  c(h) = c(h′)
```

When the test fails, the author can narrow the claim, name another verifier or let this one see more.

### 12.3 How strong is the support?

| Support | What the verifier does | It rests on |
|---|---|---|
| **Worked out again** | repeats the decision from the snapshot and the recorded inputs | the verifier's own work |
| **Observed** | reads what the system recorded at the time | the system's records and their protection |
| **Vouched for** | accepts another party's word (§6) | that party |

A claim is as strong as its weakest necessary support.

## 13. Protected values

A <a id="term-protected-value"></a>**protected value** is one that a party may learn only by permission, such as a person's address. The
record type says which of its fields are protected.

- **Protection follows the value.** Whatever a run works out from a protected value is protected too: a
  total, a yes or no, or the outcome that the value picked.
- **The existence of a record can be protected.** "This address is already registered" may tell a
  stranger too much.
- **Only a disclosure ends protection.** A <a id="term-disclosure"></a>**disclosure** is a policy that says which value or result,
  who may learn it and why. It may release less than the value, such as "over 18" in place of a birth
  date.
- **Protection holds everywhere.** Events, evidence, local copies, logs, backups and outside systems are
  all places where a value could escape. Evidence holds references and digests in place of protected
  values.
- **A digest hides only what nobody can guess.** Anyone can hash every phone number and compare.

**A protected input stays hidden when changing it changes nothing the verifier sees.** Permitted
disclosures are the only exception. Write `h ~ h′` when two histories differ only in the protected input
and what follows from it, and share the same permitted disclosures:

```text
h ~ h′  ⇒  O_v(h) = O_v(h′)
```

A verifier can also learn from the side: from how many records exist, how fast an answer comes, how long
it is, or what is missing. Policy decides each of these for each class of protected value. It closes the
channel, blurs it or accepts it with a reason.

**Claims and protection pull against each other.** More evidence settles more claims and shows more. The
author settles each conflict in the declarations: a narrower claim, another verifier or a permitted
disclosure.

## 14. What people judge, and what they take on trust

A <a id="term-review"></a>**review** is a trust decision about a claim: people judge it where neither a list of the possible
paths nor a proof can settle it.

- A role that policy names performs it. The reviewer did not write what they review.
- It states what holds, what stays open and why that is acceptable.
- It names the declarations it covers. A change to one of them ends the review.

Every chain of reasons ends in something nobody proves. The system names each such point where it relies
on it.

| Taken on trust | Named in |
|---|---|
| only the right person can use a key or an address | the identification |
| an outside system's answer is true | the declaration of that outside system |
| a component is fit where no check shows it | the realization binding |
| the clock is close enough, and the machines stay private | the environment profile |
| the platform behaves as the model says | the platform's own bindings and tests |

## 15. What this document does not specify

- **Formats, encodings or storage.** Any one serves that carries what is required.
- **Integrity or signature mechanisms.** Any one serves that lets a party who did not produce a
  record detect a difference.
- **The trust root.** A profile and the checking party supply it, never this family (§6.2).
- **Retention periods.** A profile's question (§11).
- **How conformance is demonstrated.** The Conformance Test Specification owns that.

## 16. Normative invariants

- **EV-1.** Every determination MUST produce evidence sufficient to establish every point that §3.1
  requires for its case. Every execution MUST also establish its path (§3.1).
- **EV-2.** A system MUST produce evidence as it makes the determination, and MUST NOT reconstruct it
  afterwards (§4).
- **EV-3.** A system MUST evidence refusals as fully as admissions (§3.3).
- **EV-4.** Evidence MUST NOT be an input to any determination (§3.2).
- **EV-5.** Evidence MUST distinguish its determinative content from its observational content. The
  system MUST declare the distinction rather than infer it (§5.1).
- **EV-6.** Determinative content MUST be identical across determinations over the same state,
  proposal, and closure (§5.1).
- **EV-7.** Observational content MUST NOT participate in any determination (§5.1).
- **EV-8.** An attestation MUST identify its attesting party, its subject, and the property asserted
  (§6).
- **EV-9.** An attestation MUST NOT be treated as establishing the truth of what it asserts (§6.1).
- **EV-10.** An attestation chain MUST terminate in a nameable trust root (§6.2).
- **EV-11.** An attestation MUST NOT confer authority or admissibility on what it attests (§6.3).
- **EV-12.** Every derived or produced element MUST carry provenance identifying its source and
  derivation (§7).
- **EV-13.** Provenance MUST NOT confer authority, and MUST NOT be read as establishing correctness
  (§7.1).
- **EV-14.** Evidence, attestation, and provenance MUST NOT be sources of governance authority (§8).
- **EV-15.** Snapshot, evidence, attestation, and principal identities MUST be separately determinable
  (§9).
- **EV-16.** Records MUST be checkable without access to, or trust in, the system that produced them
  (§10).
- **EV-17.** Evidence MUST identify the sealed representation it was produced under and the subject
  of the determination it records (§3.1).
- **EV-18.** Evidence MUST identify every captured input a determination consumed. A system MUST hold
  each captured input in a record separate from evidence, and replay MUST read that record, not the
  evidence (§5.3).
- **EV-19.** Evidence MUST record the outcome of every step at every level of a declared
  composition, and the continuation that outcome selected (§4).
- **EV-20.** An evidence obligation MUST state its claim, its verifier, the observations that settle the
  claim and how long they stay available, what follows when proof is missing, and its basis (§12.1).
- **EV-21.** What a verifier may see MUST tell apart the cases of each claim that names that verifier
  (§12.2).
- **EV-22.** A protected value, and anything worked out from it, MUST reach a party only through a
  disclosure that policy permits (§13).
- **EV-23.** A change to a protected input alone MUST change nothing that a verifier sees, apart from
  permitted disclosures (§13).
- **EV-24.** A review that serves as a basis MUST come from a role that policy names, and from someone
  other than the author. It MUST end when a declaration it covers changes (§14).

## 17. Conformance

The conformance subject of this document is an **evidence record**: what a governed system produced
about a determination, together with any attestations and provenance attached to it.

An evidence record conforms when all of the following hold:

- it establishes every point that §3.1 requires for its case, to a party that did not observe the
  determination;
- it declares which of its content is determinative;
- it carries provenance for what was derived;
- it identifies the party behind any assertion it relies on;
- it settles the claims it exists for, and discloses only what policy permits;
- a party can check it without recourse to the system that produced it.

**The properties most easily claimed falsely are the negative ones.** Evidence that was produced
shows nothing about whether anything was omitted. Records that are internally consistent show nothing
about whether they describe what occurred. Two things establish the record. Someone who was
not there can re-derive from it a determination the system made. And nobody can re-derive from it a
determination the system did *not* make.

The Conformance Test Specification sets out how to test that.
