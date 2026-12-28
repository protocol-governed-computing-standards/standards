# Governance Standard

## 1. Scope

Governance decides what software may do. This document specifies what governance *is* in a governed system.

| Question | Where to look |
|---|---|
| What must a system do to govern itself? | §2 |
| What makes one thing govern another? | §3, the governing relation |
| What can governance say? | §4, four modalities |
| How does a system carry its governance? | §5 |
| What governs the governance? | §6 |
| What happens when several rules apply at once? | §7, composition |

This is the first document of Part II, and the others build on it:

- The Governance Semantic Ontology classifies the elements that take part in governance.
- The Machine Block Standard and the Kind Vocabulary specify the surface on which people declare them.
- Governance Closure & Authority specifies how a system finds the governance that applies to a subject.
- Enforcement & Refusal specifies what happens when a system evaluates it.
- Composition & Federation specifies how domains with their own governance form one whole.

This document introduces the terms **governing relation**, **modality**, **authorization**,
**requirement**, **permission**, and **prohibition**. The Conceptual Model defines every other term
it uses.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. Governance as an architectural concern

A governed system makes three commitments. Each one rules out a familiar arrangement:

- **Governance is content, not activity.** The system carries governance inside itself, as
  declarations it consumes. People and tools do not perform it around the system. If a system's
  governance lives in documents, review boards or pipeline configuration, those things govern it.
  The system does not govern itself.
- **Governance is a subject, not a substrate.** A system's governance is part of its governed state,
  so it is itself governed (§6). Every layer that governs is also governed.
- **Governance determines. It does not advise.** If a system gets the same result whether it
  satisfies a governing element or ignores it, that element governs nothing. What governance says
  constrains what the system can do. Otherwise it is not governance (Conceptual Model, *distinguish
  from policy*).

These properties come from how people build the system. Nobody can add them later to a system that lacks
them.

## 3. The governing relation

**Governance is a relation.** The <a id="term-governing-relation"></a>**governing relation** holds between a governing element and the
subject it applies to. This relation is what makes the element *governing* and the subject *governed*.
An element governs nothing until the relation holds. A subject is ungoverned until something stands in
that relation to it. An artifact that governs nothing is still an artifact. It is simply not a
governing element.

Write it `G(e, s)`: element `e` governs subject `s`.

**Example (informative).** A constitution says that only a pending application can be accepted. It names
the accepting workflow as its subject. The workflow names that constitution as what governs it. Both
ends say the same thing, so the relation holds. The example of §4 continues this case.

### 3.1 What establishes the relation

`G(e, s)` holds when a declaration **states** it. The declaration may come from `e`, from `s`, or from a
third element with authority over both. Only a declaration establishes the relation.

In particular, none of these establishes it:

| Not by | Why it is tempting | Why it fails |
|---|---|---|
| containment | the subject sits inside the element's region | a region is a location, and locations govern nothing |
| ordering | the element was resolved, loaded, or applied first | order is an artifact of mechanism, not of authority |
| naming | the subject's identifier resembles the element's | a name is a label, and a label is not a claim |
| defaulting | nothing else governs the subject | the absence of governance is not the presence of some |
| proximity | the two were authored or deployed together | co-location is not composition |

This rule is the basis of Architectural Invariant AI-2, which states its architectural consequence.
Governance that arises from position is governance nobody declared, so nobody can establish it as an
authorized determination.

### 3.2 Both directions, and what a disagreement means

Either end may declare the relation, and a system needs both directions. Neither one is enough
alone, for concrete reasons:

- **Subject-side only.** Each subject declares what governs it. A subject can then escape governance
  by omission. A subject that fails to declare its governance is ungoverned. Nobody notices, because
  nobody expected anything.
- **Element-side only.** Each governing element declares its subjects. A subject can then learn what
  governs it only by examining every element in the system. Nobody can establish the closure
  locally.

So a conforming system establishes the relation from both perspectives. Both assertions must exist
and agree. The system need not store two physical declarations.

How it carries each perspective is a representation question, and this document leaves it open. A
realization may represent the two perspectives independently, derive one from the other, or hold
both in one structure. Each must still be separately assertable and separately checkable.

**The two perspectives may disagree. An element may assert a subject that does not assert it, or a
subject may assert an element that does not assert it. That disagreement is a defect, and a
realization MUST refuse it.** A realization MUST NOT resolve it by preferring one direction, by
taking the union, or by taking the intersection:

- preferring the element's claim lets governance attach to subjects that never accounted for it;
- preferring the subject's declaration lets a subject decline governance by silence;
- the union admits governance that neither side agreed to;
- the intersection silently drops governance that one side asserted.

Each of these leaves the system running with a governance relation that nobody declared and nobody
can point to. Only refusal keeps the disagreement visible. Governance Closure & Authority specifies
how a system detects and reports the disagreement.

### 3.3 The relation is many-to-many

Many elements may govern one subject, and one element may govern many subjects. Both cases are normal. The
system keeps every relation and never picks one:

- **Many elements over one subject** compose into that subject's closure by dominance (PGC Model §6).
  One more element never widens what the subject may do.
- **One element over many subjects** applies to each subject independently. An element that governs
  two subjects creates no relation between them.

## 4. What governance can say

A <a id="term-modality"></a>**modality** is the force with which a governing element speaks about its subject. There are
exactly four. The set is closed in this revision of the standard.

| Modality | Says | About | In the applicant example |
|---|---|---|---|
| <a id="term-authorization"></a>**Authorization** | this thing may exist or occur at all | the space of the possible | the domain has a workflow that accepts applicants |
| <a id="term-requirement"></a>**Requirement** | this must hold or must occur, wherever the element applies | obligation on what exists | every decision names the reviewer |
| <a id="term-permission"></a>**Permission** | this authorized thing may occur, in a state like this one | occurrence within the possible | a reviewer may accept a pending applicant |
| <a id="term-prohibition"></a>**Prohibition** | this must not occur, wherever the element applies | occurrence within the possible | nobody may accept their own application |

Requirement and prohibition are the two forms of obligation that the Conceptual Model names. Authorization
and permission are their positive counterparts.

### 4.1 Governance is positive, not restrictive

This is the standard's central claim about governance:

```
conventional:   everything is possible, except what is prohibited
PGC:            only what is authorized is possible
```

In the conventional arrangement, the implementation decides what is possible, and governance takes
pieces away. Whatever nobody thought to prohibit stays available. So governance there is always
incomplete, and nobody can know by how much.

Under positive authorization, the space starts empty, and declarations fill it. **What is not
authorized does not exist as part of the governed system**, so nobody needs to prohibit it.

Unauthorized things still exist in the world. A candidate artifact sits on disk. An unauthorized request
arrives at a boundary. A library offers a function nobody declared. Their presence gives them no part in the
governed system (Conceptual Model, *admission*). Positive authorization is a claim about membership.

Three consequences follow:

- **Completeness is structural.** Governance established everything the system has, so it covers everything.
- **Unauthorized behavior is absent, not blocked.** No path reaches it, so there is nothing to
  defend (AI-1, AI-12).
- **Omission fails safe.** Something that someone forgot to authorize is unavailable. In the conventional
  arrangement, something that someone forgot to prohibit is available.

### 4.2 Why prohibition is still required

Positive authorization still needs prohibition.

Authorization governs **existence**: whether a thing is part of the system at all. Prohibition
governs **occurrence**: whether an authorized thing may happen in a given state. These are different
questions, and the second does not reduce to the first.

Governance may need to forbid an authorized capability in some state, for some principal or under some
condition. It prohibits the capability there. A withheld authorization would remove the capability
everywhere, which governance never meant.

```
authorization    ──▶  may this exist?             answered once, structurally
permission       ──▶  may this occur here, now?   answered per determination
prohibition      ──▶  must this not occur here?   answered per determination
requirement      ──▶  must this hold?             answered per determination
```

The whole family relies on this distinction. Construction settles authorization. Any determination
evaluates prohibition. If the two merged, the boundary between those two activities would merge too
(AI-3).

### 4.3 Modalities and determination

The modalities are what governance *says*. The consequences of the PGC Model are what a
determination *reaches*. They correspond:

| Modality | Evaluated | Yields on failure |
|---|---|---|
| Authorization | the subject is not authorized | `refuse` |
| Requirement | the required condition does not hold | `refuse` |
| Prohibition | the prohibited condition holds | `refuse` |
| Permission | the permission is conditional and its condition partly holds | `constrain` |

Every modality yields `admit` when satisfied. Every failure yields `refuse`, and that is not a
simplification. A determination reached from many elements needs a single ordering, and `refuse`
dominates (PGC Model §6). That is what makes a closure composable.

## 5. Governance is declared

A governing element is an artifact (Conceptual Model §3.1). It shares everything with other
artifacts:

- authors declare it on the same surface;
- the same admission admits it;
- the system identifies it in the same way;
- the same relation supersedes it.

This is what makes §6 possible. Governance declared some other way
would need a second admission, a second identity scheme and a second account of change. None of
them would govern it.

**What a governing element declares sets it apart, not how it is carried.** An artifact is a
governing element when what it declares stands in the governing relation to another subject. Its
representation, location and naming play no part.

## 6. Governance governs itself

A system's governance is part of that system's governed state (PGC Model §3). Therefore:

- a governing element is a governed subject;
- a change to a governing element is a governed transition, determined under the closure that
  applies to it;
- every element that governs is itself governed.

**Reflexivity makes governance real rather than declarative.** A layer that governs everything
except itself has put its own change outside governance. Its own change is exactly where governance
is easiest to lose. If an ungoverned path can edit a system's rules, the system is only as governed
as that path allows.

### 6.1 Where the regress stops

Reflexivity invites an infinite regress. If every governing element is governed, what governs the
first one?

The regress stops at genesis, and not by exception. In genesis, two sources compose the closure
(PGC Model §11):

- the proposal's own declared governance;
- an externally claimed profile that the proposal does not author.

So genesis determines the first baseline reflexively against the governance it declares, and the
claimed profile binds it too. No governing element determines itself. The elements contribute to the
closure that determines their baseline, but they do not make up that closure alone.

After genesis, nothing constitutes itself (AI-17). The closure already in force determines a
governing element added later. **The claimed profile stops reflexivity from becoming
circularity.** Without it, a system could declare governance that approves of itself. By its own
account, that system would be perfectly governed.

## 7. Composition

When several governing elements apply to one subject, they compose. This document specifies three
properties of that composition. Governance Closure & Authority specifies how a system performs it.

- **Composition is by dominance.** The determination is the dominant consequence among those the
  applicable governing elements yield, as the PGC Model defines dominance (PGC Model §6,
  AI-7).
- **Composition is order-independent.** The result does not depend on the order in which a system
  considers the elements. An order-dependent composition makes governance a property of mechanism,
  and AI-2 forbids that.
- **Composition is closed.** Exactly the elements the closure supplies take part. An element may
  apply without being in the closure, or sit in the closure without applying. Either case is a defect
  in the closure, not a nuance of composition.

## 8. What this document does not specify

This document leaves four subjects to others. People have confused each one with governance in practice:

- **Not classification.** What *kind* of governing work an element does is the subject of the
  Governance Semantic Ontology. An element's category never establishes its authority. A
  classification that determined what an element governs would be a second, undeclared governance
  layer (Conceptual Model §5).
- **Not resolution.** Which elements apply to a subject, and by what authority, is the subject of
  Governance Closure & Authority. This document specifies that a declaration must state the
  relation. It does not specify how a system finds it.
- **Not enforcement.** What happens when a system evaluates governance is the subject of Enforcement &
  Refusal: how a system reaches, reports and refuses a determination. Governance says. Enforcement
  does. A system may state its governance perfectly and enforce none of it.
- **Not representation.** How someone writes a governing element is the subject of the Machine Block
  Standard. This document requires no format, and no format makes an artifact governing.

## 9. Normative invariants

- **GS-1.** A governance arrangement MUST declare the governing relation. It MUST NOT establish the
  relation by containment, ordering, naming, defaulting, or proximity (§3.1).
- **GS-2.** A conforming governance arrangement MUST establish the governing relation from both the
  governing-element and governed-subject perspectives. It MUST refuse where the two assertions
  disagree (§3.2).
- **GS-3.** Governance MUST be positive. A governed system MUST NOT admit what nothing authorizes.
  It MUST NOT need a prohibition to make an unauthorized thing unavailable (§4.1).
- **GS-4.** A governance arrangement MUST NOT collapse authorization and prohibition into one.
  Authorization governs existence. Prohibition governs occurrence (§4.2).
- **GS-5.** A governing element MUST be an artifact that a system admits, identifies and supersedes as
  it does any other artifact (§5).
- **GS-6.** Every governing element MUST itself be a governed subject. No element may be exempt from
  the governance it participates in (§6).
- **GS-7.** Change to a governing element MUST be a governed transition (§6, SM-9).
- **GS-8.** A system MUST compose the applicable elements by dominance, and the composition MUST be
  order-independent (§7).
- **GS-9.** An element's semantic category MUST NOT establish, extend, or limit what it governs (§8).

## 10. Conformance

The conformance subject of this document is a **governance arrangement**: the account a system gives
of what governs what, together with the declarations that carry it.

A governance arrangement conforms when all of the following hold:

- Every governing relation in it is declared, and none arises from position (GS-1).
- It establishes the relation from both perspectives and refuses disagreement (GS-2).
- Authorization establishes the space of what the system may do. Prohibition does not bound that
  space (GS-3).
- Governing elements are ordinary artifacts, and they are themselves governed, including under
  change (GS-5, GS-6, GS-7).
- Its composition is by dominance and order-independent (GS-8).

A system may satisfy every one of these and still refuse nothing, because it has evaluated nothing
yet. That is not a deficiency of the arrangement. What a system does when it evaluates governance
belongs to Enforcement & Refusal. A party determines the two conformances separately.
