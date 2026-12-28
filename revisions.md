# Revision Record

The declared supersession relations between revisions of this family.

`4e` §9 governs: a revision of a document supersedes the revision it replaces, and **the relation is
declared rather than inferred from a number or a date.** `VERSION` carries the current revision's
identity; this document carries the relation, what it changes, and what it invalidates. A revision
that appears in `VERSION` and not here has not been declared.

**This record is not a document of the family.** It declares no part and states no requirement — it
is where the family's own supersession declarations live, in the same sense that a successor artifact
carries its `supersedes`.

---

## `v2` supersedes `v1`

**Predecessor:** `v1`.

**`v2` is declared, and `VERSION` reads `v2`.** A claim may now name `v2`.

**In sum.** One hundred and eight obligations are added: CF-15 to CF-17, CD-19, DP-12 to DP-15, IB-17, IB-18, IN-17, TR-26, SU-14, RC-1 to RC-12, IA-1 to IA-13, CO-1 to CO-15, GO-13, GO-14, MB-16 to MB-19, KV-11, CA-14 to
CA-18, EN-15 to EN-17, SN-15, SN-16, RT-14 to RT-16, CP-14, CP-15,
EV-20 to EV-24, ID-16, SU-13, EX-19 to EX-24, IB-16, SM-13 to
SM-21, AI-18 to AI-25, CA-13 and CD-18. Twenty obligations change: ID-15, SN-4, GC-2, EN-8, EX-11, RT-1, CP-10, ID-5, KV-8, SU-11, NP-9, CA-1, EV-1,
SM-3, SM-12, AI-7, AI-14, AI-16, AI-21 and AI-22. SM-8 widens through `1b` §13, and its text is unchanged. The envelope loses one element, `version`. Two
definitions in `1a` are corrected, and two terms are added: *principal* and *standing*. Change 33 restates the definitions of the reserved words. Change 34 says when two parts provide the same capability. Change 35 defines *correct implementation*. Change 36 reconciles the
chapters for the release. A claim
discharged against `v1` keeps standing against `v1` (SU-10, `0z` §5.1).

**Occasioned by** the reference realization RI-2. Its evidence is in
`doc/PROPOSED_STANDARD_REVISION.md` of RI-2's repository `pgc-ri2-transformation`, at the tag `instance-9`.
Under `v1` every artifact carries a version. A change of meaning must
then be a new identity, and every artifact that names it must change too, though its own meaning
stays the same. The snapshot already fixes each artifact's meaning: it is immutable, and its identity
covers every constituent (SN-1, SN-2). So `v2` versions snapshots, not artifacts.

### Change 1 — an artifact keeps its identity when its meaning changes

**Documents:** `1a` (*artifact*, *version*); `3b` §3; `4c` §2.4 and §9 (ID-5 revised); `4e` §7 and
§11 (SU-11 revised).

**What changes.**

- **`1a` redefines *version*** as a declared identifier of a snapshot's content. An artifact keeps
  its identity, and the snapshot that holds it fixes its meaning.
- **`1a` *artifact*** reads: governed, superseded and referenced one artifact at a time, and versioned
  one snapshot at a time.
- **`4c` §2.4 becomes "Identity and snapshot".** Within one snapshot an identity names one semantic
  object. Two snapshots may hold different semantic objects under one identity, and their canonical
  forms tell them apart.
- **ID-5** now requires a change of declared semantics to arrive in a new snapshot that names the
  snapshot it replaces.
- **SU-11** now forbids an amendment to change declared semantics within one snapshot.
- **`4e` §7 keeps both acts.** A designer still supersedes one identity with another when the old
  name must go. SU-1 to SU-10 still govern that.
- **`3b` §3** no longer calls two snapshots "two versions of one artifact".

**What it invalidates.** Nothing a `v1` realization did becomes wrong in itself. A realization may
still give a changed artifact a new identity. `v2` stops requiring it.

### Change 2 — the envelope carries no version

**Documents:** `2c` §6 (the envelope table) and §9 (the kind contract outline).

**What changes.** The envelope carries identity, classification and the governance assertion. The
`version` row leaves the table. The envelope stays closed (MB-5), so a realization refuses an
envelope that still carries `version`.

**What it invalidates.** Every artifact that declares `version` must drop it before a `v2` claim.

### Change 3 — a change of meaning is read from canonical forms

**Documents:** `2d` §8 and §10 (KV-8 revised).

**What changes.** KV-8 now requires a realization to determine whether an artifact's semantics
changed by comparing its canonical forms in the two snapshots. A representation change leaves the
canonical form, and so the semantics, unchanged.

**What it invalidates.** Nothing. A realization that never raised a version without a change of
meaning already meets the new KV-8.

### Change 4 — a reference from outside a snapshot names the snapshot

**Documents:** `4c` §6 and §9 (**ID-16** added); `6a` §9 and §12 (NP-9 revised); `0z` §2 (the Identity
range becomes ID-1 … ID-16).

**What changes.** ID-16 requires a reference from outside a snapshot to name the snapshot that holds
the artifact, together with its identity. NP-9 requires a claim to name the profile together with
the snapshot that holds it.

**What it invalidates.** A record or claim that names an artifact or profile without its snapshot
does not conform to `v2`.

### Change 5 — each snapshot names the snapshot it replaces

**Documents:** `4e` §3, §9 and §11 (**SU-13** added); `0z` §2 (the Supersession range becomes SU-1 …
SU-13).

**What changes.** SU-13 requires a snapshot that replaces another to name it, on the successor. The
artifacts whose canonical forms differ between the two follow from the two snapshots, never from a
hand-written list.

**What it invalidates.** A realization that seals a later snapshot with no named predecessor does not
conform to `v2`.

### Change 6 — two definitions in `1a` agree with the rules

**Documents:** `1a` §4 (*Protocol-Governed Computing*) and §7 (*construction*).

**Occasioned by** Change 1 and by `4a` §5.1. The definition of PGC called declarations
"versioned", though only snapshots carry versions now. The definition of construction said it
"discovers", though GC-4 forbids anything to enter construction by discovery.

**What changes.**

- ***PGC*** reads: "explicit, machine-consumable declarations, sealed into versioned snapshots".
- ***Construction*** "admits, resolves, validates, constructs, projects, verifies and attests".

**What it invalidates.** Nothing. Both definitions now say what the rules already required.

### Change 7 — a store declares its entities and their relations

**Documents:** `3a` §6.3 (new) and §16 (**EX-19** and **EX-20** added); `6c` §5 (the *its stores*
row); `0z` §2 (the Execution Model range becomes EX-1 … EX-21).

**Occasioned by** RI-2's laws S1 and S3. RI-2 refuses an object type that declares no identity, or
whose identity a mutable field could alter, and a link that does not join two declared object types
or state its cardinality. No requirement of `v1` backed either refusal. `3a` §6 said declarations
settle which entities are stored, and said nothing of what that declaration holds.

**What changes.**

- **EX-19** requires a governed store to declare each kind of entity it holds, with a closed set of
  typed fields and the fields that identify an entity. Every transition leaves those fields
  unchanged.
- **EX-20** requires each relation between stored entities to name the two kinds it joins and its
  cardinality.

**What it invalidates.** A store whose contents are settled only by the code that writes it does
not conform to `v2`.

### Change 8 — a declared lifecycle is coherent

**Documents:** `3a` §6.3 and §16 (**EX-21** added).

**Occasioned by** RI-2's law S4. RI-2 refuses a lifecycle with a state no transition reaches, or a
non-final state no transition leaves. Either one is a defect that only a run would otherwise find.

**What changes.** **EX-21** requires every declared state to be reachable from an initial state,
and every non-final state to have a declared transition out of it.

**What it invalidates.** A lifecycle with a dead or trapping state does not conform to `v2`.

### Change 9 — authority reaches the record

**Documents:** `5a` §6 and §15 (**IB-16** added); `0z` §2 (the Interaction Boundary range becomes
IB-1 … IB-16).

**Occasioned by** RI-2's law G3. RI-2's runtime refuses an operation on a record the caller does
not own. `v1` governs authority over an operation, and over a store (EX-9), but never over the one
record an interaction names.

**What changes.** **IB-16** requires an interaction that names a record of governed state to carry
context requirements that cover authority over that record. Execution refuses a caller who lacks
it, even when the caller may invoke the operation.

**What it invalidates.** A boundary that authorizes the operation alone, and lets any permitted
caller act on any record, does not conform to `v2`.

### Change 10 — a proposal names its principal, and admission rests on standing

**Documents:**

- `1a`: §3.2 gains the relation *entitles*, and §5 defines **principal** and **standing**.
- `1b`: §4, §6, §7.1, §11, §13 and §17 change, and §16 adds **SM-13**.
- `1c`: §4 adds **AI-18**.
- `3e`: §3.1 adds a sixth point, so **EV-1** is revised.
- `0z` §2: the ranges become SM-1 … SM-13 and AI-1 … AI-18.

**Occasioned by** RI-2's Genesis snapshot. Its platform declares a read operation and has no domain,
so it has no actors. Its profile sets the read surface to `operator_only`. The inspector enforced
that by listening on the local host, so any local process could read. RI-1 showed the same defect
in the realization map (finding 9, IN-16).

`v1` already held that reachability is not permission (CP-11, `5b` §11). It left two gaps:

- **It never named who presents a proposal.** "Caller" and "actor" appear in normative text, and
  `1a` defined neither. So no rule could require a requester to be entitled.
- **It never said what an established closure with no rule decides.** SM-4 covers a closure that
  cannot be established. A realization read the empty case as "admit".

**What changes.**

- `1a` defines a **principal** as the party on whose behalf someone presents a proposal. It defines
  **standing** as a principal's entitlement to present a class of proposal, which only a governing
  element declares.
- **SM-13** requires every proposal to name its principal. A realization admits a proposal only
  where its closure gives that principal standing. A closure without standing is a closure failure,
  so SM-4's path refuses it.
- At genesis, the claimed profile states which principals may hold standing in the first baseline
  (`1b` §11).
- **AI-18** states the same rule as a property of a realization. Reach, host, network position and a
  principal's own claim give no standing.
- Evidence also records the principal, by name or by class, and the element that gave it standing
  (`1b` §13, `3e` §3.1, EV-1).

**What it invalidates.**

- A realization that admits a proposal whose principal no governing element entitles does not
  conform to `v2`.
- Evidence that omits the principal and the source of its standing no longer satisfies SM-8 or EV-1.
- A genesis profile that leaves standing undecided gives the first baseline no way to admit anything.

### Change 11 — standing comes from jurisdiction

**Documents:**

- `2e`: §2 becomes "Eight concepts", and §3.6 "Standing" is added.
- `2e`: §10.1 gains step 5, and §10.4 gains "the principal without standing".
- `2e`: §11 revises **CA-1** and adds **CA-13**, and §12 gains a matching condition.
- `0z` §2: the range becomes CA-1 … CA-13.

**What changes.** **CA-13** lets a governing element give standing only within its authority's
jurisdiction, and only to a stated set of principals. Composition never widens standing. A domain
gives standing on its own surfaces, never on the platform's. **CA-1** adds standing to the concepts
a system must keep separately determinable.

**What it invalidates.**

- A domain that gives standing on a platform surface does not conform to `v2`.
- So does an element that entitles "whoever can reach this".

### Change 12 — a declared reach gives no standing

**Documents:**

- `5b` §11 changes.
- `6a` §7 gains two rows in the decisions table, and its read-surface paragraph changes.
- `3d` §9 and `2a` §4.2 now say *principal* where they said *actor*.
- `5a` §6 now says context requirements cover standing. IB-16 now says *principal* where it said
  *caller*.
- `3e` §9 and EV-15 now say *principal identity* where they said *actor identity*. The two named
  one concept, which CM-3 forbids.

**What changes.**

- A profile's read policy names which principals hold standing for which read operations. A
  declared reach is not that policy.
- A profile decides how a system identifies a principal. It also decides which principals may hold
  standing at genesis.
- IB-16 is new in `v2`, so no `v1` claim rests on its old wording. A reader checked that it binds
  the same party.
- EV-15 keeps its force words and binds the same four identities. Only the fourth one's name
  changes.

**What it invalidates.** A profile or realization that treats "reachable only from this host" as
"operator only" does not conform to `v2`.

### Change 13 — genesis demonstrates refusal without standing

**Documents:**

- `7b` §9 gains a third genesis demonstration, and §12 adds **CD-18**.
- `0z` §2: the range becomes CD-1 … CD-18.

**What changes.** **CD-18** requires a genesis claim to show that the first baseline refuses a
principal without standing. The claim shows this at each kind of operation the baseline declares,
read operations included.

**What it invalidates.** A genesis claim without that demonstration is incomplete under `v2`.

### Change 23 — the family takes in the model of a governed system: Part I

**Documents:** `1a` §3 to §8; `1b`, renamed *PGC Model*, §1 and §2 (SM-14 to SM-21 added); `1c` §4 to §6 and §9 (AI-19 to AI-24 added); `0z` §2. Every document that named the *Semantic
Model* now names the *PGC Model*.

**Occasioned by** RI-2's model, which the owner closed and RI-2 then proved on a running system. `v1` says
what makes a change governed. It does not say what a governed system is made of, or who answers for each
part. RI-2 needed both, and found rules that no document carries.

**A ruling comes first.** Where `v1` and the model disagree, the family takes the model's meaning. The owner
made this ruling for this change alone. `0z` §3 stands: a realization occasions a revision, and a ruling
decides it.

**What changes in `1a`.**

- **Terms added:** business intent, business capability, policy, behavior, binding, subdomain,
  atomic workflow, trigger, run, component contract, component, record type and record.
- **Terms retired:** *capability* and *contract*, in favor of *component contract* and *component*. A
  *business capability* is what a system can do for its stakeholders, and the short word fitted both.
- **Policy changes meaning.** `v1` said a policy states intent. A policy is now the part of governance that
  says what must hold, and something always enforces it.
- **§3.1 speaks of four *senses* of governance,** no longer of four levels.
- **§3.2 gains seven relations:** narrows, belongs to, carries, starts, calls, realizes and binds.

**What changes in `1b`.** §3 to §14 keep their subjects and their numbers. The model of the whole system joins
them in §2, ahead of the governed transition. Change 24 revises §7, §8, §13 and §14.

| Section | Says | Requirements |
|---|---|---|
| §2 to §2.5 | The five layers: language, rules, specification, execution and binding | SM-14 to SM-18 |
| §2.6, §2.9 | How a system divides, and that each capability has one owner. The stakeholder's view and the governance view | SM-19 |
| §2.8 | Policy encloses behavior | SM-20 |
| §2.7 | Decision, state and interaction, each with one owner | SM-21 |

The sections on omissions, invariants and conformance become §15 to §17. A term index follows them.

**What changes in `1c`.** AI-19 to AI-24 restate the new requirements as properties of a built system, each
with what violates it and what shows the violation.

**What stays.** Under this change, SM-1 to SM-13, AI-1 to AI-18 and CM-1 to CM-8 keep their obligations. A
realization still chooses its
own kinds (KV-9). The model names concepts and requires no artifact for any of them.

**What it invalidates.** A claim against `v2` has to show the fourteen new requirements. A realization that lets
two workflows take one decision, or hides a business rule in a component, now fails to conform. A claim
discharged against `v1` keeps standing against `v1`.

**What must be examined again (CM-7).** Later parts of this change settle each of these:

- *Capability*, in `3d` and the fourteen other documents that use the word.
- *Specification*, which `7a` §3 uses for a document of this family.
- *Complete*, which `3b` §2 defines for a snapshot.
- *Binding*, which `1a` now defines and `3d` §6 refines. `3d` still speaks of contracts alone.
- The categories of `2b` §3, which have no place for a binding yet (Change 20).

### Change 24 — a party can verify a refusal for closure failure

**Documents:** `1b` §7.1, §8 (§8.4 added), §9, §11.3, §13 (§13.2 added), §14 and §16 (SM-3 and SM-12
revised); `1c` AI-14 and AI-16.

**Occasioned by** a review of Part I, which found a contradiction already present in `v1`. SM-4 requires a refusal
when the system cannot establish a closure. Yet §8 asked every governed transition for an established
closure, §13 asked for the result of every predicate, and §14 asked a checker to re-evaluate the recorded
closure. So a correct refusal under SM-4 could never count as governed, and no checker could verify it.

**What changes.**

- **§8.4 gives a closure-failure refusal its own five tests.** The failure is real, the system evaluated no
  rule, the determination is `refuse`, the state is unchanged, and the evidence shows all four.
- **§13.2 says what the evidence must hold** in that case: the proposal and its principal, the state and the
  pinned sources, the missing prerequisite, the basis for finding it missing, and the refusal.
- **SM-3** applies its complete rule set where a closure is established.
- **SM-12** adds that a check re-examines the recorded basis of a closure failure. The ban on rediscovering a
  closure covers both cases.
- **AI-14 and AI-16** say the same of a built system.

**What stays.** The system still refuses whenever it cannot establish the closure or the principal's standing.
An admission still needs every test of §8. The new tests support only a refusal.

**What it invalidates.** A realization whose evidence of a closure failure carries only a refusal label no
longer has adequate evidence (SM-8).

**What must be examined again.** These state the established-closure case alone:

- `3e` §3.1 and EV-1, in Part III;
- `7a` §7, whose row for SM-12 re-derives from the closure and rules, in Part VII.

CA-12 and EN-9 already require a system to tell the two refusals apart, and they agree with this change.

### Change 25 — Part I says one thing about behavior, identity, comparison and ownership

**Documents:** `1a` §3.1, §3.3, §8 (*runtime*, *component contract*), §9 (*trace*) and §10 (*version*); `1c` §3,
§9, AI-1, AI-2, AI-7, AI-9, AI-11, AI-12, AI-21, AI-22 and **AI-25** (added); `0z` §2.

**Occasioned by** the same review of Part I. The owner accepted the proposed answers on 2026-12-26.

**What changes in `1a`.**

- **Behavior** means only what the declarations say. The fourth sense in §3.1 becomes *execution of declared
  behavior*.
- **Runtime.** It applies the determinations the snapshot prescribes and evaluates the conditions of its run.
  The old text, "makes no governing determination", seemed to forbid what AI-3 allows.
- **Component contract.** A replacement must meet the contract and every obligation of the binding. A matching
  interface alone is insufficient.
- **Trace.** An absent occurrence proves something only once a party has established that the trace is complete
  for its scope.
- **Version** separates a snapshot's identity from an artifact's identity.

**What changes in `1c`.**

- **§3 names five things that every comparison of two runs holds the same.** AI-1, AI-2, AI-11 and AI-12 use
  them. The fifth is the governance *declared* to apply, rather than the closure the system established. A
  system with ambient authority establishes a different closure from each position, and AI-2 must catch that.
- **AI-7** covers conjunction (SM-5a).
- **AI-9** names its subject, the sealed representation.
- **AI-21** covers the evidence obligation (SM-18).
- **AI-22** covers one subdomain for each workflow, and the receiver's ownership of an interaction (SM-21).
- **AI-25** restates SM-7a and SM-7b for a built system. AI-8 speaks of refusals alone.
- **§9** states the premises of each property. Execution still enforces grants and declared conditions.

**What it invalidates.** A claim that rested on a matching interface, or on absence from an incomplete trace, no
longer holds. AI-25 adds an observation to show. The obligation behind it is already SM-7a and SM-7b.

**What must be examined again (CM-7).** Part III settles each of these:

- `3c` §2 and RT-1, which still say that a runtime makes no governing determination;
- `3d` §3.1 and §8, which rest replacement on the contract alone;
- `3e` §4, which says that what is not evidenced did not happen.

### Changes 14 to 18 — how domains join into one system

**Documents:** `2g` *Composition & Federation* (new, CO-1 to CO-15); `2e` §9; `2b` §7.2 and §10; `6c` §7; `0z` §2.

**Occasioned by** RI-2, which joins six domains under three authorities through sealed manifests. `v1` names
federation as a relation, and leaves open whether it is also a governed subject.

| Change | Rule | Requirements |
|---|---|---|
| 14 | A manifest joins domains. The result is a federation when its members answer to two or more authorities, and each one accepts it | CO-1, CO-2, CO-4 to CO-6 |
| 15 | A domain declares each event that others may depend on as published | CO-9 |
| 16 | A crossing needs the manifest's permission and the receiver's own governance | CO-7, CO-8 |
| 17 | An event leaves every erasable value out | CO-10 |
| 18 | Each manifest version names the version it replaces | CO-3 |

`2g` also takes in the model's rules about local copies (CO-11), duties (CO-12 to CO-14) and a member's exit
(CO-15).

**It answers a question that `v1` left open.** Federation stays a relation. The manifest that records it is the governed
subject, and its category is Normative.

**What it invalidates.** A claim about a system that joins domains without a manifest. A system with one domain keeps its
claim.

### Change 20 — binding is a semantic category

**Documents:** `2b` §2.4, §3, §4, §5 and §11 (GO-13 and GO-14 added).

**Occasioned by** RI-2, whose identifications, grants, realization bindings and evidence obligations fit none of the six
categories. Each one only ties a name to a real thing.

**What changes.** The ontology gains a seventh category, *Binding*. §3.2 names three tracks, policy, behavior and
binding, and says which categories each admits. §2.4 names four levels of description. §5 now uses only the relations of
`1a` §3.2 (CM-6).

**What it invalidates (`2b` §9).** Each classification that placed such an element in another category. The contracts of the
other six categories keep their obligations. `3d` §6 names the category when Part III is revised.

### Change 22, Part II — the model's own rules

| Rule | Requirement | Section |
|---|---|---|
| Each value, reference, relation and whole has a declared shape, and a term has one meaning in its subdomain | MB-16 to MB-19 | `2c` §12.1 |
| The vocabulary places each kind by level, road, track and category | KV-11 | `2d` §3.1 |
| An authority names the role that accepts for it | CA-14 | `2e` §3.7 |
| Role holdings have a declared start and end. Policy keeps some roles and some acts apart | CA-15, CA-16 | `2e` §3.8 |
| A use that policy ties to consent needs that consent | CA-17 | `2e` §3.9 |
| The new owner, the outgoing owner and a steward sign a change of a domain's owner | CA-18 | `2e` §3.7 |
| An evaluation ends and reads only declared inputs | EN-15 | `2f` §3.3 |
| Each obligation has one accountable source and a record of its checks | EN-16 | `2f` §4.3 |
| A step that checks rules has a rule to check | EN-17 | `2f` §4.1 |

**What it invalidates.** A claim against `v2` has to show each of these. RI-2 still declares three rules of Part II as open or held in
part: consent (CA-17), the age limit of a local copy (CO-11) and a member's exit (CO-15).

CA-18 comes from RI-2's design. No rule of its model names it, and RI-2 has not built it. The owner ruled on 2026-12-26
that the family takes it. RI-2 must declare it open when it follows `v2`.

The owner then added the outgoing owner's signature, on the same day. RI-2's design asks for the new owner and the steward alone.
Where the outgoing owner cannot act, the act states why.

### Change 26 — a refusal shows the grounds for its own cause

**Document:** `2f` §6.1, §8 and EN-8.

**Occasioned by** Change 24. EN-8 asked every refusal for the obligation that refused it and the closure it came from. A
closure failure has neither. EN-8 now asks it for the missing prerequisite and the basis for finding it missing.

**What must be examined again.** `3e` §3.3, which cites EN-8, joins the Part III list of Change 24.

### Changes 19 and 21 — an event starts a run only along a declared path, under a grant

**Documents:** `3g` *Interaction* (new, IA-1 to IA-13); `3a` §8 and EX-11.

**Occasioned by** RI-2, where runs start one another through events, requests, replies and deadlines. EX-11 said that an event
must not trigger execution. `3a` §8 let later activity arise from a declared interaction. The two read as a conflict, and no
document said what permits a start.

**What changes.**

- **EX-11 is revised.** An event by itself triggers nothing. A run may begin on an event along a start path that the receiver
  declares, under a grant that the receiver's governance admits.
- **`3g` defines the start path and the grant.** It specifies five triggers, the order of checks, what an event carries, how a system
  delivers it, how a process waits and how a start ends.

**What stays.** An event is evidential and governs nothing. EN-13 and EV-4 keep their rule: no determination reads the evidence of an
earlier one.

**What it invalidates.** Under `v1`, no event starts a run, so a claim about such a system stands on EX-11. A claim against `v2` has to
show IA-1 to IA-13 for each way a run starts.

### Change 22, Part III — the model's own rules

**Documents:** `3f` *Records & Transactions* (new, RC-1 to RC-12); `3a` §3.3, §3.4; `3b` §7; `3c` §3.2, §7.2, §7.3; `3d` §6, §8; `3e` §12
to §14.

| Subject | Requirements | Section |
|---|---|---|
| Who changes records, one transaction for each run, repeats, outside changes, erasure | RC-1 to RC-12 | `3f` |
| What a step calls, and which inputs a workflow takes | EX-22 to EX-24 | `3a` §3.3, §3.4 |
| A snapshot sealed in parts, and verification by a stranger | SN-15, SN-16 | `3b` §7 |
| Readiness, an operator's stop, and what a caller hears | RT-14 to RT-16 | `3c` |
| One component for each call, with a stated cost and basis of fitness | CP-14, CP-15 | `3d` §6 |
| Claims that a verifier can settle, protected values, reviews | EV-20 to EV-24 | `3e` §12 to §14 |

EX-19 to EX-21 stay in `3a`, where they keep their identifiers. `3f` builds on them.

**What it invalidates.** A claim against `v2` has to show each of these. RI-2 still declares four as open or held in part: the
operator's stop (RT-15), evidence obligations and reviews (EV-20, EV-21, EV-24), a hidden protected input (EV-23), and equal obligations
after a replacement (CP-10).

### Change 27 — *component* replaces *capability* as the unit of work

**Documents:** `3d`, renamed *Component*; every document that used *capability* for a unit of work.

**Occasioned by** Change 23, which retired *capability* in favor of *component contract* and *component*. A *business capability* is what a
system can do for its stakeholders, and the short word fitted both.

**What changes.** The word, and the address `3d_component.md`. The CP requirements keep their identifiers and, apart from CP-10, their
obligations.

**Part III also follows Changes 24 to 26:**

- `3e` §3.1, §3.3 and EV-1 cover a closure failure. EV-1 now asks for every point that §3.1 requires for its case.
- `3c` §2 and RT-1 say that a runtime decides no question of admissibility. RT-13 still says that it never establishes what governs.
- `3d` §8 and CP-10 rest a replacement on the contract and on every obligation of the binding.
- `3e` §4 says that absence proves something only in a complete record.
- `3d` §6 names the category *Binding*.

**`3g` and `3c` §7.2 say *principal* for the party that asks.** `1a` keeps that word apart from *caller*, which carries the request.
IA-2 and IA-5 follow, with the same obligations. `3f` §7 ties a request identity to the principal, by the owner's ruling of
2026-12-26. RC-7 keeps its text.

### Change 22, Part IV — the model's own rules

| Rule | Requirement | Section |
|---|---|---|
| Each phase records its decisions, the need or rule behind each, and the questions that remain | TR-26 | `4d` §4 |
| A change keeps what its dependents use, moves them in the same release, or takes a new identity | SU-14 | `4e` §7.1 |

`4d` §13.1 lists the questions that show whether a specification is complete, and names the document that owns each one.
`4c` §2.5 shows when a thing keeps its identity. Both restate rules that other sections hold.

**What it invalidates.** A claim against `v2` has to show both. SU-14 adds to SU-11 and SU-13: they fix where a changed meaning
appears, and SU-14 fixes what it may do to those who rely on it.

### Change 22, Part V — the model's own rules

| Rule | Requirement | Section |
|---|---|---|
| A grant relies only on an identification that the platform's boundary supports | IB-17 | `5a` §6.2 |
| Every outcome, and every ending without one, has a declared result class | IB-18 | `5a` §7 |
| Permission to read declarations or evidence opens no business record, and each record type is settled on its own | IN-17 | `5b` §11 |

`5a` §6.1 shows how the ingress contract meets the start path and the grant of `3g`. `5b` §2.1 says that a workflow that only reads is
an execution, and so no read operation. `5b` §11 applies EV-22 to refusals. These three restate rules that other sections hold.

**What it invalidates.** A claim against `v2` has to show IB-17, IB-18 and IN-17.

### Change 22, Part VI — the model's own rules

| Rule | Requirement | Section |
|---|---|---|
| A domain's policy states the business capabilities it requires and the ones it permits | DP-12 | `6c` §5.1 |
| A domain declares its subdomains, and each workflow and record type names one of them | DP-13 | `6c` §5.2 |
| A relation between records stays inside one subdomain, and a reference may cross | DP-14 | `6c` §5.3 |

SM-15, SM-20 and SM-21 already hold the general rules. DP-12 and DP-13 say what a domain must declare so that construction can check
them. `6a` §8.1 explains how construction tests SM-15. `6c` §10.1 shows how a subdomain becomes a domain.

`6a` §7 lists four more decisions that Parts II and III leave to a profile: the forms of call, how long a request identity lasts,
how many attempts a delivery gets, and how a member proves its identity. Its row on principals now covers the accepted methods of proof.

**What it invalidates.** A claim against `v2` has to show DP-12 to DP-14. A profile has to decide each of the four where a claim it
supports depends on it (NP-8).

### Change 22, Part VII — the model's own rules

| Rule | Requirement | Section |
|---|---|---|
| A claim that rests on a checked proof states its claim, model, premises, checker and what stays open | CF-15 | `7a` §7.6 |
| Each premise holds for the subject, and construction checks those about declarations in every release | CF-16 | `7a` §7.6 |
| A claim says where a bounded search or a review stands in for a proof | CF-17 | `7a` §7.6 |
| A demonstration with a proof checks both the argument and the premises | CD-19 | `7b` §5.5 |

A checked proof adds no discharge class. The four classes of `7a` §7 stay, and so do CF-8 to CF-10 and CF-13.

**Part VII also settles three points that earlier changes left to it:**

- Change 23: `7a` §3 calls its first class *family document*. It said *specification*, which `1b` §2.3 now defines as the declarations
  of a system. `1b` and `7b` name the class nowhere.
- Change 24: `7a` §7.4 gives SM-12 one row for each of its two cases. `7b` §3.1 names the grounds of a closure failure.
- Change 29: `7a` §2 says how a claim treats a domain profile.

`7a` §3 also places `2g`, `3f`, `3g` and `4e` in the table of subject classes. `4e` had no row before.

**What it invalidates.** A claim against `v2` that rests on a proof has to show CF-15, CF-16 and CD-19.

### Change 28 — *generation* names the act, and *realization* only the implementation

**Documents:** `4d` (TR-7, TR-17, TR-18, TR-20, TR-21); `4a` §4.2 and GC-2; `6a` §7; `0c`.

**Occasioned by** two uses of one word. `4d` called the act that turns a design into declarations *realization*. Everywhere else, a
realization is an implementation of this family. One sentence of `4d` used both.

**What changes.**

- `4d` calls the act **generation**, and defines the word. TR-17, TR-18, TR-20 and TR-21 keep their obligations.
- TR-7 says *artifact* where it said *capability*, a word that Change 27 retired.
- GC-2 says that construction must not execute a **component** to determine admissibility. It said *a realization*. `4a` §4.2 always
  spoke of the implementation under judgment, so the rule now names it.
- `4d` §1.1 no longer lists terms of earlier working material. An example takes its place.

**What it invalidates.** Nothing. A realization that met these requirements still meets them.

### Change 29 — a domain writes its own domain profile

**Documents:** `6c` §1.1 (new) and DP-15 (new); `6a` §6.

**Occasioned by** a conflict inside this draft. `6c` §1 said that the system that claims a domain profile does not author it. CO-4 rests on
a domain's *own sealed profile*, which names the compositions the domain accepts. RI-2's design also has each domain declare its
own profile. The design wins such a conflict, by the owner's ruling for this revision (Change 23).

**What changes.** The domain's owner accepts the domain profile, and the domain's own snapshot seals it. DP-15 adds the safeguard: a
snapshot never claims a domain profile in place of the outside profile that SN-7 requires. So a domain can add restrictions, and can
remove none.

**What stays.** SN-7 and NP-7 keep their text and their force for the claimed profile. DP-1 and DP-2 still keep a domain from
weakening what governs it.

**What it invalidates.** Nothing that a requirement held, because no DP requirement stated the old sentence.

**What must be examined again.** `7a`, in Part VII: a claim against a domain profile.

The owner confirmed this change on 2026-12-26.

### Change 30 — three relations join the closed set

**Document:** `1a` §3.2.

**Occasioned by** `3f` and `3g`. Both rest on facts that §3.2 had no relation for, and CM-6 admits no other relation. The owner accepted
the additions on 2026-12-26.

**What changes.**

- *Reads*, *changes* and *announces* join the set. It now has 24 relations.
- *Belongs to* also holds between a transition or an interaction and its atomic workflow (RC-2, SM-21).

**What stays.** CM-6 keeps its text, and the set stays closed.

**What it invalidates.** Nothing. RC-2, RC-3, IA-6 and SM-21 already state the obligations that use these relations.

### Change 31 — Part 0 takes three documents, and the annex goes

**Documents:** `0a` *Why Protocol-Governed Computing* and `0b` *A Gentle Introduction* (new); `0z` §§1, 2, 3, 4 and 7. Removed: *Problem and
Motivation*, *Diagnosis and Principles*, *Visual Representation of the Standard*, *Implementation Guidance* (`8a`) and *Migration and
Adoption* (`8b`).

**Occasioned by** the owner's review of the non-normative documents. Several said the same things as the normative parts, and the family
gave a new reader no easy way in.

**What changes.**

- **`0a`** joins the problem and the diagnosis in one argument. It drops the list of principles. `1b` and `1c` state what those principles
  led to, as requirements with identifiers.
- **`0b`** follows one order through a small shop, and points to the document that states each part exactly. It takes the place of the visual
  representation, with a new figure, and draws on RI-2's design 1c. The five layers stay in `1b` §2 alone.
- **The annex goes.** RI-2's own documents now hold the implementation material. `1c` §2.2 already separates techniques from invariants.
- **`0z` §3 gains the test for an over-specified document,** from `8a` §4.7. The test now stands among the rules for the family's documents. It
  states no MUST.
- ***Migration and Adoption* leaves the family.** RI-2 keeps it, as advice.

**What stays.** No normative document changes, and no requirement changes. `0z` states no new requirement of a governed system.

**What it invalidates.** No claim, because every removed document was non-normative. A citation of a removed document names it as `v1`
holds it.

### Change 32 — each document marks the terms it reserves

**Documents:** `0z` §4 and §7. The documents that define terms gain marks.

**Occasioned by** the owner's request for one alphabetical list of terms, each with a link to its definition.

**What changes.**

- An invisible mark stands in front of the words that define a term, 215 in all. The mark declares two facts: the word is reserved, and this
  is its definition.
- `0z` §4 states the convention, without a MUST.
- `projections/terms_a_to_z.md` lists every marked term and links to its mark. The list does not claim to be complete.
- The terminology tool reads the marks. It no longer searches for definitions by their wording.
- The page replaces `terminology_index.md` and `vocabulary_violations.md`. The tool prints its findings, and `tools/checks.sh` fails on a defect. Two
  notes on earlier versions of the index, `vocabulary_triage.md` and `vocabulary_locality.md`, go as well. The `v1` tag keeps them.

**What stays.** Outside `0z`, a script compared each document with its text before the change. With the marks removed, every document is the same, byte
for byte. No requirement changes.

**What it invalidates.** Nothing.

### Change 33 — each reserved word has a definition that stands alone

**Documents:** `1a`, `1b`, `2a` to `2g`, `3a` to `3g`, `4a`, `4b`, `4d`, `4e`, `5a`, `5b`, `6a`, `6b`, `7a` and `7b`.

**Occasioned by** the owner's review of the terms from A to Z. A link often opened at a table row, a question or an example, and the reader
had to work out the meaning from the text around it.

**What changes.**

- **Each mark stands at a definition.** Where it stood at a table row or a rule, the document now states the definition first. The tables and
  rules stay.
- **Six definitions in `1a` now agree with the rules.**
  - *Outcome*: a realization that can produce another outcome does not meet the contract. The old text blamed the contract. *Declaration*
    already says that a system which diverges from its declaration is in violation.
  - *Refusal* covers a closure that the system cannot establish, as `1b` §7.1 does.
  - *Transformation* covers genesis, which produces the first baseline (`1b` §11).
  - *Trigger* names the five forms of `3g` §3.
  - *Attestation* covers any stated property, as `3e` §6 does. It is a *statement*, because *assertion* has a meaning of its own in `2f`.
  - *Policy* bounds bindings as well as behavior, as `1a` already said under *binding*.
- **`5b` uses *caller* as `1a` does.** A caller is whatever reaches a surface and asks for a principal. In `5b` it issues a read operation.
- **`2f` tells an *assertion* from a *rule*.** An assertion becomes a rule of a determination when the applicable closure supplies it.
- **Seven declared words gain a mark:** *attesting party*, *complete*, *declared extension*, *grounding*, *parameterization*, *read surface*
  and *semantic owner*. *Selection* and *constraint* stay unmarked. The family also uses both words in their plain sense.

**What stays.** Every requirement keeps its identifier, its words and its force.

**What it invalidates.** No claim. A reader who relied on the old *outcome* now finds the realization at fault, and not the contract.

### Change 34 — one test for "the same capability"

**Documents:** `1a` (*business capability*, *governed state*); `1b` §2.9 and §16 (SM-20).

**Occasioned by** a study of how the reserved words depend on one another. It found two gaps.

**What changes.**

- **Two parts provide the same capability only when both name one declared capability.** `1b` §2.9 joins the capabilities of several
  parts, and SM-20 compares them. Neither said when two capabilities are one. SM-20 now requires a check to compare declared identities,
  and forbids it to compare descriptions. SM-16 already asks each check for one answer from fixed inputs, and a comparison of wording cannot give that.
- **`1a` says where a capability gets its identity:** from its declaration, where people fix its meaning and scope.
- **`1a` defines *governed state* through permitted *changes*.** The old text said *transitions*. A transition needs a determination, a
  determination needs a proposal, and a proposal needs governed state, so the four definitions ran in a circle.

**What stays.** SM-20 keeps its identifier and its earlier obligations. SM-19 still gives each capability one workflow within a domain.

**What it invalidates.** A claim against the `v2` draft that matched capabilities by their descriptions. `v1` has no SM-20, so no claim
against `v1` changes.

### Change 35 — what a correct implementation is

**Documents:** `1b` §2.10, new; `7a` §7.6 and §11.

**Occasioned by** the owner's question: how can anyone say that software does what its specification says in every possible case, and not
only in the cases that ran? `7a` §7.6 already says what a checked proof must state. No document said what a proof of the whole system would show.

**What changes.**

- **`1b` §2.10 defines *correct implementation*** through three claims. *Sound design*: every history the specification allows satisfies the
  rules about runs. *Faithful realization*: the specification allows every history the real system can produce. *Progress*: every
  trigger reaches one of the five endings of `3g` §9.
- **The section states three limits.** A correct implementation rests on its premises, is relative to the specification and its contracts, and is only as
  strong as its support.
- **`7a` §7.6 points to the three claims**, and `7a` §11 tells a correct implementation from a system that does what people wanted.

**What stays.** Every requirement keeps its identifier, its words and its force. No system has to be proved a correct implementation.

**What it invalidates.** Nothing.

### Change 36 — the chapters agree before the release

**Documents:** `0a`, `0b`, `0z`, `1a`, `1b`, `2b` to `2g`, `3a`, `3b`, `3e` to `3g`, `4a`, `4c` to `4e`, `5a`, `5b`, `6a`, `6b`, `7a` and
`7b`.

**Occasioned by** the owner's release review of the whole family.

**Four changes of substance.**

- **Endings belong to attempts** (IA-8, IA-13, `3g` §9). One event may reach two paths, where one commits and the other fails and tries
  again. The old text gave the trigger one ending. Each attempt now has one. An event takes effect at most once at each path. The system
  handles each delivery or parks it. A parked delivery stays open until its named party releases it, and the standard does not promise that
  the party will act.
- **A composite identity covers content** (ID-15, `4c` §7). The old text derived it from the constituents' identities alone. Since Change 1 an
  artifact keeps its identity when its meaning changes, so identities alone would miss an amendment. SN-2 already asks for content.
- **A correct implementation carries over fewer rules than Change 35 said** (`1b` §2.10). A rule that limits each history, or compares each
  pair, still holds when histories are taken away. A rule that requires some other history to exist may not. A history now also holds the
  attempts that started no run and the triggers that still wait.
- **Execution closure says what lies outside it** (SN-4, `3b` §5): a run's declared inputs and the physical substrate.

**Requirements that say the same thing more exactly.**

| Requirement | What the text now says |
|---|---|
| RC-7 | A repeat is judged again where nothing has committed, as `3f` §7 already said |
| CO-3 | Only the versions after the first name the version they replace |
| CO-9 | The limit on what a receiver depends on speaks of events. Service contracts cover replies |
| TR-15 | Genesis is the exception, as TR-15a already said |
| MB-1, EN-10, EX-6, EX-10, EX-13, SN-10, GC-4, GC-5, TR-15a, SU-5, SU-8, IB-1, IB-10 | The same prohibition, with *MUST NOT* in place of "no … MUST" or "nothing … MUST" |

**Conformance sections that disagreed with their own rules.** `2b` §12 asks one provenance of each element, not of each kind. `4a` §15 and
`6b` §12 no longer claim that one comparison rules out every undeclared input. `5b` §16 allows an empty answer that is correct. `1a` leaves the
classes of conformance subject to `7a` §3. `7b` §5.5 says what a search without a counterexample shows.

**CO-10 stays as it was.** Only the run that asked may use an erasable value from a reply. `2g` §7.4 now says that a later run may not.

**`6a` marks *selection* and *constraint*.** Change 33 left them unmarked. The document introduces both terms, so `0z` §4 asks for the mark.

**`0a` has a new file name**, `0a_why_protocol_governed_computing.md`. Its file code stays.

**What it invalidates.** A claim that derived a composite identity from names alone. A claim against the `v2` draft that counted one ending for
each trigger.

### Considered, and left unchanged

- **RI-2's law K2** (each state change is a declared transition) is already EX-8.
- **RI-2's law N1** (a name mirrors the reference it rests on) is a naming convention that kinds
  define and enforce. `2c` §6.1 already permits that, and `2d` keeps any kind from deriving from a
  name. N1 stays a property of RI-2's kind contracts, not of the family.
- **A four-part "Governance Model"** (semantic, kinetic, identity and authorization models) in place
  of `1b`. `1b` already gives the semantics of change, which is what "kinetic" names. Artifact
  identity already lives in `4c`. Authorization is part of governance in this family, not a separate
  dimension. Changes 10 to 13 close the gap that the proposal exposed, and they renumber nothing.
- **Learnings from the PGSpec-RI1 domain-specification work.** Most of them concern how a domain
  specification is written, and the family already covers those that apply. Explicit time conflicts
  with `1b` §15 and waits for a ruling (*Open questions*, below).

### Restatement — plainer wording, no obligation changed

**Documents:** every normative document of Parts I to VII, `1a` to `7b`.

**What changes.** The text follows the writing rules of this repository. Each requirement names the
party it binds, such as a realization, construction, an evaluator or a claimant. A passive rule
becomes active: "A realization MUST refuse it" replaces "It MUST be refused". Sentences that open
with an "-ing" subject name their actor instead. Long sentences split, and double negatives become
positive statements. A copyedit then cut sentences that restated a point, merged paired "also"
sentences, and replaced roundabout phrasing with plain words.

**What stays.** Every requirement keeps its identifier and its sequence of force words. A script
compared each requirement, and the force words of each document's prose, between `v1` and this
draft, and found no difference. A force-word comparison cannot see a party narrowed or a rule
reversed, so a reader also checked each changed requirement for scope. No obligation is added,
removed, weakened or strengthened.

**What it invalidates.** Nothing. A claim discharged against `v1` text discharges the same
obligation in this wording.

**A second pass on `4b`.** A copyedit of `4b`, every section, made the wording plainer still. A
reviewer then compared each sentence old against new. The reviewer kept the edits that only clarify.
The reviewer reverted those that would have changed meaning. Examples: lowercase "must" in
explanatory text, "may have its own contract" where PJ-3 requires one, "add" in place of the
defined term "author", and an added claim about caches. The force words and every identifier and
section reference match `v1`. No obligation changes, and this pass invalidates nothing.

**A third pass on Part I.** A review found that `1a`, `1b` and `1c` asked too much of a first reading. This pass
changes order and wording:

- `1a` gains a reading guide and an example. §3.2 groups its 21 relations, §3.3 shows the activities in a table,
  and signposts group the 66 definitions.
- `1b` puts the five layers first, carries one example throughout, and explains each formula in words.
- `1c` gives every invariant the same layout, and gains an index of review questions.

A script compared each requirement, definition and relation old against new. CM-1 to CM-8 and all 21
relations are unchanged. Three definitions (*artifact*, *candidate* and *promotion*) and one note under
*determinism* have plainer wording. Change 25 revises four more definitions. The SM requirements keep their text apart from section references, SM-3 and SM-12 (Change 24). This pass changes no other obligation.

**A pass on Part II.** `2a` to `2f` open with a table of questions and an informative example, mostly the applicant example of
`1b`. Dense explanations are shorter and use active sentences. Section numbers stay. Each existing requirement keeps its text,
apart from EN-8 (Change 26).

**A pass on Part III.** `3a` to `3e` open with a table of questions and an informative example. Dense explanations are shorter. Section
numbers stay, except in `3e`, where the last three sections move to §15 to §17.

**A pass on Part IV.** `4a` to `4e` open with a table of questions and an informative example. Dense explanations are shorter. Section
numbers stay. Each existing requirement keeps its text, apart from those that Change 28 names. The numbered examples in `2g` §2 and
`3g` §2 had run together, and each step has its own line again.

**A pass on Part V.** `5a` and `5b` open with a table of questions and an informative example. Dense explanations are shorter. Section
numbers stay, except that `5a` §1.1 becomes §1.2. Each existing requirement keeps its text. Two wordings follow earlier changes:

- `5a` §4 calls its first relationship *selection*. It said *identification*, which `1b` §2.5 now uses for the binding that ties a
  declared party to a principal.
- `5a` §11 gives a *snapshot* as an example of a scope, where it gave a *version* (Change 1).

**A pass on Part VI.** `6a` to `6c` open with a table of questions and an informative example. Dense explanations are shorter. Section
numbers stay, and new subsections divide `6a` §7. Each existing requirement keeps its text. The requirement lists of `5a` and `5b`
lose one stray blank line each.

**A pass on Part VII.** `7a` and `7b` open with a table of questions and an informative example. Dense explanations are shorter. `7b`
§5.1 gains a table of the trouble that a test should make. Section numbers stay. Each existing requirement keeps its text.

### Outside `spec/`

- `doc/` leaves the repository. `realization_map.md` measured RI-1, which is frozen at `v1`, and its check goes with it. The README now
  asks for review. *Open questions*, below, holds the two rulings still open. The `v1` tag keeps the folder as `v1` had it.
- `profile_authoring/` leaves the repository. It held a worksheet, scripts and examples built on RI-1, and it never had authority. The `v1`
  tag keeps it. RI-2's platform ledger asks the same kind of questions.
- `projections/` is regenerated.

### Open questions

`v2` leaves both questions open. Each waits for the owner's ruling, and a ruling is a later revision.

**1. Who wrote a generated declaration?** The ontology gives every element one provenance: authored, derived or produced (GO-2). A person
answers a design, and a generator writes a declaration from the answers. GO-2 does not say which value that declaration takes.

- If it is *authored*, its provenance hides the generator, and EV-12 loses its subject.
- If it is *derived*, nobody may edit it (PJ-8), and it can confer no authority (GO-9). That suits a workflow. It does not suit a
  generated constitution.

*Candidate answer:* a realization admits one layer as the source, and only that layer is *authored*. Every layer generated from it is
*derived*. The question becomes live when a generator writes a governing element, or when a claim must state where a generated declaration
came from. A ruling would change `2b` §6.

**2. Does the model need explicit time?** The PGC Model orders a determination before its transition, and says nothing about duration
(`1b` §15). The PGSpec-RI1 work on domain specifications found three needs: each rule states when it applies from, a timer or an open question bounds
each state that waits, and a timer can start on a transition. `3g` §8.3 now covers deadlines. The rest may belong in a domain profile
(`6c`) or in the execution model (`3a`).

Two more findings of that work need the same check: its three conformance levels against `7a`, and a person's attestation shown apart from a machine check against
`3e`.

---

## `v1` supersedes `v0`

**Predecessor:** `v0`.

**`v1` is declared, and `VERSION` reads `v1`.** A claim may now name `v1`. A claim discharged
against `v0` keeps standing against `v0` (SU-10, `0z` §5.1).

**What it adds and relaxes, in sum.** Eight new obligations bind realizations: SU-12, EX-17, CP-12,
EV-18, EX-18, CP-13, EV-19 and GC-15. One obligation is relaxed: SU-7 bounds retention. Four
changes declare them, below.

**Occasioned by** normative changes that the `v0` restatement could not carry. The restatement
entries under `v0` change wording only. A change to an obligation needs a successor identity, and
this is where those changes accumulate.

### Change 1 — retention of a superseded thing is bounded, and deletion is a recorded act

**Documents:** `4e` §1, §5, §6 (§6.1 and §6.2 added), §11 (SU-7 revised, **SU-12** added), §12;
`0z` §2 (the Supersession range becomes SU-1 … SU-12).

**Occasioned by** a contradiction inside `4e`. §6 permitted deletion of a superseded thing as "a
separate, deliberate human act". SU-7 required the thing to stay in the canonical record and
reachable by inspection, with no limit and no exception. So the invariant forbade what the section
permitted. Separately, a realization accumulates superseded artifacts with nothing that can ever
retire them.

**What changes.**

- **SU-7 is bounded.** A superseded thing must be retained while any **retention condition** holds,
  not forever. §6.1 defines the conditions. Something still names the thing, or names a sealed
  snapshot that contains it: a current baseline, a standing conformance claim, or an evidence record
  within its profile's retention period.
- **SU-12 is added.** Once no retention condition holds, a person may decide to delete a superseded
  thing. The deletion is a governed transformation. Its record names the deleted identity, the
  deciding party, and the determination that no retention condition held.
- **SU-8 is unchanged.** No mechanism decides a deletion. §6.2 now says a realization may carry out a
  deletion a person decided.
- **"Retention condition" is a new term**, introduced and defined in `4e` §6.1.

**What it invalidates.**

- **SU-7 is relaxed.** A realization that retained every superseded thing indefinitely still
  conforms, so no existing claim of retention is invalidated.
- **SU-12 is a new obligation, on deletions only.** A realization that deleted a superseded thing
  without a recorded, governed act does not conform to `v1`. A deletion of an artifact that was
  never superseded is an ordinary transformation, and SU-12 does not reach it.
- **A claim discharged against `v0` keeps standing against `v0`** (SU-10, `0z` §5.1).

### Change 2 — a non-deterministic result is a captured input, and is judged before it routes

**Documents:** `1a` §9 (*Determinism* and *Replay* revised, **captured input** added); `1b` §12;
`3a` §1 table, §4.5 added, §15 (**EX-17** added); `3b` §9; `3d` §1, §3, §5.3 added, §8, §12
(**CP-12** added); `3e` §5.1, §5.3 added, §13 (**EV-18** added); `7b` §5.3; `0z` §2 (ranges become
EX-1 … EX-17, CP-1 … CP-12, EV-1 … EV-18).

**Occasioned by** a deliberate choice in the reference realization that the family did not admit.
The realization runs non-deterministic atoms. It records a non-deterministic result where it is
produced. Nothing routes on the result until a deterministic step has judged it. Replay substitutes
the recorded result. `ASSERT_NONDETERMINISM_NOT_ROUTED_V0` enforces the routing rule. The family
stated determinism with no qualification (SM-10, SN-11, RT-12, EE-6, CF-12), and the Capability
Standard let only non-governed outputs vary. So any judged non-deterministic value that reached
governed state broke every equivalence claim as written. A realization may not decide a revision
(`0z` §3). This one exposed a case the family had not stated.

**What changes.**

- **One new concept, not an exception.** A *captured input* is a value a non-deterministic capability
  produces, recorded once where it is produced, and governed as an input from then on. Determinism,
  replay and every equivalence claim are now stated relative to captured inputs (`1a`, `1b` §12,
  `3b` §9, `7b` §5.3). Determinism stays exact. It now names everything it depends on.
- **EX-17.** Neither a captured input nor the outcome of the capability that produced it may select a
  route. Routing reaches it only through the declared outcome of a deterministic step that judges it.
  EX-2 and RT-6 are unchanged.
- **CP-12.** A contract declares whether its capability is non-deterministic. Each result is recorded
  as a captured input before anything consumes it.
- **EV-18.** Evidence identifies every captured input a determination consumed. The captured input
  sits in its own record, and replay reads that record, never evidence. AI-15 and EV-4 are unchanged.

**Why this does not weaken runtime behavior.** Checked guarantee by guarantee before drafting:
routing on declared outcomes only, unchanged; the runtime originates no behavior (RT-1), unchanged,
because a captured value is an input and not a decision; replay holds, by substitution; equivalence
across runtimes holds relative to the same captured inputs; evidence gains an obligation. Nothing
that was required is relaxed. The only widening is that a governed consequence may now depend on a
recorded non-deterministic value, and only through a deterministic judgement.

**What it invalidates.**

- **Three new obligations** bind realizations: EX-17, CP-12 and EV-18. EV-18 reaches a realization
  that keeps captured values only in its evidence and replays from there.
- **A definition was added to `1a`, and two were revised** (CM-7). Every document that uses
  *determinism* or *replay* was re-examined. Those whose wording depends on the change are listed
  above. The rest state determinism over "the same inputs", which now includes captured inputs by
  definition.
- **A claim discharged against `v0` keeps standing against `v0`** (SU-10, `0z` §5.1).

**Not changed, and considered.** `6b` §6 states a parallel rule for declared environment. The two
kinds of governed input could be stated together. That would be a wording change to `6b` with no new
obligation, and is left for a later restatement.


### Change 3 — every level of a declared composition is traversal

**Documents:** `3a` §1 (**declared composition** and **continuation** added), §4.3, §9, §15
(**EX-18** added), §16; `3d` §3.1, §3.2, §12 (**CP-13** added); `3e` §4, §13 (**EV-19** added); `0z`
§2 (ranges become EX-1 … EX-18, CP-1 … CP-13, EV-1 … EV-19).

**Occasioned by** a failure the SoSyM study found in the reference realization (D2, case O3). The
realization runs contracts as declared pipelines of steps. One step reported an outcome its pipeline
did not list. The runtime proceeded to the next step, recorded nothing, and the workflow accepted a
person it should have refused. `v0` did not reach the case. Execution Model §9 requires nesting to be
declared, but no requirement says that the rules on steps apply inside it. The Capability Standard
says execution knows nothing beneath a contract. Read that way, the pipeline was the capability's
own business, and the contract reported a declared outcome. The realization's governance checked the
pipeline against an outcome subset its author declared, not against the operation's outcome set.

**What changes.**

- **Two new terms.** A *declared composition* is a contract realized as governed steps, each
  dispatching a contract. A *continuation* is what the composition declares for one outcome of one
  composed step. `3a` §9 states that every level of a declared composition is traversal, and that
  each composed step is a step.
- **The contract boundary is placed.** `3d` §3.1: a declared composition is governed structure that
  execution traverses. Beneath the contract lies only the realization of each dispatched contract.
- **EX-18.** At every level of composition, an outcome with no declared continuation refuses.
  Execution never proceeds past it. `3a` §4.3 and the §16 conformance list now say so.
- **CP-13.** A composed step answers for the full outcome set its dispatched contract declares. A
  subset declared beside it does not narrow that set.
- **EV-19.** Evidence records each composed step's outcome and the continuation it selected.

**What it invalidates.**

- **Three new obligations** bind realizations: EX-18, CP-13 and EV-19. They reach a runtime that
  proceeds past an unlisted step outcome, a construction check that trusts a subset its author
  declared, and a step record that carries no outcome.
- **No obligation is relaxed.** A realization whose contracts have no internal composition is
  unaffected.
- **A claim discharged against `v0` keeps standing against `v0`** (SU-10, `0z` §5.1).

### Change 4 — construction refuses an outcome left without an answer

**Documents:** `4a` §7.1 added, §14 (**GC-15** added), §15; `3a` §4.3; `0z` §2 (range becomes GC-1 …
GC-15).

**Occasioned by** the SoSyM study's case O1 (D1). Construction admitted and sealed a workflow in which
a declared outcome had no route. Execution refused when a run reached the gap, as `3a` §4.3 requires.
`v0` treated an unrouted outcome as a finding at run time only. So a sealed representation could
present itself as complete while it carried the gap. The survey of the evaluated composition found
11 such outcomes. No run reached any of them.

**What changes.**

- **GC-15.** Construction refuses a candidate in which a step that execution can reach has a
  declared outcome with no routing, ending or continuation. `4a` §7.1 states the rule and the reason.
  It applies GC-7 (refuse rather than complete) to routing.
- **Execution's refusal stays.** `3a` §4.3 now names construction as the first check and execution's
  refusal as the safeguard for any case construction did not reach.
- **Core, not profile.** Closure at construction is required of every realization. A profile cannot
  make it optional, because an optional closure leaves the gap this change exists to close.

**What it invalidates.**

- **One new obligation**, GC-15, binds construction. A realization that seals a reachable outcome
  with no route does not conform to `v1`.
- **Changes 3 and 4 interact.** Closing a CP-13 gap adds an outcome that a composition surfaces,
  which can open a new GC-15 gap at the workflow above. A realization closes both levels together.
- **A claim discharged against `v0` keeps standing against `v0`** (SU-10, `0z` §5.1).
---

## `v0` supersedes `draft-3`

**Predecessor:** `draft-3` — thirty-two documents, twenty-eight declared changes, frozen.

**`v0` is this family's first non-draft identity.** The version is a single number and it starts at
zero: **ground zero**, the first identity anyone may build against and name in a claim. It is not
a semantic version and carries no major, minor or patch — `4e` §9 holds that a revision is declared
rather than inferred from a number, so the number counts revisions and asserts nothing else.

**Worked under the identity `draft-4`, declared as `v0`.** `draft-4` was the working name while the
revision was open. It was never frozen and never tagged, no claim was made against it, and nothing
outside this repository named it. The single supersession is therefore `draft-3` → `v0`, and Change
1 below is its content.

**Occasioned by exposure, not by a defect.** No finding forced this. Four gates of independent
authoring, realization, execution and transformation produced no undeclared gap in the standard, and
the instruments that examine the text — the terminology and requirement projections — run clean.
**What the programme cannot manufacture is a reader who has not been part of it.** A draft identity
signals *provisional*, and that signal now costs more than it buys.

**It invalidates nothing.** Change 1 altered no obligation on a realization: it repaired
declarations,
moved a definition, declared five refinements, and added **CM-8**, which binds documents of this
family rather than systems. A realization conforming to `draft-3` conforms to `v0` unchanged.

**Five findings are carried into `v0` and are published with it**, each with what would settle it:
**B** (no demonstration for the specification subject class), **C** (`0z` states MUSTs and carries
no
invariants), **C-1** (a demonstration must be capable of failing; nothing requires showing which one
does), **C-2** (`3a` does not name the case that distinguishes read routing from hard-coded routing
that matches), and **C-3** (a profile exclusion bars comparability, and `7a` §10 does not say so).

**Two of those would change what conformance costs.** C-1 and C-2, if carried, may require evidence
a claimant does not need today. Systems claiming `v0` keep their claims — `0z` §5.1: a later
revision does not reach backwards into claims discharged against an earlier one — but a successor
may ask more. Said here rather than left to be discovered.

**Occasioned by the freeze itself.** `draft-3` closed with four findings recorded as outstanding
against it, and a frozen revision cannot absorb them — that is what freezing means. A successor must
exist to hold them, and it must exist before the first one is carried rather than being created to
accommodate it. Opening it now also settles a question that would otherwise be answered under
pressure: **where does the first external finding land?**

**This does not reopen `draft-3`.** The freeze holds. `draft-3`'s text is closed to change, and
nothing arriving after it amends that revision — a finding against `draft-3` is an occasion for a
change here, declared against `draft-3` as its named predecessor (`0z` §5.1, `4e` §9). Systems that
claimed `draft-3` claimed what they claimed; whether they satisfy this revision is a fresh question,
determined fresh (`6a` §9).

### Carried forward from `draft-3`

Four findings were recorded as outstanding at the freeze. **None is yet a change** — each is a
candidate, and each may end as a declared change, a narrowed concern, or a finding considered and
declined with the reason.

| | Finding | Why it was not carried into `draft-3` |
|---|---|---|
| **A** | Whether `6a` should tell a profile author what to notice is missing. Both authoring trials produced logs that under-reported: the family gives an author the list of what to decide (§7) and no way to tell a deliberate silence from an omission. | A new normative section, not a repair to one. |
| **B** | `7b` specifies no demonstration for the **specification** subject class. `7a` §3 names it; `7b` does not mention it. | Carried forward unchanged from `draft-3` Change 10. |
| **C** | `0z` states three MUSTs and carries no invariants. Whether a document governing the family's own construction should carry them is unresolved. | Different in kind from whether `1a` should, which Change 10 settled. |
| **D** | `4d` remains the document with the most vocabulary of its own and the largest invariant set. Narrowed by Change 8's re-review and by Change 26, and not closed. | A clause-by-clause re-review against `8a` §4.7 is what would settle it, and was not undertaken. |

### Recorded against this revision

Findings arising from work done here, on the same terms as those carried forward: a candidate, not
a change.

| | Finding | Why it is not carried |
|---|---|---|
| **E** | Nothing says when a word must become a term. CM-3 requires a document introducing a term to define it, and CM-8 requires the term to sit where its subject matter puts it, but neither says a word must be introduced at all — so nothing distinguishes a term the family needs from a word an author chose to bold. Six terms are declared, defined, and used nowhere afterward: `Promotion` (`1a`), `construction disposition` (`2c`), `projection source` (`4b`), `protocol adapter` (`5a`), `profile derivation` (`6a`), `demonstration coverage` (`7b`). | A new invariant, discharged by every document demonstrating that each term it introduces is used. Six of 167 may not justify one, and the obvious formulation — that family vocabulary must span documents — is contradicted by the evidence: 31 terms are local to one document and 15 of those carry that document's own invariants. |

| **F** | Whether the domain-neutral semantic spaces a runtime must recognize belong in the ontology as a third axis. The reference realization's development converged on nine such spaces, held to be orthogonal and canonically complete; the family names no such axis, and answers *"domain-neutral with respect to what?"* only through `2d`'s open kind vocabulary and a profile's closure over it. | An ontology revision under `2b` §9, which "invalidates every category contract, kind classification, and cross-cutting obligation stated in terms of the affected category". Three things in `2b` stand against it as posed: **Concern** is already defined (§7.2) as *what is being decided about* and stated there to be **not an ontology axis**; §7.1 rejects axes that are "the category restated as a verb", and several of the nine map onto existing categories — occurrence onto **Evidential**, exposed boundary onto **Contractual**, behavior onto **Operational**; and §9's criterion is whether admitting a genuinely new kind requires changing the ontology, where a set derived from one realization's kinds is the named failure. |

The evidence to settle **F** does not exist yet and is a by-product of NOVA **G0**: an independent
author, working from the standard alone and with no sight of the nine, must close a kind vocabulary
for the profile it authors. Convergence on a similar set is evidence the spaces are canonical;
divergence is evidence they were artifacts of one realization. Asserting them into `2b` first would
destroy the experiment that could justify them.

The evidence is in `projections/vocabulary_locality.md`, including its bearing on Finding **D**:
`4d` owns 11 terms, 4 are local to it, and all 4 are cited by a `4d` invariant. `4d` did not invent
vocabulary nothing uses, which narrows D to whether its subject requires that much — the `8a` §4.7
re-review, still not undertaken. `5a` and `2c` each carry 5 local terms and were never the subject
of a finding.

**Change 1 produced two instances of E and corrected them.** `6c`'s pair was reported by the first
harvest as declared and unused; the triage judged that §3 names the distinction and defined them
rather than striking them. They were then declared, defined, and still unused. They are struck in
Change 1 as first proposed — recorded because writing a definition is the tempting remedy for an
unused declaration, and it is the wrong one.

### G0 run `NPP-C`

The first authoring trial against this revision, run by an external worker at commit `e736800d`
under an honour-based firewall. Its integrity held: all 32 documents in the sandbox came back
byte-identical to the pinned commit.

**Finding A is ANSWERED. `6a` supports the distinction.** It took three runs to establish, and the
first two failed for the same reason in different forms.

Run `NPP-C` was handed a taxonomy naming the very distinction A says the family lacks; its clean log
showed the commission working and said nothing about `6a`. Run `NPP-D` ran under a repaired
commission but in the same worker's context, and carried the withdrawn vocabulary forward — a phrase
absent from the commission it was given, and present in the one before it. Run `NPP-E` ran fresh,
with no prior context, and separated the two cases from the text alone: eleven determinations
*expressly permitted by source*, eight *unresolved by family*.

**What rules out recall** is that `NPP-E` extended the claim-type vocabulary as `NPP-D` had, but
with different constructions for the same distinction. Recall reproduces phrasing; derivation
reproduces structure.

**The rule this established outlives G0:** an experiment may constrain the task, but it must not
supply the distinction whose derivability it is measuring — and a worker's memory of an earlier run
is the same contamination reached by a route no prohibition on handed-over material covers.

**Finding F is settled on the question it asked, and not in the way expected.** Three runs closed
three vocabularies from byte-identical text under one scope. `NPP-C` and `NPP-D` closed four kinds
each and match one another — which is the carry-over, not agreement. `NPP-E`, the run that could not
remember, closed five and diverged from both, reaching **workflow** and **capability contract**,
concepts neither earlier run touched.

The result is therefore not *four rather than nine*. It is that **the standard determines no
vocabulary at all**, and `2d` §1 says it must not: *"a family that named its kinds would admit
exactly one platform, and PGC admits as many as there are profiles."* Variation between closures is
the specified behaviour.

**A set the family deliberately declines to determine cannot be a canonical axis of its ontology.**
Where such a set belongs is a profile — which `2d` already says, and which the three runs
demonstrate by closing different ones. F is dispositioned: **not carried into `2b`.**

All three runs share one model, and a different reader would strengthen every line above. It would
not change the divergence, which was observed within one reader.

**One new finding.** The family uses `tenant` in `6b` and `5a` and defines it nowhere, load-bearing
in `6b` where tenants are named as an environmental constraint. The terminology projection is blind
to it by construction — it tracks terms a document declares, and nothing declares this one. It is
Finding **E** from the other side: E asks when a word must become a term; this is a word already
behaving like one.

Two matters the run recorded that are checkable and would matter if they hold: the family supplies
**no form for a profile artifact**, so a profile claim cannot be mechanically checked; and **no
claim vocabulary**, so claim names are not interoperable between profiles. Neither is dispositioned
yet.

The evaluation and the post-run reclassification are in `.github/doc/`.

### Two findings dispositioned, neither carried

**`0z` §2's ranges understate the family by six — declined.** The requirement projection's count
guard found that `SM-1 … SM-12` names twelve positions while `1b` carries fifteen identifiers, the
extra three being `SM-5a`, `SM-7a` and `SM-7b`; `4d` is the same by three more. Range notation
cannot express a suffixed identifier.

**It is not a defect, because the column is not a census.** `0z` §2 opens by stating that a file
identifier is *"an **address**, not an identity"*, and the invariant column is the same kind of
thing: it tells a reader which document to open for `SM-7a`, which it does correctly. Restating it
as counts would create a second statement of one fact that must be maintained in lockstep with the
documents, and would drift from them the first time it was not.

What the finding does establish is a constraint on **instruments**, not on the standard: a check
that treats the map as a count is wrong, and `tools/check_requirement_count.py` adds the suffixed
identifiers explicitly rather than absorbing the difference.

**`tenant` is used and never defined — declined, and an earlier characterization of it withdrawn.**
The term appears twice: `6b` §11 lists *"replication, reachability, bounded staleness, agreement
about which snapshot is current, isolation between tenants"* as things a distributed environment
profile **may** require, and `5a` §12 lists *"a version, a tenant, an authority context"* as scopes
one operation identity may resolve differently across.

**Both are illustrative lists, and `tenant` is ordinary English in them.** It sits beside
`replication`, `bounded staleness` and `authority context`, none of which the family defines either,
and for the same reason: they are examples of what a profile might constrain, not terms the family
requires anything of. `1a` §2 holds that a term not defined in Part I is not a PGC term — and
nothing here uses `tenant` as one.

**The earlier reading, that `6b` makes it load-bearing by naming tenants as an environmental
constraint, was wrong.** `6b` requires that whatever an environment profile constrains be *declared*
as an environmental constraint. That is a requirement about declaration, not about tenants.

### Seven findings dispositioned

Checked against the text rather than accepted as stated. `0z` §3: a finding may end as a declared
change, a narrowed concern, or a finding considered and declined with the reason.

**B — `7b` specifies no demonstration for the *specification* subject class. Carried.** Confirmed:
`7a` §3 names **specification** among seven subject classes, and `7b` refers to subject classes only
by pointing back at `7a` §3. Nothing in `7b` says what a demonstration of a specification looks
like. **This is a new normative section, not a repair to one** — which is why it was not carried
into
`draft-3` and is not carried here. What settles it is authoring that section, and the question it
must answer is what discharges a claim whose subject is a document rather than a running system.

**C — `0z` states MUSTs and carries no invariants. Carried, with its method named.** Confirmed: four
MUST statements, zero invariant identifiers. **This is the shape Change 10 already repaired once**,
when `1a` carried six MUSTs and a conformance clause that nothing could cite. The method is the same
— derive identifiers from the statements already in force, with no wording change and no requirement
that was not already stated. What makes it a decision rather than a formality is that `0z` governs
the family's own construction, so giving it citable requirements makes the family's structure
conformance-checkable against itself.

**D — `4d`'s vocabulary. Narrowed, and its original form closed.** The G0 terminology measurement
settles the concern as stated: `4d` owns eleven terms, four are local to it, and **all four are
cited by its own invariants.** It did not invent vocabulary nothing uses. `5a` and `2c` each carry
five local terms and were never the subject of a finding. **What survives is a different
question** —
whether `4d`'s subject requires that much vocabulary at all — and that is the `8a` §4.7
clause-by-clause re-review, still not undertaken. Carried in that narrowed form.

**E — nothing says when a word must become a term. Declined as an invariant, and its supporting
measurement corrected.** The obvious rule is contradicted by the evidence: 31 terms appear in no
document but the one defining them, and **fifteen of those carry a requirement in that document's
own invariants.** A rule that family vocabulary must span documents would break every one.

**The narrower claim that supported it was wrong.** Six terms were recorded as declared, defined,
and used nowhere afterward. Checking each against its document shows **five are used throughout
under a shortened name** — `construction disposition` as *disposition* ten times, `projection
source` as *source* fifty-nine, `protocol adapter` as *adapter* eighteen, `demonstration coverage`
as *coverage* nine, `profile derivation` as *derivation* three. Only `1a`'s **Promotion** is
genuinely unused, and removing a Part I definition is a revision under CM-7 rather than an editorial
tidy.

**What the measurement actually found is name drift** — the same pattern Change 1 repaired at `2d`
(`kind registry` marked as *registry*) and `3b` (`self-description` marked as *self-describing*).
A term declared in full and used in short is one term with two spellings, not a term nobody needs.

**And it is a stated limitation of the terminology projection**, recorded in
`projections/vocabulary_locality.md`: an occurrence count over the full term cannot distinguish
disuse from abbreviation, and reading it as disuse would have struck five live concepts.

**C-1 — a demonstration capable of failing is required; showing which one fails is not. Carried, and
it is the strongest candidate of the seven.** `7b` CD-4 requires that a demonstration could fail if
the system were non-conforming. It does not require the claimant to identify *which* demonstration
fails when a given guard is removed. NOVA found two guards, correctly implemented, whose removal
broke no test — invisible to a passing suite, to the author, and to a reading of the evidence, and
found only by mutation. **A clarification requiring each claimed normative guard to carry a
documented counterfactual would close it without prescribing tooling.** It is carried rather than
declared because it adds an obligation to every claimant, and that is a change to what conformance
costs.

**C-2 — `3a` §16 does not name the case that distinguishes reading routing from hard-coding it.
Carried.** Confirmed: §16 requires that every step was one the sealed representation contained,
*"reached by declared"* routing. An execution that hard-codes routing which happens to match its
declaration satisfies that sentence. The four cases differ in what they establish — a route
followed,
a route absent, a route retargeted, and **routing that ignores a changed declaration** — and only
the
fourth separates a traversal that reads from one that assumes. NOVA demonstrated exactly this and
had
to be asked for it; nothing in the text asks.

**C-3 — `7a` §10 addresses different profiles, not exclusion. Carried.** Confirmed: §10 says two
systems *under different profiles* are not comparable. A profile that **excludes** a system is a
different case — the system is not under that profile at all, and the sentence does not reach it.
`NPP-E` §12 excludes the reference realization by construction, which is why the comparative gate is
blocked, and the text does not say that an exclusion bars comparison rather than merely barring one
candidate's conformance.

**Five carried, one narrowed and closed in its original form, one declined.** None is repaired here:
four require authoring normative text, and the family's own rule is that a specification edit states
what it changes and what that invalidates before it is made.

### What this revision is waiting for

`draft-3`'s freeze named three tests it had not faced. Findings from any of them are the expected
occasion for changes here, and their absence is itself informative.

- **A claim attempt** — a system built independently of any profile in hand, attempting to claim
one.
- **A second independent realization** — every comparative discharge class in `7a` §7.3 is currently
  unexercised, and RT-12 is stated over exactly that.
- **An authoring trial for `6b` or `6c`** — both instruments so far have been pointed at `6a`.

**A finding is recorded whatever its source, and its source decides nothing** (`0z` §3).
Experience —
from a realization, a reviewer, or a claim attempt — occasions a ruling and is not one. **A finding
declined is recorded here with the reason**, because declining silently invites it again.


### Change 1 — every declared term has a definition, and refinement is exercised for the first time

**Documents:** `1a` §1, §8 (**Step** added), §12, §13 (**CM-8** added), §14; `0z` §2; `2b` §1, §6;
`2d` §3; `2e` §3; `3a` §1, §3; `3b` §1, §2; `3c` §1; `4a` §1, §2; `4c` §1, §6; `5a` §4, §9, §10;
`6a` §3; `6c` §3; `7a` §4.

**Occasioned by** a terminology index derived over the family and checked against `1a` §12 — the
first instrument pointed at the family's own vocabulary rather than at a realization. Its contract
is declared under `0z` §5.2 in `projections/`.

**Twenty-four documents declare the terms they introduce; twelve of those declarations were not
true.** A document would name a term in its declaration sentence and then never define it. The
vocabulary rules were in force the whole time — CM-3 requires a document introducing a term to
define it — and nothing could see that they were being broken, because nothing read the declaration
sentences against the documents that carry them.

**The instrument was wrong before the documents were.** Its first pass reported 124 defects, of
which 111 were its own blindness to conventions the family had used all along: a definition sited in
a section named for the term, a copula sentence, a table row, a definition sharing a line with the
declaration that introduces it. That is recorded here rather than omitted, because a derived index
that is trusted before it is calibrated produces exactly this class of false finding, and the
contract in `projections/terminology_projection_contract.md` now states the conventions it depends on.

**What changes.** Twelve terms, none of which alters an obligation:

- **Seven gained a definition** where their document already declared them: `jurisdiction` (`2e` §3),
  `evaluator` (`7a` §4), `external protocol` and `governed result` and `governed executable target`
  (`5a` §10, §9, §4), `extension point` (`6a` §3), and `kind registry` (`2d` §3). Each is written
  from what its own document already asserts, in the form that document already uses.
- **Four were struck from their declaration.** For two, defining them would have created the overlap
  CM-3 forbids: `3c` no longer introduces `execution agent`, because `1a` §8 defines **Runtime** as
  "the agent that performs execution" and a second name for one concept is the defect CM-3 names;
  `4a` no longer introduces `admissibility determination`, a transparent compound of
  **Admissibility** (`1a` §7) and **determination** (`1b` §4). For the other two, `6c` no longer
  introduces `platform-owned governance` or `domain-owned governance`: the document names the
  distinction in its §3 table and never uses either phrase, and defining them produced two
  definitions nothing read. §3 is unchanged from `draft-3`.
- **`step` moves to `1a` §8.** `1a` §8 defined **Workflow** as "a declared structure of governed
  steps" while `step` itself was owned by `3a` — a Part I definition resting on a Part III term,
  against `1a` §2. `1a` now defines it; `3a` refines it.

**Refinement is exercised for the first time.** CM-2 requires a document needing more of an
inherited concept to refine it and say what it is refining, and no document had ever done so. Five
now do: `3a` §3 over `step`, `3b` §2 over `snapshot`, `2b` §6 over `provenance`, `4c` §6 over
`resolution`, `4a` §2 over `candidate`. Four were already refinements in substance — `3b` §2 adds
five properties to `1a`'s snapshot, `2b` §6 adds the authored/derived/produced vocabulary, `4c` §6
states what resolution must do where an identity is what is resolved, and none of them restated what
the concept *is*. What each document did wrong was *declare* that it introduced the term, which
states the opposite of the relation CM-2 requires. In those four only the declaration changed.

**`4a`'s candidate was the one real duplication.** `4a` §2 opened "A **candidate** is a declaration
that has been produced but not yet admitted", which answers again what `1a` §10 already answers. The
second *is* clause is removed; what construction adds is kept — that the candidate is a declaration,
and that its non-existence holds until a determination admits it.

**Ownership was determined by semantic primacy, not by document order.** The rule applied, and
recorded here because the family does not yet state it: `1a` owns a term when the term is required
to understand several parts of the family and its identity does not depend on one later standard's
mechanism; a subject standard owns a term that exists principally because of that standard's subject
matter. A later document *refines* when it preserves the inherited identity and adds what its domain
requires, and *redefines* — violating CM-2 — when it answers again what the concept is.

Applying that to `candidate` was not obvious from wording. Near-verbatim duplication is evidence of
an accident, not of ownership, so the test was usage breadth: `candidate` appears in ten documents,
and `1b` §4 defines **proposal** as "a candidate change presented to a governed state". A Part I
document using the term to define one of its own settles it — the concept is family-wide, and the
alternative reading, that construction owns it, would leave `1b` resting on a Part IV term. That is
the same defect this change repaired for `step`.

**What it invalidates.** Nothing. No invariant is added, removed, or altered; no obligation changes
scope; no *distinguish from* is drawn or dropped. Every definition states what its document already
relied on, and a realization conforming to `draft-3` conforms to this unchanged.

**The ownership rule becomes CM-8.** It was applied four times in this change and stated nowhere
in the family: `1a` §12 carried the usage rules and CM-2 required refinement, but nothing said how
to decide which document owns a term in the first place. `1a` §12 now states it, §13 carries it as
**CM-8**, §14 adds the matching conformance condition, and `0z` §2's `1a` row reads `CM-1 … CM-8`.

This is the one part of the change that adds a requirement rather than repairing a declaration, and
it is stated as the rule that was already being followed: the family's terms sit where their subject
matter puts them, and `1a` §8 defining **Runtime** while `3c` specifies it is that rule in force
before it was written down. What CM-8 forbids is the contrary reading — that a term belongs to `1a`
because `1a` comes first — which would make the Conceptual Model a warehouse for whatever was
written down earliest.

**What CM-8 invalidates.** No existing definition. The four determinations this change made are the
first application of the rule, and every one of them left the term where the rule puts it. A document
of the family that placed a term wrongly would now be non-conforming under `1a` §14, and none is
known to.

**Also outstanding, smaller.** `2d` §3 labels its table row `**registry**` while the term it
declares is `kind registry`; `3b` marks `**self-describing**` where it declares `self-description`.
The definitions are now sited and the drift is cosmetic, but a family whose terms are load-bearing
should probably not mark them under two spellings.

### Carried under `v0` without a revision — a non-normative amendment to `8a`

**Document:** `8a` §6, one paragraph added.

**What it says.** The realization map carries a second part, which asks of each finding whether it is
evidence that a normative document underdetermines something, or evidence that one realization erred
inside a space a document already determines. Only the first kind bears on the annex. An entry that
cannot be stated without describing what one realization built is that realization's answer, not a
problem with the family, and is not stated there.

**Why this is not a revision.** `8a` is non-normative by its own first line: nothing in it is
required, nothing in it relaxes anything that is, and an implementation satisfying the normative
documents conforms whether or not it follows any of it. The paragraph adds no obligation, removes
none, and changes no conformance condition. `4e` §9 holds that a revision is **declared** rather than
inferred from a number or a date, so a revision is not occasioned by a file changing — it is
occasioned by something a claim could be made against changing. Nothing here is.

**What this means for the deposit.** The archived `v0` and this repository therefore differ by
exactly this paragraph, and both are `v0`. That is recorded rather than left to be discovered: a
reader who diffs the two finds a difference, and this is where they learn what it is and why the
identity did not move. A claim naming `v0` is a claim against the normative documents, and those are
byte-identical in both.

### Carried under `v0` — Part I restated for clarity, no change in meaning

**Documents:** `1a`, `1b`, `1c`, every section. Part 0 was restated the same way earlier, and needs no
entry: it is non-normative.

**What changes.** The wording only. The three documents now follow the repository's writing rules.
Sentences are active, name their actor, and carry one idea each. Double negatives are restated
positively. Long sentences are split, and parallel items become lists.

**What does not change.**

- **No requirement changes.** Each of CM-1 … CM-8, SM-1 … SM-12 (with SM-5a, SM-7a, SM-7b) and
  AI-1 … AI-17 was compared old against new. Each keeps its identifier, its bound party and its
  force. Where one sentence became two, every MUST and MUST NOT carried across.
- **No term changes.** Every definition in `1a` §4–§11 keeps its meaning and its defining site. The
  formal definitions of *software governance*, *platform* and *determinism* keep their wording.
- **No relation, model rule or conformance condition changes.** The edit adds no uppercase keyword
  where the text had none.

**What it invalidates.** Nothing. A realization or document that conformed to Part I before this edit
conforms after it. The derived projections were regenerated: the requirement index changes only in
sentence breaks, and the vocabulary check reports the same 0 defects and 43 warnings.

**What this means for the deposit.** The note above says the normative documents of the archived `v0`
and this repository are byte-identical. After this edit, that holds for every normative document
except `1a`, `1b` and `1c`. Those three differ in wording and agree in every obligation. A claim
naming `v0` stands against either text.

### Carried under `v0` — Part II restated for clarity, no change in meaning

**Documents:** `2a`, `2b`, `2c`, `2d`, `2e`, `2f`, every section.

**What changes.** The wording only, under the same rules as the Part I restatement above. Three
cross-references that named a document by file identifier now name it by title, as the family's
editorial rule requires: `2c` §7.1 cites the Governance Semantic Ontology and the Kind Vocabulary,
`2d` §5.1 cites the Machine Block Standard and the Normative Platform Profile, and `2f` §6.1 cites the
Execution Model. Each points at the same section as before.

**What does not change.**

- **No requirement changes.** Each of GS-1 … GS-9, GO-1 … GO-12, MB-1 … MB-15, KV-1 … KV-10,
  CA-1 … CA-12 and EN-1 … EN-14 was compared old against new. Each keeps its identifier, its bound
  party and its force. The count of MUST, MUST NOT, SHOULD and MAY in each document is unchanged.
- **No term changes.** Every term these documents introduce or refine keeps its meaning and its
  defining site. The derived terminology index lists the same terms.
- **No category, modality, closure rule or conformance condition changes.**

**What it invalidates.** Nothing. A realization or document that conformed to Part II before this
edit conforms after it. The requirement index changes only in sentence breaks, and the vocabulary
check reports the same 0 defects and 43 warnings.

**What this means for the deposit.** The normative documents of the archived `v0` and this
repository now differ in wording in Parts I and II. They agree in every obligation. A claim naming
`v0` stands against either text.

### Carried under `v0` — Part III restated for clarity, no change in meaning

**Documents:** `3a`, `3b`, `3c`, `3d`, `3e`, every section.

**What changes.** The wording only, under the same rules as the Part I restatement above. Five
cross-references that named a document by file identifier or abbreviation now name it by title:
`3a` §4.4 cites Enforcement & Refusal, `3c` §7.1 cites Governance Closure & Authority, `3d` §3.2
cites the Execution Model, and `3e` §3 and §3.1 cite the Semantic Model and the Normative Platform
Profile. Each points at the same section as before.

**What does not change.**

- **No requirement changes.** Each of EX-1 … EX-16, SN-1 … SN-14, RT-1 … RT-13, CP-1 … CP-11 and
  EV-1 … EV-17 was compared old against new. Each keeps its identifier, its bound party and its
  force. The count of MUST, MUST NOT, SHOULD and MAY in each document is unchanged.
- **No term changes.** Every term these documents introduce or refine keeps its meaning and its
  defining site. The derived terminology index lists the same terms.
- **No acceptance condition, routing rule, effect disposition, evidence content rule or conformance
  condition changes.**

**What it invalidates.** Nothing. A realization or document that conformed to Part III before this
edit conforms after it. The requirement index changes only in sentence breaks, and the vocabulary
check reports the same 0 defects and 43 warnings.

**What this means for the deposit.** The normative documents of the archived `v0` and this
repository now differ in wording in Parts I, II and III. They agree in every obligation. A claim
naming `v0` stands against either text.

### Carried under `v0` — Part IV restated for clarity, no change in meaning

**Documents:** `4a`, `4b`, `4c`, `4d`, `4e`, every section.

**What changes.** The wording only, under the same rules as the Part I restatement above. Every
cross-reference that named a document by file identifier now names it by title: `4d` §5 and §5.1
cite the Machine Block Standard and Enforcement & Refusal, `4d` §16 and `4e` §10 cite the Normative
Platform Profile, and `4e` §2, §8, §9 and §10 cite the Conceptual Model, the Kind Vocabulary, the
Governance Semantic Ontology, the Normative Platform Profile, the Governance Standard, the Projection
Standard, Evidence, Attestation & Provenance, and the Document Set. Each points at the same section
as before. Three section pointers in `4d` that predate this edit pointed one section off, and now
point where they meant: §4 cites §10 for projected phases and §11 for the baseline, and §11.3 cites
§12 for the first transformation.

**What does not change.**

- **No requirement changes.** Each of GC-1 … GC-14, PJ-1 … PJ-12, ID-1 … ID-15, TR-1 … TR-25 (with
  TR-3a, TR-5a, TR-15a) and SU-1 … SU-11 was compared old against new. Each keeps its identifier, its
  bound party and its force. The count of MUST, MUST NOT, SHOULD and MAY in each document is
  unchanged, except in `4a` §5. There one sentence that carried two prohibitions under one MUST NOT
  now states each under its own. The prohibitions and their force are the same.
- **No term changes.** Every term these documents introduce or refine keeps its meaning. The derived
  terminology index lists the same terms.
- **No obligation of construction, faithfulness rule, resolution rule, transformation rule or
  conformance condition changes.**

**What it invalidates.** Nothing. A realization or document that conformed to Part IV before this
edit conforms after it. The requirement index changes only in sentence breaks. The vocabulary check
reports 0 defects and 40 warnings, down from 43: in `4d`, *dossier*, *check kind* and *verdict* are
now introduced by sentences that say what each is, so their sites read as definitions. Their meaning
is unchanged.

**What this means for the deposit.** The normative documents of the archived `v0` and this
repository now differ in wording in Parts I to IV. They agree in every obligation. A claim naming
`v0` stands against either text.

### Carried under `v0` — Part V restated for clarity, no change in meaning

**Documents:** `5a`, `5b`, every section.

**What changes.** The wording only, under the same rules as the Part I restatement above. Every
cross-reference that named a document by file identifier now names it by title: `5a` §13 and §14
cite Governed Transformation and Governed Inspection, and `5b` §1, §2.1, §3.2, §6, §7, §11, §13 and
§14 cite Governed Transformation, the Projection Standard, the Governed Interaction Boundary, the
Semantic Model, Governance Closure & Authority, the Normative Platform Profile, and Enforcement &
Refusal. Each points at the same section as before.

**What does not change.**

- **No requirement changes.** Each of IB-1 … IB-15 and IN-1 … IN-16 was compared old against new.
  Each keeps its identifier, its bound party and its force. The count of MUST, MUST NOT, SHOULD and
  MAY in each document is unchanged.
- **No term changes.** Every term these documents introduce keeps its meaning and its defining site.
  The derived terminology index lists the same terms.
- **No boundary rule, read-surface rule or conformance condition changes.**

**What it invalidates.** Nothing. A realization or document that conformed to Part V before this
edit conforms after it. The requirement index changes only in sentence breaks, and the vocabulary
check reports the same 0 defects and 40 warnings.

**What this means for the deposit.** The normative documents of the archived `v0` and this
repository now differ in wording in Parts I to V. They agree in every obligation. A claim naming
`v0` stands against either text.

### Carried under `v0` — Part VI restated for clarity, no change in meaning

**Documents:** `6a`, `6b`, `6c`, every section.

**What changes.** The wording only, under the same rules as the Part I restatement above. Every
cross-reference that named a document by file identifier or abbreviation now names it by title. In
`6a` these are §4, §7 and §8. In `6b` they are §1, §4, §6, §7, §8.2, §10 and §12. In `6c` they are
§2, §4, §5, §7, §8, §9 and §10. Each points at the same section as before.

**What does not change.**

- **No requirement changes.** Each of NP-1 … NP-12, EE-1 … EE-8 and DP-1 … DP-11 was compared old
  against new. Each keeps its identifier, its bound party and its force. The count of MUST, MUST NOT,
  SHOULD and MAY in each document is unchanged.
- **No term changes.** Every term these documents introduce keeps its meaning and its defining site.
  The derived terminology index lists the same terms.
- **No narrowing rule, deferred decision, environment rule, domain rule or conformance condition
  changes.**

**What it invalidates.** Nothing. A profile, realization or document that conformed to Part VI before
this edit conforms after it. The requirement index changes only in sentence breaks, and the
vocabulary check reports the same 0 defects and 40 warnings.

**What this means for the deposit.** The normative documents of the archived `v0` and this
repository now differ in wording in Parts I to VI. They agree in every obligation. A claim naming
`v0` stands against either text.

### Carried under `v0` — Part VII restated for clarity, no change in meaning

**Documents:** `7a`, `7b`, every section.

**What changes.** The wording only, under the same rules as the Part I restatement above. Every
cross-reference that named a document by file identifier now names it by title, including the
division diagram in `7a` §1. Each points at the same section as before.

**What does not change.**

- **No requirement changes.** Each of CF-1 … CF-14 and CD-1 … CD-17 was compared old against new.
  Each keeps its identifier, its bound party and its force. The count of MUST, MUST NOT, SHOULD and
  MAY in each document is unchanged.
- **No term changes.** Every term these documents introduce keeps its meaning and its defining site.
  The derived terminology index lists the same terms.
- **No subject class, discharge class, demonstration rule or conformance condition changes.**

**What it invalidates.** Nothing. A claim, demonstration set or document that conformed to Part VII
before this edit conforms after it. The requirement index changes only in sentence breaks.

**What this means for the deposit.** With this entry the restatement covers every normative part.
The normative documents of the archived `v0` and this repository differ in wording throughout, and
agree in every obligation. A claim naming `v0` stands against either text. `v1` Change 1, at the
top of this record, is not part of this restatement and is not carried under `v0`.

### Carried under `v0` without a revision — `8a` restated for clarity

**Document:** `8a`, every section.

**What it is.** The same wording restatement, applied to the implementation guidance annex. Five
cross-references that named a document by file identifier now name it by title. The quotation of
Governed Construction in §4.2 now matches that document's restated wording.

**Why this is not a revision.** `8a` is non-normative, as the earlier `8a` amendment above records.
Its restatement changes no obligation, because it carries none. `8b` was restated with Part 0. It
takes four small wording edits here, and is non-normative for the same reason.

---

## `draft-3` supersedes `draft-2`

**Predecessor:** `draft-2` — twenty-six documents, seven declared changes, frozen.

**Occasioned by** the family's own need, not by a realization. `draft-2` closed with a machine-
readable rendering of its requirements demonstrably producible — 315 requirements across 24
documents, mechanically extracted and verified — and with no rule in the family governing such a
rendering. **A family that specifies how derived representations behave, and then derives one of
itself under no rule, has placed its own derivation outside the standard it is asserting.**

**This does not reopen `draft-2`.** The freeze holds: `draft-2`'s text is closed to change in
response to the realization, and it has not changed. A revision is how this family moves (`4e` §9),
and it moves by supersession rather than by amendment — which is the same rule it applies to
everything else.

### Change 1 — a projection of this family is governed by the Projection Standard

**Document:** `0z` Document Set. **Section:** §5.2, added.

`0z` §1 already applies the family to itself twice: *"Part VII applies to all of the above, and to
itself,"* and Supersession *"governs how any governed thing is replaced — including the documents of
this family."* **Nothing subjected a derivation from these documents to `4b`.**

The consequence was reachable: a machine-readable index of the requirements is a projection in every
substantive sense — derived, lossy, deterministic, produced for a declared use — and **PJ-3 requires
every projection to be governed by a projection contract.** The family would have shipped a
projection of itself that its own PJ-3 refuses.

**What changes.** §5.2 states that a machine-readable rendering of this family is a projection in the
Projection Standard's sense and is governed by it: the documents are the source and govern where the
two disagree (PJ-7); a contract is required stating source, selection and derivation (PJ-3); the
projection is regenerable and never edited (PJ-9, PJ-8); and carrying less than the whole is faithful
where the contract says so (`4b` §4.1). A projection carries no authority of its own (PJ-11).

**What it does not require.** That any such projection exist. Where one does, it is governed as
above.

**What it invalidates.** No conformance claim — none has been discharged against `draft-2` or
`draft-3`. No normative requirement of any other document is added, relaxed or removed. The
requirement identifiers, their text and their references are untouched, so **a projection of
`draft-2` remains a projection of `draft-2`**: this revision governs how such a thing is made, and
changes nothing it would carry.

**The contract itself is not part of the family.** It is declared in
`projections/requirement_projection_contract.md`, outside the family, because a contract governing a
derivation from the family is not a document of it (`0z` §2).

---

### Change 2 — clause 4 bounds the result in both directions

**Document:** `1b` Semantic Model. **Invariant:** SM-7a added. **Section:** §8.

§8 clause 4 defined a governed transition as one where *"the resulting state is what that
determination permits, **and nothing more**."* The upper bound was explicit and the lower bound was
left to reading.

**The asymmetry is visible elsewhere in the family.** That a *refused* proposal must not partly
proceed is stated three times — SM-7, `2f` EN-10, and `2f` §7's *"no reduced form, no best-effort."*
That an *admitted* transition must not come to rest partly applied was stated nowhere, and was not
delegated either: `6b` §8.3's list of what a distributed environment profile may legitimately require
covers replication, reachability, staleness, snapshot agreement and tenant isolation, and does not
reach the durability of an applied transition.

**Occasioned by the family's own scope claim, not by the realization.** In a single-process
realization over one in-memory store, an admitted transition either completes or the process is gone;
partial application is unreachable. The family claims placement-neutrality, and in any placement with
a network write or a crash between two effects, partial application is the routine failure — and the
one distributed condition `6b` §8's table does not answer, being neither *unable to determine* nor
*determined and refused*, but determined, admitted, and incompletely applied.

**What changes.** §8 states that clause 4 bounds the result in both directions, and that a
realization able to apply a transition partly MUST determine what state results — by preventing the
partial application, by completing it, or by reducing it to a state some determination permits.
SM-7a carries it. **Which of the three, and by what mechanism — transactions, journalling,
compensation, idempotent replay — is not specified.**

**Blast radius, determined rather than discovered** (SU-9). `6b` §8.1's table argues that
distribution's characteristic failures already have determinations, and listed four. **Partial
application is the fifth and is the canonical distributed failure**; it now has a determination, so
the table gains a row citing SM-7a. That is the whole reach: `2f` §7 and `1c` AI-8 cite SM-7, which
is unchanged and remains about refusal, and `1c` requires no new invariant — SM-5a set the precedent
in `draft-2` that a sub-invariant needs no architectural counterpart.

**What it invalidates.** No conformance claim; none has been discharged against `draft-2` or
`draft-3`. SM-7 is unchanged and remains about refusal. **The realization needs no change**: it
cannot apply a transition partly, so it satisfies SM-7a by construction — which is exactly why the
gap was invisible.

### Change 3 — a closure is established for the state the transition applies to

**Document:** `1b` Semantic Model. **Invariant:** SM-7b added. **Section:** §8.

§8 clause 1 requires that *"a closure `C` was established for `(S, π)`"* — a determination is over a
**specific** state. It follows that a determination made against one state and applied to another
satisfies clause 1 for neither, and that where two proposals are determined against the same state
and both applied, at most one is a governed transition.

**The family already covered this, by derivation.** The change states it, for the same reason `6b` §8
exists: the answer is in the family, and stating it saves every implementer the same rediscovery. It
is the derivation a sequential realization never has to make, and the first one any concurrent
placement forces — arriving as a question about governance rather than about locking.

**What changes.** §8 states the binding and its consequence for two concurrent determinations. SM-7b
carries it.

**What it invalidates.** Nothing. No requirement is added in substance — clause 1 already entailed
it. **This is a clarity revision**, and it is recorded as a revision rather than as an editorial note
because `0z` §4 holds that terminology and meaning are load-bearing, and a reader who missed the
entailment was not reading carelessly.

### Change 4 — a profile does not decide an item by deferring it to what claims it

**Document:** `6a` Normative Platform Profile. **Sections:** §7, §12, §13.

**Occasioned by** an independent author, given the family and nothing else, who filled three of §7's
boxes with "the system declares its kind vocabulary," "its contracts declare their outcomes," "the
system declares its namespaces" — and believed the items decided. Each restates KV-1, CP-2 and ID-1.
Under such a profile two systems agreeing on nothing both conform.

**Nothing in `6a` forbade it.** §7's sentence — *"A profile that leaves one undecided yields systems
that cannot be checked on it"* — is descriptive, and NP-8 required that an item be decided without
saying whose decision it must be. The gap is §6's, arriving by a different door: the party the
profile constrains becomes the party that fixes the constraint, while NP-7 is untouched because the
profile's text is external.

**What changes.** §7 adds *"A decision MUST be the profile's own"* and what re-delegation looks like;
NP-12 carries it; §13 says *decides what its claims require rather than re-deferring it*.

**What it invalidates.** Any profile whose §7 decisions restate a family requirement. Nothing else —
no system's conformance to the family turns on this, only a profile's own conformance.

### Change 5 — the subject of a read is named

**Document:** `5b` Governed Inspection. **Sections:** §1, §3.1, §11, IN-12.

**Occasioned by** the same author, who needed a term for whom a read surface is open to, found none,
and invented "governed party" — a term the family does not contain.

`5b` used **caller** in a normative invariant (IN-8, *"MUST NOT delegate its derivation to the
caller"*) and in §8's heading without introducing it, and **party** at §1, §3.1 and §11 for what may
or may not be the same thing. §11 — *"does not establish that a given party may reach it"* — is the
sentence a profile deciding read-surface openness must act on, and its subject was unglossed. `3e`
introduces **attesting party**, not *party*.

**What changes.** §1 introduces **caller** and defines it as the party that issues a read operation.
§3.1 and §11 use it. IN-12 names it: governance applicable to the read *and to its caller*.

**What it invalidates.** Nothing. No obligation moves; the subject an existing obligation already had
is now nameable. A profile deciding read-surface openness now has a term to decide it over.

### Change 6 — a system instance is bounded by the snapshot it accepted

**Document:** `7a` Conformance Model. **Section:** §3.1.

**Occasioned by** the same author's profile, which parameterized evidence retention over "the
lifetime of the system instance." §3.1 defined a system instance — *"a governed system, composed
under a named profile, running"* — and said nothing about when one begins or ends. An obligation
anchored to an unbounded period cannot be breached, so the profile's retention decision was
undecidable while appearing decided.

**What changes.** §3.1 states the bound: acceptance (RT-3) to the next acceptance or to stopping. Two
snapshots are two instances; idleness does not end one. A first drafting had an instance end when the
system *"ceases to execute"* — which ends an instance between every two workflow runs and would have
made the retention period nearly nothing. Acceptance is the right boundary because it is the event
the family already governs.

**What it invalidates.** No claim already discharged — every such claim was about a period the
claimant named. It fixes what a profile may anchor to.

### Change 7 — four consequences of Changes 4–6, and one correction to Change 5

**Documents:** `5b` §1, IN-12; `6a` §5, §7; `7a` §3.1.

**Occasioned by** a review of the family by the same independent author, after Changes 4–6. Ten
observations were offered; five are carried, five are not, and the reasons for both are worth
recording because the pattern in what was declined is itself a finding about how the family is read.

**Correction to Change 5.** IN-12 was amended to read *"the governance applicable to it and to its
caller."* That was wrong and is reverted. Governance applies to governed subjects (`2e`); a caller is
not one, and the amendment asserted a relation between governance and an actor that this family does
not have. §1's gloss now says so directly — **a caller is identified, not governed** — which is what
the amendment was reaching for and states it where it belongs. The invariant returns to its
`draft-2` wording.

**Carried:**

- **`5b` §1.** The gloss states that being a caller confers nothing and requires nothing, and that
  there is no governed and ungoverned kind of caller. This is what forecloses the invented term the
  trial produced; the bare definition alone did not.
- **`6a` §7.** *"The test for whether an item is decided is whether two systems that disagree on it
  could both claim the profile."* NP-12 names the re-delegation failure; this states the criterion
  that catches its variants.
- **`6a` §7.** A profile MUST NOT support a claim no system under it could discharge. Which class
  establishes an obligation is the evaluator's question; whether a system under the profile can be
  subjected to that class is the profile's, and nothing said so.
- **`6a` §5.** An additional obligation must add something. One that restates a family requirement or
  the profile's own selection cannot be breached by anything that has not already breached what it
  restates, and under §9 every later adjustment to it costs a profile identity.
- **`7a` §3.1.** Which subject classes a system contains is a fact about the system, established at
  claim time. A profile enumerating classes states a floor. This settles what the trial got wrong in
  both directions — the profile under-enumerated, and the evaluation treated the enumeration as
  though the profile should have been exhaustive.

**Not carried, and why.** Five observations asked for guidance, examples, decision heuristics, or a
restatement of cited invariants inside the citing text. **The annex is where guidance lives** (`8a`),
and none of the five was addressed to it. Two further reasons apply:

- **Restating an invariant where it is cited** creates two statements of one requirement, which drift.
  The consolidated reference the observation asks for already exists and is governed — Change 1 of
  this revision put the family's requirement projection under `4b`.
- **Retention periods, sufficiency criteria, and the platform/domain line** are decisions the family
  delegates on purpose. Supplying "guidance" on them is the family deciding them quietly, which is
  what `6a` §1 says the deferral exists to prevent.

**What it invalidates.** IN-12 as published in Change 5 — a wording that stood for one revision cycle
and against which nothing was claimed. Nothing else.

### Change 8 — the `4d` re-review, and one invariant that had no document behind it

**Document:** `4d` Governed Transformation. **Sections:** §4, §13, §14, TR-20, TR-23.

**Occasioned by** the finding left outstanding against `draft-2`: *"`4d` remains the document with the
most vocabulary of its own and the largest invariant set, and a clause-by-clause re-review against
`8a` §4.7 is still what would settle it."* This is that review. It is carried in `draft-3` rather
than deferred again, because the changes it produced are small and a finding recorded as outstanding
across two revisions is a finding nobody intends to close.

**The test applied** is `8a` §4.7: a place where the document describes a mechanism while believing
it describes a meaning, such that an alternative model satisfying every semantic requirement is
nonetheless excluded.

**TR-23 had no document behind it.** *"A refusal the business declares MUST be discharged by the
design, the discharge MUST be stated, and it MUST be checked against what it does"* — the invariant
cited §14, and §14 said nothing of the kind. The requirement appeared nowhere in the document's body,
in any revision. **This is worse than over-specification: an invariant that derives from no stated
text is a requirement the family asserts without having said it**, and `0z` §3's derivation rule has
nothing to check it against. It was also being conformed to — the realization map records TR-23 as
*Demonstrated*, against text that did not exist.

The requirement is right and is kept; what was missing was its derivation. §14 now states it, as
§9.2's fabrication check applied to refusals: a design that declares a discharge has stated
something, and whether the artifacts it fixes actually refuse is the different question that is the
discharge. TR-23's wording is unchanged.

**Two over-specifications, both linearity where dependency was meant:**

- **§4** said a transformation is *"an ordered sequence of phases"* producing *"one dossier document"*
  each, while §1 of the same document says *"Nothing here requires a particular pipeline, tooling, or
  number of steps."* A transformation whose phases form a dependency graph with independent branches
  satisfies every requirement §4 goes on to state and was excluded by its opening sentence. §4 now
  says the order is a dependency order and not necessarily a line, and defines **dossier** as what
  the phases emit together with what was determined at each, rather than as one document per phase.
- **TR-20** required the realization order be *total*. Coverage and dependency-respect are what the
  section argues for; totality additionally orders artifacts that depend on each other not at all,
  which excludes a realizer that works independent artifacts concurrently and drops nothing. TR-20
  now requires gapless coverage and dependency-respect, and says the rest is unspecified.

**Considered and not carried.** TR-2 and TR-4 presume that governed content is grouped into
per-phase register documents, which excludes a model recording each decision as a separately
identified declaration. The requirement underneath — that governed content be field-addressable and
that a finding name a location — does not need the grouping. It is not carried because `draft-2`
Change 6 settled a finding's location as register, entry and field one revision ago, and reopening
it on review rather than on a claim would be revising a decision that has not yet been tested.
**Recorded as outstanding against `draft-3`.**

**What it invalidates.** Nothing discharged. TR-23's subject is unchanged, so no claim against it
moves; what changes is that the invariant can now be derived. A realization whose phases are a line
and whose realization order is total conforms exactly as before — both changes widen what conforms,
which is permitted of the family and would not have been permitted of a profile (`6a` §3.1).

### Change 9 — the document map states two invariant ranges the documents do not have

**Document:** `0z` Document Set. **Section:** §2.

**Occasioned by** a reader's question about `1a`'s scope, which prompted a mechanical check of every
invariant range in the map against the document it describes. Two disagreed:

- **`6a`** was listed as `NP-1 … NP-11`. Change 4 of this revision added NP-12 and did not update the
  map — a defect introduced by this revision and closed within it.
- **`4e` Supersession** was listed as carrying no invariants. It carries **SU-1 … SU-10**, and has
  since `draft-1`; `draft-2`'s own change record cites SU-5, SU-9 and SU-10 by identity. The map has
  understated the document for two revisions.

The second is the one worth noting. §2 opens by saying a file identifier is an address and that
**invariant identifiers carry their document's prefix** — so a map that omits a document's
invariants entirely says that document imposes nothing, about the document that governs how
everything in this family is replaced.

**What changes.** Two rows of §2. No normative text.

**What it invalidates.** Nothing. Every SU invariant was in force throughout; the map was wrong about
what the family contains, not the family.

### Change 10 — the Conceptual Model's requirements become citable

**Documents:** `1a` §1, §13 (new), §14; `0z` §2.

**Occasioned by** a reader noticing that `1a` carries no invariant identifiers, and asking whether
that made it non-normative. It did not — and that was the problem.

**`1a` stated requirements nothing could name.** §12 carries six MUST/MUST NOT rules over documents
of this family — use the terms as defined, do not redefine, do not overlap, preserve every
*distinguish from*, a profile alters no meaning, altering a definition is a revision — and §13 stated
a conformance test. None of it carried an identifier. **A finding that a document redefined a term
had nothing to cite**, in a family where every other requirement is named and where `0z` §2 asserts
that invariant identifiers carry their document's prefix.

**The layering does not excuse it.** `0z` §3 places `1a` at the concept layer, where requirements are
expected downstream. But §12's rules are not concept-layer content — they are requirements on
documents, and §14 is a conformance clause. Nothing in the derivation rule reaches them.

**What changes.** §13 states **CM-1 … CM-7**, derived from §3 and §12 with no wording change to
either and no requirement that was not already stated. The former §13 becomes §14; nothing in the
family referenced it. §1 names the invariants alongside the usage rules. `0z` §2's `1a` row now reads
`CM-1 … CM-7` rather than `—`.

**What it invalidates.** Nothing. Every rule was in force and unchanged; what changes is that a
document violating one can now be told which one.

**Recorded as outstanding.** `7a` §3 names **specification** as a conformance subject class evaluated
by the Conceptual Model and the Semantic Model, and `7b` — the document that specifies demonstrations
— **does not mention that subject class at all.** Half the class was already citable (`1b` carries
SM-1 … SM-12) and is now wholly so, but no demonstration is specified for any of it. That is a new
section in a normative document rather than a bookkeeping fix, and it is not carried here.

**Also outstanding, smaller.** `0z` itself states three MUSTs — including the derivation rule — and
carries no invariants. Whether a document governing the family's own construction should carry them
is a different question from whether `1a` should, and is left open.

### Change 11 — inspection is reached independently of the interaction boundary

**Documents:** `5b` Governed Inspection (§2.1 added, IN-15, IN-16); `5a` Governed Interaction
Boundary (§14); `6a` Normative Platform Profile (§7).

**Occasioned by** a second independent author, given the family and nothing else, writing a profile
whose scope excluded the interaction boundary and required inspection. They produced a universally
open read surface for a system nothing outside it can reach, and did not notice — because nothing in
the family says whether inspection is reached through the interaction boundary or independently of
it.

`5b` §2 already said inspection is *"a governed boundary of the same standing as the interaction
boundary,"* which settles standing and not reachability. `5a` §14 disclaims *"any external protocol,
or how one is spoken"* for its own boundary and says nothing about the other. A profile selecting no
interaction boundary therefore could not tell whether it had removed one boundary or two.

**What changes.** `5b` §2.1 states that the two boundaries are reached independently, that a read
operation is not an operation identity at the interaction boundary, that selecting no interaction
boundary leaves the read surface required, and that a profile making that selection MUST state how
its read surface is reached. IN-15 and IN-16 carry it. `5a` §14 records the same from its side. `6a`
§7 adds the deferred item and a third emphasis bullet on the reachability of what a selection leaves
standing.

**What it invalidates.** Any profile that selects no interaction boundary and does not say how its
read surface is reached. No system's family conformance turns on it; a realization that already
reaches inspection independently is unaffected.

### Change 12 — read-surface openness is a policy, and does not dispense with the determination

**Documents:** `5b` Governed Inspection (§11); `6a` Normative Platform Profile (§7).

**Occasioned by** the same author, who wrote that *"any caller may issue any declared read
operation"* and then hedged it — *"subject only to the family refusal rules"* — because `6a` §7
delegates read-surface openness to the profile while `5b` §11 makes every read a determination under
governance. The hedge was the author reconciling two documents the family had not reconciled.

**What changes.** `5b` §11 adds the split: the profile fixes the **policy** — which callers are
admitted to which declared read operations, up to and including all callers to all of them — and the
system's governance still makes the **determination**, per read, with evidence. A profile MAY fix
the first completely and MUST NOT dispense with the second; reading the open policy as permission to
answer without determining is widening that appeared to parameterize (NP-11). `6a` §7's read-openness
bullet carries the same distinction.

**What it invalidates.** No obligation moves. A profile that declared an open read surface is not
thereby non-conforming; a realization that took an open policy as licence to answer undetermined
reads was already in breach of IN-12 and is now visibly so.

### Change 13 — a closed vocabulary states what each kind may omit

**Documents:** `2d` Kind Vocabulary (§5.1 added, KV-10, §11); `6a` Normative Platform Profile (§13).

**Occasioned by** the same author, whose profile closed a kind vocabulary at ten kinds and gave, for
each, its name, its primary category, and what it declares — and not whether a governance assertion
is required for its admission. `6a` §13 already names this exact failure: *"A profile that admits a
small kind vocabulary while permitting one of those kinds to omit a governance assertion has narrowed
in the visible dimension and widened in the one that matters."*

**It was named and not checkable.** MB-10 requires each kind to declare the disposition; nothing
required a vocabulary to state it, so a vocabulary could be complete by KV-1 … KV-9 and silent on the
dimension `6a` §13 warns about. A warning in a conformance section is not an invariant.

**What changes.** `2d` §5.1 states that closure answers *which kinds may be used* and must also
answer *what each may omit*; KV-10 requires the vocabulary to state each admitted kind's
governance-assertion disposition; §11 adds it to what a conforming vocabulary carries. `6a` §13
points at KV-10 as the checkable form of the failure it describes.

**What it invalidates.** Any declared vocabulary that does not state the disposition — a declaration
defect, repaired by declaring it. No kind's semantics change and no artifact's admission changes.

### Change 14 — the line between a governed artifact and a declaration element

**Documents:** `2c` Machine Block (§7.1 added, MB-15); `4d` Governed Transformation (§5).

**Occasioned by** the same author, who closed a kind vocabulary admitting no kind for a
transformation rule, a register, a snapshot, or a genesis proposal, while supporting claims over
`TR-*`, `SN-*` and `GC-*` — and had no way to tell whether that was a hole. KV-9 requires no
particular kind; `4d` §1 says artifact kinds *"are free to vary"*; `4d` §5 calls a rule *"declared
data."* **Nothing said what makes something an artifact requiring a kind rather than a declaration
element inside one.**

The consequence runs both ways: a system may fragment one artifact into many kinds, or hide many
artifacts inside one, and the family gave no test to distinguish them.

**What changes.** `2c` §7.1 gives the test — **admission, not size or structure**: an element is an
artifact when it is determined in its own right, identified independently, referenced from outside a
container, and separately supersedable; anything else is a declaration element, governed by the
artifact carrying it and requiring no kind. MB-15 carries it. `4d` §5 applies it to registers, rules
and check kinds, and separates **check kind** from artifact kind explicitly, the two never appearing
in one registry.

**What it invalidates.** Any vocabulary admitting kinds for declaration elements, and any system
carrying separately-admitted elements without kinds. Both are declaration defects. The test is new
text for a question the family answered by silence, so a realization may find itself on either side
of it.

### Change 15 — an outcome named for refusal is not a refusal

**Documents:** `3a` Execution Model (§4.4 added, EX-16); `2f` Enforcement & Refusal (§6.1, EN-14);
`3d` Capability Standard (§3.2).

**Occasioned by** the same author, whose profile selected `completed | constrained | refused |
failed` as the outcome vocabulary for every capability contract. Outcomes are the only thing
traversal routes on (EX-2); EN-8 requires a refusal to establish **that nothing proceeded**. An
outcome named `refused` is routed on, and routing is proceeding.

**The family reserved nothing and said nothing.** Outcome names are a profile's or a contract's to
choose, and both `2f` and `3a` used *refusal* in their own senses without stating that the word does
not carry the semantics between them. A checking party reading evidence of a routed `refused`
outcome could not tell whether a determination had occurred.

**What changes.** `3a` §4.4 separates the two in a table and states that no evidence of the one is
evidence of the other; EX-16 carries it. `2f` §6.1 adds the converse — nothing becomes a refusal by
being called one, and a refusal MUST NOT be delivered as a value that is acted on — carried by EN-14.
`3d` §3.2 points a contract author at the distinction.

**What it invalidates.** No outcome name is forbidden and no vocabulary must change. What is
invalidated is any realization or evidence record in which a routed outcome stood in for a
determination.

### Change 16 — genesis is in scope wherever a first snapshot is

**Documents:** `6a` Normative Platform Profile (§7); `7b` Conformance Test Specification (§9).

**Occasioned by** the same author, whose profile scoped itself to *"one accepted snapshot"* — a
system constituted rather than inherited — and whose discharge table cited `7b` §8 and no `SM-*`
subject at all. Genesis was in scope and unaddressed.

`6a` §1 already says the claimed profile is *"the only thing constraining a system that has no
predecessor,"* and `7b` §9 already specifies the two genesis demonstrations. **Neither said that a
profile constituting systems thereby supports a claim about genesis**, so §7's deferral list — the
list a profile author works through — never raised it.

**What changes.** `6a` §7 adds the deferred item, and states that such a profile supports a genesis
claim whether it says so or not. `7b` §9 records the same from its side, and bounds it: what the
profile decides is **what its fixtures are**, not which discharge class applies, which remains the
evaluator's question (CF-8).

**What it invalidates.** Any profile constituting systems and supporting no genesis claim. It does
not invalidate a genesis that occurred — the demonstrations were already specified and already
required.

### Change 17 — bookkeeping for Changes 11–16

**Document:** `0z` Document Set. **Section:** §2.

The invariant ranges of `2c`, `2d`, `2f`, `3a` and `5b` are extended to MB-15, KV-10, EN-14, EX-16
and IN-16. No invariant was renumbered and none was removed; every identifier existing before this
revision means what it meant.

### Change 18 — a snapshot's whole-integrity value does not cover itself

**Document:** `3b` Snapshot. **Section:** §6, SN-14.

**Occasioned by** an external reviewer. §6 requires the self-description to carry integrity *"over
each constituent, and over the whole,"* and requires the self-description to be a constituent. **The
value over the whole therefore covers itself**, and a value computed over a set containing that value
has no determinate result. Two realizations resolving the circularity differently — excluding the
field, zeroing it, hashing a placeholder — produce incompatible snapshots that both appear to
conform.

**What changes.** §6 requires the covered set to be canonically determined, declared, and not to
contain the value; SN-14 carries it. The mechanism stays unspecified (§10): which function, which
serialization, which ordering are not this family's, and the reviewer's recommendation to fix a
canonical scheme is not taken.

**What it invalidates.** Any snapshot that does not declare what its integrity value covers. Existing
values are unaffected where the exclusion was already implicit and can be stated.

### Change 19 — evidence identifies what it is about

**Document:** `3e` Evidence, Attestation & Provenance. **Sections:** §3.1, §9, EV-17.

**Occasioned by** an external reviewer, who observed that `1b` §13 checks conformance by re-evaluating
the closure and rules recorded in the evidence, while §9 makes the reference from evidence to
snapshot identity permissive — *"each may reference the others."* **A record that does not name its
snapshot re-evaluates clean against itself and establishes nothing about any system.** A producer
supplying a permissive closure and a matching determination would pass, which is precisely the trust
EV-16 says a checking party must not have to extend.

**What changes.** §3.1 requires evidence to identify the sealed representation it was produced under
and the subject of the determination; §9 makes that one reference required; EV-17 carries it.

**The reviewer's remedy is not taken.** Mandating cryptographic binding, freshness, and key
revocation would put a mechanism in a family that defers all of them (§12) and would decide, for
every profile, what `6a` §7 gives each profile to decide. **That the record states what it is about
is semantics; how the statement is made unforgeable is not.**

**What it invalidates.** Any evidence record that does not name its snapshot and subject.

### Change 20 — evaluating a sealed obligation is not making a determination

**Document:** `3c` Runtime. **Section:** §7.1 added, RT-13.

**Occasioned by** both external reviewers independently — the only finding they both reached. §2
excludes the runtime from making *"no governing determination"*; §7 requires it to refuse on *"an
obligation, applicable and evaluated, that is not satisfied."* **The document never says who
evaluated it.** A realization could claim an incorrect refusal was outside the runtime's governing
role, and nothing in the text settles it.

**What changes.** §7.1 separates **determination** — establishing what governs, before sealing, by
governance (2e §10.1) — from **application** — evaluating a sealed assertion against sealed
declarations, at execution, by the runtime. It gives the checkable form: a runtime that *could have
refused differently* has made a determination; one that could only have refused as it did has applied
one. RT-13 carries it.

**What it invalidates.** Nothing. Both acts were already required and already bounded by RT-6 and
SN-10; neither moves. What was missing was the sentence saying they are two acts.

### Change 21 — EX-5 forbids admitting an undeclared result, not producing one

**Document:** `3a` Execution Model. **Sections:** §4.1, EX-5.

**Occasioned by** an external reviewer. EX-5 read *"An outcome a contract does not declare MUST NOT
occur"* while §4.1 states that a realization **can** produce one, *"which is why refusal exists."*
The invariant as written was an obligation on the physical world that nothing could refuse, and an
obligation nothing can refuse is not in force (EN-1).

**What changes.** EX-5 forbids **routing on, admitting, or recording** an undeclared result and
requires refusal. §4.1 adds the sentence the distinction needed: **detecting an undeclared result is
required; tolerating one is what is prohibited** — a realization that could not detect it could not
refuse it either.

**What it invalidates.** No realization's behavior; the intended obligation is unchanged. It
invalidates any conformance argument that read EX-5 as unsatisfiable, and any demonstration that
tried to establish non-production.

### Change 22 — what an amendment may change

**Document:** `4e` Supersession. **Section:** §7, SU-11.

**Occasioned by** both external reviewers. §7 calls amendment *"a whole redeclaration"* and *"the
ordinary case,"* and separately states that a change of declared semantics is a new identity (ID-5).
The two are consistent and were never joined, so the section read as licensing in-place semantic
change.

**What changes.** §7 states the consequence directly: amendment is available for everything that is
not declared semantics, and **an in-place change to declared semantics is not an amendment** but a new
identity written over an old one. It adds the test — not how much text moved: a whole redeclaration
leaving semantics identical is an amendment; a one-field change that alters meaning is not. SU-11
carries it.

**What it invalidates.** Any artifact amended in place through a semantic change, and every reference
admitted against its former meaning.

### Change 23 — the caller may compute; it may not substitute

**Document:** `5b` Governed Inspection. **Section:** §8.

**Occasioned by** an external reviewer, who read §8's *"A caller that computes relationships over what
inspection returned has become a second inspection engine"* and observed that, taken as written, it
forbids a report, a dashboard, or any downstream analysis of read results. **It also contradicts §12**,
which says observability is a *use* of the read surface and not a second kind of inspection.

**What changes.** §8 states the line as **substitution, not computation**: a caller may compute
whatever it likes for its own purposes; it MUST NOT present a client-derived result as the system's
answer, or supply one where a governed answer is required — to a checking party, an evidence record,
another governed system, or a determination. *"The line is not did the client calculate something but
whose answer is this held out to be."* Both consequences are stated, including the one that runs the
other way: a read operation MUST NOT be designed so the answer exists only once a client assembles it
(IN-8).

**What it invalidates.** No obligation moves and IN-8 is unchanged. It invalidates a reading, and the
reading was available.

### Change 24 — the applicable subject classes are read off the system, not asserted by the claimant

**Document:** `7a` Conformance Model. **Section:** §3.1, CF-14.

**Occasioned by** an external reviewer, and it is the conformance-side twin of this revision's Change
4. §3.1 says which classes a system contains is *"a fact about the system, established at claim
time"* — and does not say by whom. In practice the claimant enumerates, and **a claim whose scope the
constrained party sets is defeatable by omission**: leaving a class out is not a smaller claim made
honestly, it is the largest claim available with the failing part excluded, and nothing in the claim
shows it.

**What changes.** §3.1 derives the applicable set from the accepted snapshot's self-description —
already required to be total, with undeclared constituents refused at acceptance (SN-5, SN-8) —
together with the claimed profile. CF-14 carries it. **A class present in the system and absent from
the enumeration was already a defect at acceptance rather than a narrowing of the claim.**

**What it invalidates.** Any system-instance claim whose subject set was asserted rather than derived.

### Change 25 — a prohibition on structural possibility is discharged by absence, not by refusal

**Document:** `7b` Conformance Test Specification. **Sections:** §3, §3.2 added, CD-17.

**Occasioned by** an external reviewer. §3's table defined a negative demonstration as *"the subject
refuses what the obligation forbids"* — but the family's most important prohibitions forbid a
structural possibility rather than requiring a runtime refusal, and **no input elicits one**: the
demonstration that would exhibit a refusal is the demonstration that would exhibit the defect.

`7a` §8 already rules correctly — negative properties are discharged structurally or comparatively and
*"none is discharged by a system having worked"* — so the family was not wrong. **The document that
specifies demonstrations gave no form for half of them**, which is a defect in `7b` whatever `7a`
says.

**What changes.** §3's table splits the negative row into **refusal** and **absence** forms. §3.2
specifies the absence form: a stated search space, totality over it, and the space being the one the
obligation speaks of — *"an obligation about reachable execution paths is not discharged by searching
declared ones."* CD-4 applies unchanged: an absence demonstration must be shown to find the forbidden
thing when a fixture contains one. CD-17 carries it.

**What it invalidates.** Any discharge of a structural prohibition by refusal or by observation.

### Change 26 — a human answer is governed content

**Document:** `4d` Governed Transformation. **Sections:** §9, TR-13, TR-25.

**Occasioned by** an external reviewer. TR-13 — *"Given the same human answers, any worker MUST yield
the same admissible registers"* — is the invariant that makes workers interchangeable, and **"the same
human answers" was never typed.** Over free prose it is undecidable: two answers meaning the same
thing in different words are indistinguishable from two different answers, so the obligation could not
be refused and was not in force (EN-1).

**What changes.** §9 requires a human answer to be recorded as declared register content addressed by
the field of the register the question was opened against — *"an answer given in conversation and not
landed in a register has not been given."* TR-13 names the comparison it is stated over; TR-25 carries
the recording obligation. This is §5's existing line applied where it had not been: **governed content
lives in registers, and a human answer is governed content.**

**What it invalidates.** Any transformation whose human answers live outside its registers, and any
worker-equivalence claim demonstrated over prose.

### Change 27 — naming and revision metadata

**Documents:** `4c` Identity & Addressing, `6a` Normative Platform Profile; `0z` Document Set. Also
`README.md` and the repository rules, which are not family documents.

`4c` §2.4, `4c` §8 and `6a` §4 referred to **"Supersession & Family Evolution"**; `0z` §2 names the
document **"Supersession."** Documents reference one another by name, so a name that is not the name
resolves to nothing. All three now use `0z`'s.

`0z` §2's invariant ranges are extended to SN-14, RT-13, EV-17, SU-11, TR-25, CF-14 and CD-17. No
invariant was renumbered or removed.

`README.md` described the family as `draft-1` and *"not yet published as a numbered revision"* while
`VERSION` carried `draft-3` and this record declared the supersession — three reader-facing statements
of which revision governs, disagreeing. **A family requiring every conformance claim to name a
revision cannot be ambiguous about which one it is.** The README now names `draft-3` and points here.

### Change 28 — the family gains a figure document

**Documents:** `0d` Visual Representation of the Standard, added; `0z` Document Set (§2, §7). Also
the repository rules, which are not a family document.

**Occasioned by** two independently drawn conceptual diagrams of the family, neither of which is
adopted, and both of which were useful for the same reason: **each drew the family as a pipeline**,
and seeing the error drawn made it clear how easily the prose invites it. Both rendered the
interaction boundary as a stage between the snapshot and the determination — which `5a` §3 forbids
in its own heading, *"A boundary, not a stage"* — both placed inspection downstream of evidence as
an assurance activity rather than as a boundary of the same standing (`5b` §2, §2.1), both named
implementation stages the family does not have, and neither drew the profile as anything but one
declaration among several. **The single most load-bearing idea in the family — that the constraint
arrives from outside the system's authority — was absent from both.**

`0z` §1 already says the parts are *"a dependency order, not a pipeline."* Nothing said it of the
subjects, and a reader assembling a mental picture from thirty-one prose documents assembles a
pipeline unless something stops them.

**What changes.** `0d` is added to Part 0 as a non-normative reading aid: seven figures, each
carrying one idea — the seal and the two times it separates; the external profile that keeps
governance from closing on itself; the three paths by which applicability arises and the two refusals
that look alike and mean opposite things; the two boundaries and evidence's one-way flow; the
transformation loop; and where each part sits on the picture. `0z` §2 lists it and §7 points at it.

**It is commentary, not a projection.** `0z` §5.2 governs a *derived* rendering of this family; a
composed figure is not regenerable from the documents alone (PJ-9) and is authored rather than
derived (PJ-8), so it is not one and does not claim to be. The document says so in its own preamble
and states that where a figure and a document disagree, the document governs.

**What it invalidates.** Nothing. `0d` states no requirement, defines no term, and carries no
invariant; the document count in the repository rules moves from 31 to 32.

### Findings considered and not carried

Recorded because a finding declined is worth as much as one taken, and because declining silently
invites it again.

- **A canonical `GoverningRelation(A, S)` object** — raised as the single most important remaining
  issue. **`2e` §10.1 already is it**: it enumerates the conditions, states that direct declaration,
  inheritance and import are *"the only paths by which applicability arises,"* and says the closure
  *"is the result of resolving them, not a prior fact."* The family expresses the relation as an
  establishment procedure over a closed input set rather than as a named object. Naming it would add
  no constraint, and the finding does not identify a determination two implementations could make
  differently.
- **`2b`'s four open ontology questions must be resolved before shipping.** They are in §10, *What
  this ontology does not specify* — the section every document in this family carries — with a stated
  resolution criterion and an explicit warning not to confuse them with the minimality question.
  **Deliberate deferral recorded in the document's own deferral section is the discipline working**,
  not an omission. GO-1 … GO-12 close what conformance depends on.
- **A family-wide identity-vocabulary sweep** — semantic identity, representation identity, address.
  The distinction is stated and normatively carried: `4c` §4 separates all three, MB-3 defines equality
  and identity over the semantic object and integrity over the representation. The finding is about
  consistency of wording across 31 documents, which is a family-wide terminology revision under `0z`
  and is not undertaken as a set of local edits.
- **Cryptographic binding, freshness, and key revocation for evidence** — see Change 19. The defect is
  real and is fixed; the remedy would have decided for every profile what `6a` §7 gives each profile.
- **P1 and P2 editorial findings** across Parts 0, I, II and IV — sourcing an empirical claim in `0a`,
  terminology polish, sharper types for *constrain*, an admission/authorization/permission matrix.
  None identifies a decision two implementations could make differently, and this revision is already
  large.

### What this revision is occasioned by, recorded plainly

**Changes 11–17 come from one independent author's profile, and none from a finding that author
reported. Changes 18–26 come from two external reviewers reading the family directly.** Their questions log declared *"No missing semantic decision was required to write
this profile"* — and the six silences above are the ones they decided over without recognising them
as silences. Changes 4 and 5 of this revision came from the first such author, who did report theirs.

The instrument therefore reports two different things, and the second is worth stating: **a
zero-finding log is not evidence that the family is complete.** It is evidence that the family does
not signal where it is silent on purpose. What found these was reviewing the profile against the
documents, not reading the log.

**The two instruments find different defects, and neither substitutes for the other.** The authoring
trial finds what the family fails to *delegate clearly* — silences a profile author must fill and
cannot see. Direct review finds what the family fails to *say consistently* — two documents that are
each defensible and do not join. Changes 11–17 are all of the first kind; Changes 18–26 are all of the
second, and not one of them was reachable from a profile. Of the two reviewers' findings, roughly a
third were carried: the rest were either already answered in a section the reviewer had not read
against, or were remedies that would have put a mechanism where this family keeps a decision.

**Outstanding, not carried.** Whether `6a` should tell a profile author what to notice is missing —
a "what a profile must be able to tell it has not decided" note — is a section in a normative
document rather than a repair to one, and is left open.

## `draft-3` is frozen

Twenty-eight changes are declared above. **This revision is closed to further change.**

**What freezing means.** `draft-2` was frozen against one thing — the reference realization — because
that was the only source of findings it had faced. This revision faced two more, and closes against
all three. `0z` §3 forbids amending a document to match what was built; §5.1 holds that experience
*occasions* a revision and does not decide one. Findings arriving after this point are occasions for
its successor — declared as `v0` — and they are not amendments to this.

**What was established before freezing.** `draft-2`'s freeze named the test it had not faced: *"A
defect found by someone who did not build the realization. That is the next test and the only one
this revision has not faced."* This revision faced it, twice over, by two instruments that find
different things:

| Instrument | What it tests | What it found |
|---|---|---|
| **the authoring trial** | can a competent reader decide the family's delegated questions from the standard alone? | Changes 4–5 (first author), Changes 11–16 (second) — silences a profile author must fill and cannot see |
| **external review** | do two documents that are each defensible actually join? | Changes 18–26 — inconsistencies unreachable from any profile |
| **internal examination** | does the family hold against itself? | Changes 1–3, 7–10, 17, 27–28 |

Both authoring trials produced a profile that would survive NP-1 … NP-12 review. **Neither author had
to invent a facility the family has no home for**, and neither was blocked. The family now carries
338 invariants across 32 documents, no undefined cross-reference, and no invariant range in `0z` that
the documents do not have.

**The result that matters most is not a change.** The second author's questions log declared *"No
missing semantic decision was required to write this profile"* — and six of this revision's changes
come from silences that author decided over without recognising them as silences. **A zero-finding log
is not evidence that the family is complete.** What found those was reviewing the profile against the
documents, not reading the log, and the same is true of every finding an instrument does not know it
has made.

**What would reopen it.** Three tests this revision has not faced, in the order they are worth doing:

- **A claim attempt.** A system built independently of any profile in hand, attempting to claim one.
  Passing and failing are both informative; what is not informative is a profile written so that some
  particular system passes.
- **A second independent realization.** RT-12 and CF-* are stated over substitutability, and one
  realization cannot establish it. Every comparative discharge class in `7a` §7.3 is currently
  unexercised.
- **An authoring trial for `6b` or `6c`.** Both instruments so far have been pointed at `6a`. An
  execution-environment or domain profile written from the standard alone would test two documents
  that no independent reader has yet been made to use.

**What is not frozen.** The reference realization, whose findings are its own (`doc/realization_map.md`),
and `0d`, which states no requirement and may be redrawn without a revision — a figure that misleads is
corrected, not superseded.

### Outstanding against `draft-3`

Carried forward because declining a finding silently invites it again.

- **Whether `6a` should tell a profile author what to notice is missing.** Both authoring trials
  produced logs that under-reported: the family gives a profile author the list of what to decide
  (§7) and no way to tell a deliberate silence from an omission. A "what a profile must be able to
  tell it has not decided" section is a new normative section, not a repair to one.
- **`7b` specifies no demonstration for the specification subject class.** Carried forward from
  Change 10 unchanged. `7a` §3 names it; `7b` does not mention it.
- **`0z` states three MUSTs and carries no invariants.** Whether a document governing the family's own
  construction should carry them is unresolved.
- **`4d` remains the document with the most vocabulary of its own and the largest invariant set.**
  Narrowed twice — by Change 8's re-review and by Change 26 — and not closed. A clause-by-clause
  re-review against `8a` §4.7 is still what would settle it.

---

## `draft-2` supersedes `draft-1`

**Predecessor:** `draft-1` — 31 documents, marked and unedited.
**Occasioned by:** the realization map (`doc/realization_map.md`), which examined all twenty-five
normative documents against one realization and returned three findings against the documents. Two
were ruled to change a document; the rulings are in the workspace ruling record. Per `0z` §5.1,
experience from a realization may occasion a revision and may not decide one — each change below
rests on a ruling, not on what the realization does.

### Change 1 — SU-5 admits the declaration SU-3 requires

**Document:** `4e` Supersession. **Invariant:** SU-5. **Section:** §4.

SU-3 requires the successor to declare the supersession relation, which necessarily names the
predecessor's identity. SU-5 forbade anything in the governed system referencing the predecessor, and
§4 foreclosed the obvious narrowing — *"the requirement is strict: no reference, not no executable
reference."* Read literally the two could not both be satisfied, and **no supersession conformed.**

**What changes.** SU-5 now reads "nothing … MUST reference `Y` other than the supersession
declaration SU-3 requires". §4 gains a paragraph distinguishing a **dependency** on the predecessor
from the **record** of its retirement, and states that the exclusion is not a weakening: every other
mention remains forbidden, including a prose one.

**What it invalidates.** No conformance claim — none has been discharged against `draft-1`. No other
invariant cites SU-5. No document referred to SU-5's previous scope.

**Why this and not the alternative.** SU-3 could instead have been changed so the relation is
declared without naming the predecessor, but a relation between two identities cannot be declared
without naming both. SU-5 was the clause that had overshot.

### Change 2 — TR-17 states its requirement rather than a mechanism

**Document:** `4d` Governed Transformation. **Invariant:** TR-17. **Sections:** §13, §14, §16.

TR-17 required sufficiency "measured … as the proportion of required facts the design states" and
refusal "below the declared threshold" — a computation and a scalar. §13 states the requirement one
line later: *"a generator that supplies a fact the design omits is a second, ungoverned design
authority."* A realization determining **per-artifact determinability**, refusing on the first
artifact its design does not fix, satisfies that requirement more directly and did not conform.

Under `8a` §4.7 an alternative model that satisfies the semantics and is nonetheless excluded is
evidence of an over-specified document. This was one.

**It was also an inconsistency inside `4d`.** §1 already disclaims exactly what §13 specified: *"It
specifies a semantic contract, not a realization. Phase names, register shapes, rule identifiers, and
artifact kinds are free to vary. Nothing here requires a particular pipeline, tooling, or number of
steps."* §13's proportion and threshold were a mechanism in a document that says it names none. The
change brings §13 into line with §1 rather than imposing an outside view on either.

**What changes.** TR-17 now requires that sufficiency be **determined** before realization and that
realization refuse a design that does not fix every fact the realization needs, with the manner of
determination unconstrained. §13 names a proportion-and-threshold and a per-artifact test as
discharging it equally.

**Blast radius, determined rather than discovered** (SU-9): three references to the removed mechanism
were re-pointed — `4d` §14's "sufficiency at its threshold", `4d` §16's deferral of "the sufficiency
threshold", and **`6a` §7's deferred-items table**, where a profile is required to decide it (NP-8).
The deferral is unchanged in substance: a profile still decides the sufficiency criterion, and no
longer presumes it is a scalar.

**What it invalidates.** No conformance claim. TR-18 — a realized artifact is a function of the
design alone — is unaffected and carries the weight this clause was sharing.

### Change 3 — SU-9's blast radius is bounded by the composition

**Document:** `4e` Supersession. **Invariant:** SU-9. **Sections:** §5, §8, §10, §11.

SU-9 required a supersession to determine its blast radius and did not say over what. A realization
superseded a catalog boundary and the workflow that admits it, determined the radius over the
composition as SU-6 requires, and retained both predecessors as SU-2 and SU-8 require. A caller
outside the composition went on naming a predecessor and being refused by it — for as long as the
supersession existed. **Nothing was wrong with either the supersession or the refusal**, and nothing
in the document said so.

**What changes.** §8 states that a blast radius is determined over the composition, and that
superseding does not redirect a caller — the caller moves. §5 qualifies its reachability table as a
statement about the composition's own closure: a party outside it that names a superseded identity
directly is informed, not prevented. SU-9 is restated to say both. §10 adds informing external
parties to what this document does not specify.

**What it invalidates.** No conformance claim — none has been discharged against `draft-2`. SU-2,
SU-7 and SU-8 are unaffected. SU-5 is untouched: this is not about references within the composition,
which remain forbidden.

**Why this and not the alternative.** SU-9 could instead have required a superseded thing to become
**unreachable** rather than merely unprojected, which would have made the caller's dispatch fail. That
conflicts with SU-2, SU-8, and §5's *"it stops being reachable. It does not stop having existed."*
**Resolving an under-specification by contradicting three invariants of the same document is not a
revision of it.** The limit is real, and a document that states its limits is stronger than one that
implies a guarantee it cannot deliver.

**The realization needs no change.** Its behaviour was already the adopted reading. What was missing
was the document saying so — the same direction as Changes 1 and 2, and the third time in this
revision that the document moved rather than the system.

### Change 4 — constraints compose by conjunction

**Document:** `1b` Semantic Model. **Invariant:** SM-5, and SM-5a added. **Section:** §6.

§6 orders consequences `refuse` > `constrain` > `admit` and states that a rule set yielding several
consequences determines the dominant one. **That is an order over three consequence classes, not a
composition rule for two constraints.** `constrain` is defined as *"the proposal may proceed only in
a restricted form the rule states"* — the form is the rule's, and two applicable rules may state
different ones. Dominance establishes that the determination is `constrain` and left unstated which
restricted form applies.

**Nothing else in the family closed it, and the obvious fallback is forbidden.** `2e` §2 names
*"being first — precedence in resolution, loading, or authoring order"* as mechanism, and `2e` §10.2
and `2a` §7 require composition to be order-independent. An implementer reaching this point had to
invent, and two implementations could compose differently, satisfy every stated invariant, and admit
different proposals from the same closure.

**What changes.** §6 gains a paragraph: where several rules constrain, the constraints compose by
conjunction — a proposal satisfies the composed constraint only where it satisfies every constituent
constraint. SM-5a states it.

**Why conjunction and not another composition.** §6 already supplies the argument, applied to the
ordering rather than to this case: *"adding a rule to a closure could increase what the system may
do, and a governance closure that grows more permissive as it grows larger governs nothing."* Any
composition other than conjunction lets a proposal proceed in a form some applicable rule restricts,
which is that same failure one level down. **The change states a consequence of the document's
existing reasoning; it does not introduce a new principle.**

**What it invalidates.** No conformance claim — none has been discharged against `draft-2`. SM-5 is
unchanged and SM-5a is additive: no realization that already conjoined constraints becomes
non-conforming, and none that did otherwise was conforming to a stated rule, because there was none.

**Deliberately not done.** No general treatment of constraint algebra — no ordering over restricted
forms, no subsumption, no normalization. The gap was one unstated composition and the change is that
composition.

### Change 5 — `4d` states registers over declared fields, not columns

**Document:** `4d` Governed Transformation. **Invariants:** TR-5, TR-6. **Sections:** §5, §5.1, §6,
§8.

`4d` disclaims register shape twice — §1, *"register shapes … are free to vary"*, and §10's
does-not-specify list, *"the register shapes, column names, or document format"* — and then required
one. §5 read *"a phase document is registers — named tables with declared columns"*; TR-5 required
*"a constrained column's admissible values … declared with the register's shape"*; TR-6 required
grounding evidence to *"occupy a column declared for it"*.

**A column is a register shape.** A realization holding registers as typed records, as named
relations, or as any other representation has no columns, could not satisfy TR-5 or TR-6 as written,
and breached nothing this document means.

**What changes.** §5 states that a register is named with a declared field set, and that whether it
is realized as a table or otherwise is not specified. §5.1's two vacuity diagnostics are stated over
field names, which is what they were always about — a rule naming a field the register does not
declare, and a check resolving a field name by prefix. §6 is retitled *Declared fields* and its first
bullet constrains a **field**. §8's placeholder example says field. TR-5 and TR-6 say **field**.

**What it invalidates.** No conformance claim — none has been discharged against `draft-2`. **No
obligation is added, relaxed, or removed**: the requirements were, and remain, that a constrained
field's admissible values are declared with the register rather than elsewhere, that emptiness is
declared rather than inferred, and that grounding evidence occupies a declared place. **The
realization needs no change** — its registers are tables, which remains one conforming shape.

**How it was found, and what the search establishes.** By the same method as Change 2: an invariant
specifying what the document's own scope section disclaims. That method was then run across the whole
family — extract each document's does-not-specify list, keep only the **mechanism** words, and look
for them in that document's own invariants. **Three of nineteen documents flagged, and two are false
positives**: `4c` ID-1 and ID-3 name filename and representation in order to *subordinate* them to
identity, and `5a` IB-6 requires normalization *to* a canonical form whose shape §10 leaves open.
**`4d` is the family's only confirmed over-specification.** Recorded because a sweep that finds one
instance is a different fact from a sweep that was never run.

### Change 6 — a finding's location is register, entry and field

**Document:** `4d` Governed Transformation. **Invariants:** TR-4 restated, TR-5a added.
**Sections:** §5, §6.

TR-4 required a verdict to name *"the rule and location of each finding"*, and **nothing in the
family defined a location.** While §5 required *"named tables with declared columns"* the term had an
implicit reading — row and column — and **Change 5 removed that reading.** Registers were left with a
declared field set and no stated notion of an identified entry, so a location became inexpressible:
an implementer had to decide whether it meant the register, the register and field, or an entry
identifier the document never required entries to have.

**What changes.** §6 requires a register's entries to be individually addressable, and states that
*how* an entry is addressed — by declared key, by position, or otherwise — is not specified. §5
defines a location as identifying the register, the entry, and the field the finding concerns. TR-4
carries that; TR-5a states addressability.

**The split is the same one Change 5 made.** Required: an implementation can unambiguously identify
the particular governed register entry and field. Not required: a path syntax, pointer notation,
row/column scheme, filename convention, or database key.

**What it invalidates.** No conformance claim — none has been discharged against `draft-2`. **No
obligation is relaxed or removed:** TR-4's force is unchanged and becomes dischargeable, and TR-5a
states a property the document previously assumed through a representation it no longer requires.
The realization needs no change; its registers are tables, whose entries are addressable by position.

**Why addressability sits in §6 and not in TR-4.** It is a property of a register, not of a verdict.
Stating it inside TR-4 would make a reporting rule the place a structural property is declared, and
§6 is where register properties live.

**How it was found, and the lesson it carries.** By E4's A/B/C/D pass over `4d`'s twenty-six
invariants — the family's largest set — which returned 21 A, 4 B, 0 C and this one D. **Change 5
created it.** A change that removes a mechanism can strand a term that was relying on it, and the
remedy is procedural rather than textual: **after any over-specification fix, re-read the invariants
that used the removed vocabulary.**

### Change 7 — the sufficiency criterion is a profile's decision

**Document:** `4d` Governed Transformation. **Invariant:** TR-17, unchanged. **Section:** §16.

§16 deferred the sufficiency criterion to *"a profile **or** a governing element."* Two delegates were
offered for one question, and they differ in kind: a profile fixes a criterion for every system
claiming it, before any determination is made; a governing element fixes it inside one system, as a
governed determination. An implementer could not know which discipline applied, and an evaluator
could not know where to look — `7a` CF-7's condition.

**The family had already placed it.** `6a` §7's deferred-items table lists *"the sufficiency criterion
below which realization refuses"* among the decisions the family hands to profiles, alongside trust
roots, retention, admissible kinds and result classes. **NP-8 makes that binding:** *"a profile MUST
decide every deferred item bearing on a conformance claim it supports."*

**What changes.** §16 now reads *"which the applicable profile declares (6a §7),"* citing the
authoritative placement. TR-17 is unchanged — it never named a delegate.

**What it invalidates.** No conformance claim; none has been discharged against `draft-2`. No
obligation is added, relaxed or removed. A realization whose criterion came from a governing element
rather than a profile was never conforming to a stated rule, because two were stated.

**How it was found.** E4's classification pass, which examined every deferred item in the family by
whom it hands the question to: **twenty name a profile, one names another document, one names the
system's own governance, and this one named two.** It was the family's only ambiguous delegation.

## `draft-2` is frozen

Seven changes are declared above. **This revision is closed to further change in response to the
reference realization.**

**What freezing means.** `0z` §5.1 already holds that experience from a realization *"may occasion a
revision and may not decide one."* Freezing states the stronger position this revision has now
earned: **the realization's remaining findings are not occasions.** Fifteen RI absences, a
conformance profile with four unverifiable axes, and a realization that cannot make a conforming
genesis claim are all facts about one implementation, and `0z` §3 forbids amending a document to
match what was built.

**What was established before freezing.** Every normative document was read against the question an
independent implementer asks — *what would I have to invent?* — and classified. Twenty-six documents,
315 invariants, **zero missing semantic decisions and zero over-specifications**, after two were found
and corrected here as Changes 5 and 6. No unresolved cross-reference, and no ambiguous delegation: the
family's only one was Change 7.

**What would reopen it.** A defect found by someone who did not build the realization. That is the
next test and the only one this revision has not faced — internal examination reached its limit, and
the last defects it found were of a kind an outside reader would have seen sooner.

**What is not frozen.** The realization. Its findings are recorded in `doc/realization_map.md` §28.1
and belong to it.

### What is not changed, and why it is recorded here

Two findings against the documents were opened and **not** carried into this revision:

- **IN-13's scope** was ruled to be settled already by `5b` §2, §12 and IN-14 read together. The
  finding was the map misreading one invariant in isolation. No document changes; the realization has
  two violations to close.
- **Whether `4d` was derived from the realization** is not settled by finding one over-specified
  clause in it, and derivation is not itself a defect (`0z` §5.1). **Two things weigh against the
  concern and are recorded because they were found while making this change:** §1 states the
  disclaimer in the document's own voice, and TR-3a — the invariant that looked most like a
  transcribed lesson — carries a derivation, citing EN-5, of which it is the transformation-side
  form. A document that cites its own general case is deriving, not describing.

  The concern is **narrowed rather than closed**: `4d` remains the document with the most vocabulary
  of its own and the largest invariant set, and a clause-by-clause re-review against `8a` §4.7 is
  still what would settle it. **Recorded as outstanding against `draft-2`.**

### One thing worth noting about this revision

`draft-2`'s declaration above names `draft-1`, a superseded revision. Under `draft-1`'s own SU-5 that
reference was forbidden; it is permitted by the exception this revision adds. **The family's first
revision is licensed by the clause it revises** — which is `2a` §6's reflexivity working, and the
reason `4e` §9 says there is no outer mechanism governing this family's evolution: "there is this
document, applied to itself."
