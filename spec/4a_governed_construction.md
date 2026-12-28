# Governed Construction

## 1. Scope

People write declarations. Before a system runs from them, something must check them and turn them into
a form that execution can use. That is **governed construction**. This document specifies what it
determines, what it must refuse and what it may never do.

| Question | Where to look |
|---|---|
| What does construction decide, and what does it leave to others? | §§3–4 |
| What must it do? | §5, nine obligations |
| When is a decision final? | §6 |
| What if something is wrong or missing? | §7, refusal without repair |
| May it add meaning? | §8 |
| Does the same input always give the same result? | §9 |
| What can it check only over the whole? | §10 |
| How do we know that the output matches the decision? | §§11–12 |

**Example (informative).** A designer adds an outcome *more information needed* to the workflow that
accepts applicants, and forgets to say what happens next. Construction reads the proposed declarations.
It finds an outcome that leads nowhere, so it refuses the whole proposal and names the workflow and the
outcome. It suggests no next step, because that choice belongs to the designer. Nothing it worked on
remains for execution to pick up.

This document names no mechanism, pipeline, stage or moment. A realization may meet these obligations in
one process or many, long before execution or just before it.

Related subjects belong to other documents. The Snapshot Standard specifies what construction produces.
The Projection Standard specifies the forms it derives. Identity & Addressing specifies how it finds
what a reference names. Governed Transformation specifies where the declarations come from.

This document introduces the terms **normalization**, **materialization**, and **composition
obligation**, and refines the Conceptual Model's **candidate**. The Conceptual Model, the PGC
Model or Parts II–III defines every other term it uses.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. Three levels, kept apart

```
governed construction    the semantic subject — what this document specifies
        │ realized by
compilation              the governed process that realizes it
        │ which may contain
a step named "construct" one implementation operation within that process
```

**This document is about the first level.** *Compilation* is the usual name for the process that
realizes it. An obligation in this document is something a realization must discharge. It is never a
stage that must exist.

## 3. Construction as a governed transition

Construction is the PGC Model's transition schema applied to one subject:

| | In construction |
|---|---|
| `S` | the authorized declarations as they stand |
| `π` | a candidate — a declaration proposed for authorization |
| `C` | the governance closure applicable to that candidate |
| `S′` | the authorized representation |
| `ε` | evidence of what was determined, and on what basis |

*Refining the Conceptual Model's* **candidate**: in construction the candidate is a declaration. To the
governed system, it **does not exist** until a determination admits it. Until then, nothing already
admitted may refer to it.

**Construction receives candidates. It does not author them.** Something else determines what the
declarations should be (§13).

Everything the PGC Model requires holds without amendment. Construction determines completely
before anything depends on the result. It evaluates every rule the closure supplies, produces evidence, and
refuses where it cannot establish the closure.

## 4. What construction determines

**Construction determines admissibility: whether a candidate may exist within the governed system.**

### 4.1 Admissibility is not adequacy

Two determinations are distinct, and construction MUST NOT merge them:

| | Asks | Answered by |
|---|---|---|
| **Admissibility** | may this exist? is it structurally and governance-wise sound? | construction |
| **Adequacy** | does this do what was wanted? | a separate determination against declared intent |

Construction answers the first and **MUST NOT answer the second**. A declaration may be perfectly
admissible and entirely wrong for its purpose. A system that refused it on those grounds would be
judging an intent that nothing declared.

A single determination that weighed soundness and usefulness together could not say which of the two
refused a candidate. So nobody could check it.

### 4.2 Admissibility never depends on execution

**Construction MUST NOT execute a component in order to determine admissibility** (AI-3).

Admissibility is a property of declarations and their governance, and it can be determined from them.
A construction that ran an implementation to decide whether it may exist would have:

- made admissibility depend on the behavior of the thing being admitted, which is circular;
- made the determination depend on the environment, and so not reproducible;
- moved a governed decision into execution, across the boundary AI-3 exists to hold.

Construction may check that a binding states a basis of fitness for each obligation (Component Standard
§6.1). That is a determination over declarations. A run that shows what the component does is not.

## 5. The obligations of construction

Construction discharges the obligations below. **These are obligations, not stages.** Each one may rely only
on what the ones above it established.

| Obligation | Establishes |
|---|---|
| **admission of candidates** | what is being considered, and that nothing else is |
| **normalization** | one normal form: two expressions of one meaning are one thing |
| **resolution** | every reference names exactly one admitted artifact |
| **governance determination** | the closure for the candidate, every applicable rule evaluated, and the candidate's admissibility determined |
| **structure construction** | the executable structure built over the resolved, admitted graph |
| **projection** | the representations downstream consumers read, derived from what was determined |
| **materialization** | those representations rendered into the form that will be carried |
| **verification** | what was carried matches what was determined |
| **attestation** | a statement, by an identified party, about the verified result |

<a id="term-normalization"></a>**Normalization** gives every expression of one governed meaning the same form. <a id="term-materialization"></a>**Materialization**
renders the derived representations into the form that the constructed result will carry.

A realization MAY discharge several obligations in one operation, or one across several, in any
organization that satisfies those constraints. It MUST NOT **leave any obligation undischarged**,
and it MUST NOT discharge one on the basis of something a later obligation was to establish.

### 5.1 Nothing enters by discovery

Construction considers only what was admitted as a candidate. Construction MUST NOT enlarge that set
by scanning, by convention, by inferring from a name or location, or by following something it
happened to find (AI-12). A declaration that nothing admitted is not a candidate. It is a file.

## 6. The determination point

Construction has a point before which **it assumes nothing legal**, and after which **it re-decides
nothing**.

- Everything before that point establishes facts: what the candidates are, what they mean in normal
  form, and what their references resolve to.
- The determination itself evaluates the applicable closure and determines admissibility.
- Everything after it **operates on the determined result and MUST NOT revisit it.** Projection,
  materialization, verification and attestation build on an admitted result. None of them may admit
  something, refuse something, or alter what was determined. To operate on a determined result is not
  to trust it blindly. §11 requires a check of what was carried against what was determined.

This is a semantic requirement, not an ordering of stages. A realization may determine admissibility
incrementally. It satisfies this section if, for each candidate, everything that depends on that
candidate's legality follows its determination. It may not **carry an undetermined candidate
forward** and expect something later to catch it.

### 6.1 No partial output

**A construction that refuses leaves evidence of its refusal (EV-1, EV-3) and no usable output.**

**It produces no usable authorized representation.** There is no partial authorized representation,
no admissible subset, and no output marked incomplete. This rule concerns governed output. Transient
internal computation that a realization performs and discards is not output. A partially admissible
system is not a reduced governed system. It is not a governed system at all, because nobody knows
what governs the missing part, and what depends on it is undetermined.

A realization that writes as it goes MUST ensure that a refusal leaves nothing behind that anything
could later accept (AI-8).

## 7. Construction refuses; it never repairs

Where a candidate is inadmissible, construction **refuses**. It MUST NOT correct, complete,
substitute, default, or normalize away the problem.

- Normalization resolves *representation* differences between expressions of one meaning. It
  MUST NOT resolve *semantic* differences, and MUST NOT supply what a declaration omitted.
- A missing reference is a refusal, not an opportunity to infer the intended target.
- An unsatisfied obligation is a refusal, not a warning attached to a result that proceeds.

**A construction that repairs is authoring.** Nobody declared whatever it supplies. That holds even when
the repair is obvious or correct.

### 7.1 Every declared outcome has an answer

Construction refuses a candidate whose structure leaves a declared outcome without an answer. Take
every step that execution can reach in the constructed structure. Every outcome its dispatched
contract declares MUST have one of these answers:

- declared routing to a next step;
- a declared ending;
- within a declared composition, a declared continuation.

Construction determines this over the structure it builds. It MUST NOT supply a missing answer
(§7). A missing answer is a refusal.

**Why construction, and not only execution.** Execution refuses an unanswered outcome when one
arises (Execution Model §4.3). That refusal comes late. It reaches only the runs that hit the gap,
and until then a sealed representation with the gap presents itself as complete. Construction can
check every outcome, so it must. Execution keeps its refusal as the safeguard for any case
construction did not reach.

## 8. Construction derives meaning; it does not create it

Construction may derive, compute, resolve, index and structure. **It MUST NOT originate meaning.**

- An artifact means what its declaration says, interpreted under its kind contract and its
  governance. Construction establishes consequences of that meaning. It does not add to it.
- A derived element is not thereby authoritative (GO-9). Construction may compute something useful.
  That does not make it a source of governance.
- Where construction cannot determine what something means, it refuses. It does not choose the most
  likely meaning, and it does not adopt a convention to break a tie.

A realization may derive knowledge. It may not assign significance.

## 9. Determinism and reproducibility

**The same declarations, under the same governance closure, MUST produce the same authorized
representation**, including the same identity (SN-2, SM-10).

Consequently:

- Construction MUST NOT depend on anything undeclared. That excludes wall-clock time, iteration order
  over an unordered collection, filesystem ordering, environment variables, and the identity of
  whoever invoked it.
- **Reproducibility is checkable, and it is the practical test of this section.** Reconstructing from
  the same declarations yields the same identity. If it does not, something undeclared entered.
- Observational content of construction evidence may vary (EV-5). What was determined may not.

A construction that is not reproducible has an undeclared input or an undeclared nondeterministic
dependency, whether or not anyone can say which. An identity mismatch on rebuild is that input
becoming visible.

## 10. Composition obligations

A <a id="term-composition-obligation"></a>**composition obligation** is an obligation that **cannot be discharged over a part**. It exists
only over the whole:

- **Identity over the composition.** The identity of the authorized representation derives from all
  of it. No part carries it, and no part can compute it.
- **Agreement among copies.** One governing artifact may be authorized into several regions of a
  composition. Then construction MUST compare every copy, and the copies MUST agree. Construction MUST
  refuse a composition whose copies of one identity differ. Otherwise each region would follow slightly
  different rules.
- **Rules that quantify over the whole.** An obligation of the form *no two…*, *every…*, or *exactly
  one…* can be determined only over the complete composition, and MUST be determined there.
- **Determination against what was actually composed.** Composition-wide obligations MUST be
  evaluated against the governance the composition itself carries. They are never evaluated against
  what a mechanism separately believes the governance to be. A region checked against a mechanism's
  idea of the rules has not been checked against its own governance.

A realization that constructs parts independently MUST still discharge these obligations, and MUST
refuse the composition where any fails. **Parts that are each admissible need not compose into an
admissible whole.** Two domains may each be sound and still make promises that no transfer between them
can keep. Composition & Federation specifies what construction checks when domains join (§§5–8 there).

## 11. Verification: carrying is not determining

**What was determined and what was carried are two different things, and construction MUST check
the difference.**

Construction determines a result. Materialization renders it into the form that will be carried. The
two can differ, through truncation, encoding loss, partial write or a rendering defect. Every
downstream guarantee is stated over what was *carried*.

- Verification MUST establish that what was materialized matches what was determined.
- **A verification failure is a refusal, not a correction.** Construction discards the materialized
  result. It does not patch it to match.
- Verification does not repeat the admissibility determination. It does not re-decide legality
  (§6). It establishes fidelity.

Every other check misses this failure. The determination was right, the output is wrong, and nothing
that reads the output can tell.

## 12. Attestation

Construction MAY conclude with an **attestation** over the verified result: an assertion, by an
identified party, over what was constructed. Evidence, Attestation & Provenance specifies what an
attestation is, what it must identify, and what it does and does not establish. This section states
only how an attestation relates to construction.

- An attestation MUST identify its attesting party and the subject it covers.
- **Attestation does not confer admissibility** (EV-11). It asserts something about a result already
  determined to be admissible. It does not make the result admissible. An attested inadmissible
  result stays inadmissible.
- Attestation lets a party that did not perform the construction establish what was produced. It is
  a claim that party may accept, not a proof (EV-9).

## 13. What construction does not do

- **It does not execute.** Not to determine admissibility (§4.2), not to test, and not to warm
  anything up.
- **It does not judge adequacy** (§4.1).
- **It does not author.** It refuses instead of repairing (§7).
- **It does not decide what the declarations should be.** That is the subject of transformation
  (Governed Transformation). Construction takes candidates as given.
- **It does not seal.** Sealing constitutes a snapshot, and the Snapshot Standard specifies it.
  Construction produces what is sealed.
- **It does not require a stage bearing any name in §5.**

## 14. Normative invariants

- **GC-1.** Construction MUST determine admissibility, and MUST NOT determine adequacy (§4.1).
- **GC-2.** Admissibility MUST be determinable from declarations and governance alone. Construction
  MUST NOT execute a component to determine it (§4.2).
- **GC-3.** Construction MUST discharge every obligation of §5. It MUST discharge none on the basis
  of something a later obligation was to establish (§5).
- **GC-4.** Construction MUST consider only items admitted to the candidate set. It MUST NOT enlarge
  that set by discovery (§5.1).
- **GC-5.** Construction MUST NOT rely on a candidate's legality before it determines that legality. Whatever
  follows a determination MUST NOT revisit it (§6).
- **GC-6.** A refused construction MUST produce no usable output (§6.1).
- **GC-7.** Construction MUST refuse rather than repair, complete, substitute, or default (§7).
- **GC-8.** Construction MUST NOT originate meaning, and a derived element MUST NOT thereby become a
  source of authority (§8).
- **GC-9.** The same declarations under the same closure MUST produce the same authorized
  representation and the same identity (§9).
- **GC-10.** Construction MUST NOT depend on any undeclared input (§9).
- **GC-11.** Composition obligations MUST be determined over the whole composition, against the
  governance that composition carries (§10).
- **GC-12.** Copies of one identity within a composition MUST agree, or the composition MUST be
  refused (§10).
- **GC-13.** What was materialized MUST be verified against what was determined, and a mismatch MUST
  be a refusal (§11).
- **GC-14.** Attestation MUST NOT confer admissibility (§12).
- **GC-15.** Construction MUST refuse a candidate in which a step that execution can reach has a
  declared outcome with no declared routing, ending or continuation (§7.1).

## 15. Conformance

The conformance subject of this document is a **construction**: a determination of admissibility
over a set of candidates, together with what it produced and the evidence of how it decided.

A construction conforms when all of the following hold:

- it discharged every obligation of §5;
- it determined admissibility without executing anything;
- it refused instead of repairing;
- it left no declared outcome of a reachable step without an answer;
- where it refused, it left evidence and no usable authorized representation;
- it verified what it carried against what it determined;
- it can be reproduced from the same declarations to the same identity.

**Reproducibility is the demonstration that covers the most.** Suppose a construction yields the same
identity from the same declarations, in a different place, at a different time, by a different
party. That comparison shows reproducibility under those changes (GC-9). It cannot rule out an undeclared
input that both constructions shared. To establish GC-10, examine every path by which an input could enter
(Conformance Model §7.2).

The Conformance Test Specification sets out how to test this and the
remaining obligations.
