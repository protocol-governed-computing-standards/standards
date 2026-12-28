# Governed Inspection

## 1. Scope

Anyone who relies on a system has questions. What does it contain? Which rules apply to this workflow? Why
did it refuse that request last week? **Governed inspection** is the boundary where a party asks such
questions. It alters nothing and executes nothing.

| Question | Where to look |
|---|---|
| Why does asking need a boundary of its own? | §2 |
| What may an inspection never do? | §3 |
| Which questions may anyone ask? | §4, only declared ones |
| How does a read differ from a query? | §5 |
| What must the answer contain? | §6, §8 |
| Where does the answer come from? | §7 |
| What if there is no answer? | §9 |
| What must every system be able to answer? | §10 |
| Who may ask? | §11 |

**Example (informative).** An auditor asks which rules governed the acceptance of an applicant in March. A
declared read operation answers. It names the closure and the snapshot of that day, from the evidence
record. The auditor then asks for the applicant's address. That is a business record, and the auditor has
permission to read the governance only. The system refuses, and says nothing about whether an address
exists.

The Governed Interaction Boundary specifies how a party *acts on* a system. This document specifies how a
party *asks about* it. Several documents depend on the answers:

- Governed Transformation reads a baseline through inspection, and needs answers about one named artifact
  (Governed Transformation §11.2).
- The Projection Standard makes inspection a consumer of projections, never an author of one
  (Projection Standard §9).
- Evidence, Attestation & Provenance lets a party check records without access to the producing system
  (EV-16). That party reaches them through the read boundary.

This document introduces the terms **read operation**, **read**, **query**, **read surface**, and
**caller**. A <a id="term-read-surface"></a>**read surface** is the set of declared read operations that a governed system answers.
A <a id="term-caller"></a>**caller** is whatever reaches a surface and asks there on behalf of a principal (Conceptual Model,
*principal*). Here, it issues a read operation. A read operation must answer the caller, not supply it
material (§8). Where a profile requires attribution, a read is attributed to its caller. **A caller is
identified, not governed.** Being a caller confers nothing and requires nothing. The governance
applicable to the read determines whether it may proceed (§11). There is no governed and ungoverned
kind of caller.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. Inspection is a boundary, not a facility

**Inspection is a governed boundary of the same standing as the interaction boundary.**

It is not a debugging aid, a developer convenience, an administrative back door, or a tool that happens
to read files. A system declares each question that a party may ask, and answers only those. Adding a
**read operation** is an authoring act on a governed artifact, not an edit to a mechanism.

The interaction boundary exists for the same reason: **a read path that is not
governed is a path into the system that nothing determined.** Tooling, operators and other systems
will use it. Whatever a client reaches through it, it reaches outside the closure that governs
everything else.

> A governed system that cannot answer questions about itself is governed only in principle.

### 2.1 Inspection is reached independently of the interaction boundary

**The two boundaries have the same standing, and they are not one boundary.** The interaction
boundary admits proposals that may change governed state (Governed Interaction Boundary §3).
Inspection admits questions that change nothing (§3.1). Neither is reached through the other.

Four consequences follow:

- **A read operation is not an operation identity at the interaction boundary.** It is not an ingress
  contract. It carries no result class. Nothing the Governed Interaction Boundary specifies admits
  it. A realization that routes reads through the interaction boundary has subjected every read to a
  contract written for proposals.
- **A system that selects no interaction boundary still has its read surface.** A system with no
  ingress and no egress must still answer what it contains, what governs what, what it determined,
  and what it is (§10). Inspection is not an interaction in the Governed Interaction Boundary's
  sense, and excluding interaction leaves inspection untouched.
- **A workflow that only reads is not a read operation.** A reviewer who lists the waiting applicants
  starts a workflow. That is an execution, so the interaction boundary admits it.
- **Selecting no interaction boundary does not, alone, say how the read surface is reached.** This
  family specifies no means for either boundary: no protocol, no transport, no invocation form.
  Suppose a profile selects no interaction boundary and says nothing more. It has required a read
  surface without saying how a checking party gets an answer from it. A read surface that no party
  can reach discharges nothing (§10). **A profile that selects no interaction boundary MUST state how
  its read surface is reached.** It may be reached in process, by a party with direct access to the
  sealed representation, or by some other declared means. Which means is outside this family. That
  the profile has decided is not.

**Reached is not permitted.** How a read surface is reached is a question about means. Whether a
given read may proceed is a determination under governance (§11). An answer to the first does not decide
the second.

## 3. What inspection is

Three activities answer three different questions. Inspection is the third:

| Activity | Answers |
|---|---|
| construction | may this exist? |
| execution | what happens? |
| **inspection** | **what does this system contain, and what determinations are recorded?** |

### 3.1 Inspection alters nothing

**An inspection MUST NOT change governed state, produce an effect, or modify anything it reads.**

- The sealed representation is read-only to everything downstream (SN-1). Inspection reads it and
  writes nothing back.
- Suppose an inspection recorded something into what it inspected. Asking would then change the
  answer, and two callers asking the same question would receive different answers.
- A system may of course produce evidence *of* an inspection, as it does of any determination. That
  evidence may not enter the subject of the inspection.

### 3.2 Inspection introduces no execution

**An inspection that answers a question MUST NOT run anything.**

Suppose an inspection executed a workflow, invoked a component or produced an effect in order to
answer. It would be **an unbudgeted execution path**. Execution would be reached without an
interaction, without an ingress contract, without the authority an interaction carries, and without
the evidence an execution produces.

Every other governed path into the system passes through a boundary that determines whether it may proceed.
A read path that can execute opens one that does not.

An answer derived by traversing and evaluating declared structure is not execution (§5). An
invocation of a governed executable target is execution. *Evaluating* here carries the PGC Model's meaning:
applying a predicate to yield a value, totally and without effect (PGC Model §5). It never means
invoking anything.

## 4. Read operations are governed contracts

A <a id="term-read-operation"></a>**read operation** is a declared question that a governed system answers. **Every question that may
be asked is a declared read operation with its own identity.**

- A read operation identity is an identity in the sense Identity & Addressing specifies: declared,
  authoritative over position, and never derived from an address that reaches it.
- Read operations are declared, admitted, constructed and sealed like anything else. **Adding,
  renaming or re-pointing one is an authoring act on a governed artifact.** It is never a change to a
  table inside a mechanism.
- A read operation declares its inputs, its answer shape and its outcomes, as any contract does.
- **A read operation is not a component contract, and it authorizes no execution.** A party reaches it to
  obtain an answer, never to cause anything. A read operation that could be invoked for its effect
  would be a component declared at the wrong boundary.
- **Two systems may legitimately offer different questions.** What may be asked is a property of a
  system's declarations, not of the tooling that reaches it.

## 5. Reading and querying

Read operations divide into two classes, and **the division carries weight**:

| Class | Does | Authority it carries |
|---|---|---|
| **read** | projects published material — no traversal, no evaluation | returns what is already determined |
| **query** | derives an answer by traversing and evaluating declared structure | computes a relationship that was not already stated |

A <a id="term-read"></a>**read** returns an answer that is already determined, by projecting published material. A
<a id="term-query"></a>**query** derives an answer that nobody has stated, by traversing and evaluating declared structure.

- **Every read operation MUST declare which class it is.**
- **A read MUST NOT quietly compute a relationship.** A read that does is a query in disguise: cheaper
  to call, casually used, and carrying authority it never declared.
- A query MUST derive its answer from declared structure only. It may traverse a declared graph. It
  may not invoke anything (§3.2).

"Show me this workflow" is a read. "Which workflows can change an applicant?" is a query.

The two entitle a caller to different conclusions. A read returns something the system already
determined. A query returns something the *inspection* derived. Its correctness depends on both the
derivation and the material.

## 6. Answering about a named thing

**The read surface MUST be able to answer about a named artifact, not only enumerate.**

An inspection interface that produces only inventories cannot express a question of the form *what
does this particular thing currently declare?* Every obligation that depends on such a question then
becomes inexpressible where it belongs.

For example, a transformation that must compare a design against one existing artifact cannot state that
rule at design time if grounding can only list. The rule migrates to a later, weaker check, while the
realization stays formally conforming (Governed Transformation §11.2). **That is a limitation of the
interface, not of the rule.**

## 7. Inspection reads projections, not internals

**Inspection MUST read the governed system as it is, never the machinery that produced it.**

- It reads the sealed representation, the projections it carries, and the evidence record
  (Projection Standard §9).
- It MUST NOT reach into construction internals, intermediate state, or anything that belongs to a
  mechanism rather than to the system.
- **Transient execution state is a subject of inspection only where a declaration makes it governed
  state.** A buffer, a cache or a working set may exist in a running mechanism. That does not make it
  part of the governed system. Reading it is a read of internals like any other.
- A projection or an evidence record read through inspection **is authoritative only to the extent its
  source is** (PJ-7, PJ-11). An inspection that returns something confers nothing on it. An answer is
  worth what its source was worth.

A consumer that reaches into construction internals has taken a dependency on **how the system was
made**, not on **what it is**. That dependency breaks whenever the mechanism changes, and it appears to
work until then.

## 8. The caller does not derive

**A read operation returns an answer. It MUST NOT return raw material for a caller to compute the
answer from**, where the answer is what was asked for.

A caller that assembles the system's answer for itself has become **a second inspection engine**. No
declaration governs its answers, and no evidence accounts for them. They will diverge from the system's,
and the divergence appears only when someone compares them.

**The rule prohibits substitution, not computation.** A caller may compute whatever it likes over what
it was returned, for its own purposes. That is a use of the read surface, and §12 says uses are not a
second kind of inspection. A caller MUST NOT **present a client-derived result as the system's answer**.
Nor may it supply one where a governed answer is required: to a checking party, to an evidence record,
to another governed system, or to a determination. The question to ask is: *whose answer is this held
out to be?*

Two consequences follow, and they run in opposite directions:

- **A report, a dashboard, a spreadsheet or an analysis built on read results is not a violation.**
  Forbidding downstream computation would forbid the read surface's ordinary purpose, and nothing here
  does.
- **A read operation MUST NOT leave its answer for a client to assemble** (IN-8). Where a person
  wants the system's answer, the system answers. Where a person wants a client's analysis, the
  analysis belongs to the client, and the system never offers it as its own.

Where an answer is not available:

- **the correct remedy is to add a read operation**, a governed authoring act (§4);
- **the incorrect remedy is to assemble the answer in a client and hold it out as the system's.** That
  produces the answer without the governance.

Every consumer of the read surface is a peer. None is privileged. If a surface's primary client can
answer things the surface cannot, the surface has already split in two.

## 9. Empty is not unanswerable

**An empty answer and an unanswerable question MUST be distinguishable.**

An inspection can be confidently empty and wrong. Asked of the wrong material, or of malformed
material, it returns nothing and reports success. Nothing in the response says it failed. And an
empty answer is exactly what a correct response often looks like.

Therefore:

- **Malformed or unreadable material MUST produce a refusal**, never an empty answer.
- **A realization MUST refuse a question it cannot answer**, and never answer it emptily.
- **A read operation MUST NOT fall back** to a different source, a partial source or a default when
  what it was asked to read is unavailable.

This is AI-6 at the read boundary: absence of an answer and inability to answer must not produce the same
result. Here the failure is silent. An execution that cannot proceed stops. An inspection that cannot answer
returns something a caller will use.

## 10. Sufficiency of the read surface

A read surface MUST be sufficient for the obligations other documents place on it. At minimum, a
governed system MUST be able to answer:

- **what it contains**: its admitted artifacts, enumerably and individually (§6);
- **what governs what**: the closure applicable to a named subject;
- **what it determined**: the evidence of its determinations, sufficient for the checks Evidence,
  Attestation & Provenance requires;
- **what it is**: its identity, its constituents, and what it claims (SN-5).

If a system cannot answer one of these, some obligation elsewhere in this family cannot be
discharged against it. **So sufficiency is not a quality of the read surface. It is a condition of
the system being checkable at all.**

## 11. Reading is governed

**Reachability is not permission** (CP-11). A read operation that exists and can be reached is not
thereby open to a given principal. **A declared reach says how callers get to a read surface. It
gives no principal standing** (AI-18). A surface reachable from one host only still serves only the
principals its governance entitles.

- The governance applicable to that determination decides whether a read may proceed, as with any
  other determination (Governance Closure & Authority). The determination names the read's principal
  and establishes its standing (SM-13).
- **What may be read is as much a governed question as what may be done.** A system whose read
  surface is open to everyone has decided that, and should have decided it deliberately.
- A refusal to answer is a determination, and it is evidenced like any other (EN-8).

**Permission to read the governance gives no permission to read the business.** The two are separate:

| May read | Says nothing about |
|---|---|
| declarations and the evidence record | business records |
| records of one type, such as orders | records of another type, such as applicants |
| a record | its protected values, which need a disclosure (Evidence, Attestation & Provenance §13) |

**A refusal gives nothing away.** The system settles whether the principal may ask before it looks for the
answer. A principal without permission gets the same refusal whether or not the thing exists. Otherwise
"no such applicant" and "not allowed" would together answer the question (EV-22).

**How this reconciles with a profile's decision.** Normative Platform Profile §7 leaves *how open the
read surface is* to a profile. This section requires that a read proceed only by determination. The line
between them is this:

| Decided by | What it fixes |
|---|---|
| **the profile** | the **policy** — which principals hold standing for which declared read operations, up to and including every principal for all of them |
| **the system's governance, per read** | the **determination** — that this read, now, under the applicable closure, proceeds or is refused |

A profile MAY fix the policy completely. **A profile MUST NOT dispense with the determination.** A
profile that gives every principal standing for every declared read has selected the most permissive policy
available. It has not established that any particular read proceeded without a determination. A
realization that answers a read it never determined has an ungoverned read path (§2), whatever the
profile says. The difference is observable. Under an open policy, the determination still:

- produces evidence;
- records the read's principal, by name or by class, and what gave it standing;
- distinguishes rule refusal from closure failure (Enforcement & Refusal §6.2);
- refuses a read whose subject is unavailable or malformed (IN-9).

A profile that reads the open policy as permission to answer without determining has widened where
it appeared only to parameterize (NP-11).

## 12. Observability is a use, not a semantics

Metrics, tracing, diagnostics, dashboards and operational monitoring are **uses** of the read surface
and of the evidence record. They are not a second kind of inspection with rules of its own.

- **A tool's convenience admits nothing at the read boundary.** A question worth asking is worth declaring
  as a read operation.
- An observability need that no declared read operation meets is a request for a new read operation.
  The answer is to author one (§8).
- A side channel opened for observation is an ungoverned read path, and §2 applies to it exactly as to
  any other.

## 13. Before anything can be inspected

Inspection presupposes something sealed to inspect. **Genesis precedes it.** The first snapshot is
constituted before anyone can inspect it. A transformation that produces a first baseline has no
baseline to ground against (Governed Transformation §12).

A realization MUST NOT work around that by inspecting a partially constructed system. **There is
nothing to inspect until there is a sealed representation.** A read of construction in progress is a
read of internals (§7), against material that no determination has yet admitted.

## 14. What this document does not specify

- **What questions a system offers.** That is a property of its declarations, and two systems may
  differ.
- **The answer shapes**, their encoding, or how a response is carried.
- **How the read surface is reached**: a protocol, a library, a command line, or an external boundary
  binding (Governed Interaction Boundary).
- **Whether reads are attributed**, retained or rate-limited. These are operational questions a
  profile may answer.
- **Authority evaluation for reads.** That is the subject of Governance Closure & Authority. §11
  requires only that reading be governed.

## 15. Normative invariants

- **IN-1.** Inspection MUST NOT change governed state, produce an effect, or modify what it reads
  (§3.1).
- **IN-2.** Answering a read operation MUST NOT invoke a governed executable target or otherwise
  introduce execution (§3.2).
- **IN-3.** Every question that may be asked MUST be a declared read operation with a declared
  identity, admitted and sealed like any other artifact (§4).
- **IN-4.** A read operation MUST declare whether it reads or queries, and a read MUST NOT compute a
  relationship (§5).
- **IN-5.** A query MUST derive its answer from declared structure only (§5).
- **IN-6.** The read surface MUST be able to answer about a named artifact, not only to enumerate
  (§6).
- **IN-7.** Inspection MUST read the governed system and its projections, and MUST NOT read
  construction internals or mechanism state (§7).
- **IN-8.** A read operation MUST return the answer asked for, and MUST NOT delegate its derivation to
  the caller (§8).
- **IN-9.** Malformed or unreadable material MUST produce a refusal, and a realization MUST refuse an
  unanswerable question rather than answer it emptily (§9).
- **IN-10.** A read operation MUST NOT fall back to another source, a partial source, or a default
  (§9).
- **IN-11.** A governed system MUST be able to answer what it contains, what governs what, what it
  determined, and what it is (§10).
- **IN-12.** The governance applicable to a read MUST determine whether the read may proceed.
  Reachability MUST NOT constitute permission (§11).
- **IN-13.** Every read path MUST be a declared read operation (§2, §12).
- **IN-14.** Inspection MUST NOT run against an unsealed representation (§13).
- **IN-15.** Inspection MUST be reachable independently of the interaction boundary, and that boundary
  MUST NOT admit a read operation as an interaction (§2.1).
- **IN-16.** An open read-surface policy MUST NOT dispense with the determination IN-12 requires
  (§11).
- **IN-17.** Standing to read declarations or evidence MUST NOT count as standing to read business records.
  A realization MUST settle standing for each record type on its own (§11).

## 16. Conformance

The conformance subject of this document is a **read surface**: the read operations a governed system
declares, together with what they return and what they refuse.

A read surface conforms when all of the following hold:

- every question it answers is a declared operation;
- no answer requires execution;
- nothing it reads is altered;
- its classes are declared and honored;
- it can answer about named things;
- it answers emptily only where it has established that the answer is empty, and refuses where it cannot
  answer (§9);
- permission to read one subject opens no other;
- no path reaches the system's contents except through it.

**Only absence can establish two of these properties, and a working system shows neither:**

- That inspection introduces no execution is shown by the absence of any reachable path from a read
  operation to an executable target. Observing reads that happened not to take such a path shows
  nothing.
- That no ungoverned read path exists is shown by the same kind of absence. A side channel that only
  one tool uses is still used, and it is still a path.

**Comparison establishes a third.** A second, independently written client that returns the same
answers shows that the caller does not derive. A surface whose clients diverge has already placed
some of its answers outside itself.

The Conformance Test Specification sets out how to test these.
