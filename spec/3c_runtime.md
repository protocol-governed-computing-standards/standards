# Runtime

## 1. Scope

The **runtime** is the agent that performs execution. Whoever builds one is tempted to make it clever.
This document says what it may decide, and above all what it may not.

| Question | Where to look |
|---|---|
| What defines a runtime? | §2, its limits |
| What does it take in, and what must be ready first? | §3 |
| What may it decide, and what never? | §§4–5 |
| What must it produce? | §6 |
| What if the declarations have no answer? | §7, refusal |
| Can an operator stop something at once? | §7.2 |
| Why keep it so limited? | §§8–10 |

**Example (informative).** A request to accept an applicant arrives. The runtime may choose which
processor runs it and when. It may not choose what happens to an applicant whose state the workflow
never mentions. There it refuses. The same runtime could run a hospital's system tomorrow, unchanged.

The Execution Model specifies what execution is. The Snapshot Standard specifies what the runtime
consumes. The Component Standard specifies the units it calls. Evidence, Attestation & Provenance
specifies what it records.

**A runtime is a role, not a component.** Nothing here requires a program, a process, a service, a
language, or a count of any of them. A realization satisfies this document by what its execution
agency does and does not do, however that agency is organized.

This document introduces the terms **governed decision** and **mechanism decision**. The Conceptual
Model, the PGC Model or Parts II–III defines every other term it uses.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. The runtime is defined by what it may not do

Most specifications say what an agent can do. This one says what a runtime **cannot** do.

A runtime:

- holds no domain meaning;
- decides no question of admissibility, and never decides what governs;
- adds nothing to the representation it executes;
- originates no governed behavior.

**The exclusions set the boundary. The obligations in this document set the permitted role within it.**
It permits anything it neither excludes nor obliges, because such a thing cannot matter (§4).

## 3. What a runtime consumes

A runtime receives only the governed inputs the applicable standards define. At present those are:

| Input | What it is |
|---|---|
| **an accepted snapshot** | the governed representation, verified before use (§3.1) |
| **an interaction** | what is presented for execution, in canonical form |
| **governed state** | the state the snapshot declares, as it currently stands |

**It receives nothing else.** It receives no configuration, no environment and no defaults. It
receives nothing carried over from a previously accepted snapshot, and nothing discovered where it
happens to run (SN-10, AI-12). The requirement is the exclusion, not the count of inputs: **every
source of behavior that reaches execution is declared.** A later standard may define a further
governed input. Only inputs that some standard defines may reach the runtime.

### 3.1 Acceptance is the runtime's obligation

A runtime MUST establish the acceptance conditions of the Snapshot Standard **before executing
anything against a snapshot**. Those conditions are integrity, identity, totality and claimed
profile. The runtime MUST refuse the snapshot whole where any condition fails.

Two consequences follow:

- **Verification precedes the first execution, not the first failure.** Suppose a runtime verifies
  lazily, or verifies a constituent only when it first reaches for it. It has then executed against
  unverified content, and it cannot say afterwards what it executed.
- **Acceptance is not a load.** The runtime performs acceptance as a determination against the
  Snapshot Standard's conditions. A runtime that loads a snapshot and reports nothing has made no
  determination anyone can check. Evidence, Attestation & Provenance owns how a runtime evidences
  that determination.

After acceptance, the runtime treats the snapshot as immutable for as long as it executes against
it. A runtime MUST NOT modify, extend, annotate, or repair an accepted snapshot.

### 3.2 Ready before the first request

A snapshot declares the governed state its runs need. That state must exist in the declared form before
any run relies on it. So a runtime establishes three things before it takes its first interaction:

- the store holds each record type as the snapshot declares it (Records & Transactions §10);
- each binding resolves to its real thing;
- the means to record evidence and to recover from a crash work.

A system with zero records can be ready. A system with one missing record type is not, and the runtime
refuses every interaction.

## 4. What a runtime may decide

A runtime necessarily decides things. It schedules, allocates, orders and places. A standard that
claimed the runtime decides nothing would be false, and someone would exploit the falsehood.

The line is exact:

> **A runtime may make a decision if and only if varying it cannot vary any declared governed
> consequence.**

A <a id="term-mechanism-decision"></a>**mechanism decision** is a choice among alternatives that all leave every declared governed
consequence the same. A <a id="term-governed-decision"></a>**governed decision** is a choice that can vary one of them, and a runtime
makes none (§5).

A runtime may make these decisions, because none of them can change what the snapshot determines:

- when work is scheduled, and how long it takes;
- how resources are allocated, and how much;
- where a step is performed, and on what substrate;
- how the runtime internally represents or retains what it has read from the snapshot;
- the order in which it performs steps that the declarations state are independent;
- how many executions proceed concurrently.

The test is not whether a decision is small, or whether it is internal. **The test is whether a
different choice could produce a different governed consequence.** If it could, the decision belongs
to the declarations. A runtime that takes it has taken authority it does not hold, however reasonable
the choice was.

## 5. What a runtime must not decide

A runtime MUST NOT determine:

| It must not decide | Because that belongs to |
|---|---|
| whether something may exist or be admitted | the governance declarations, realized by construction |
| which step follows a step | declared routing |
| what an outcome means, or which outcome obtained | the component's contract |
| whether an obligation applies to a subject | the governance closure |
| what governed state may become | the declared transition |
| whether to proceed where the declarations do not answer | nothing — it refuses (§7) |

It may not decide any of these *partially* either. Examples of partial decisions:

- supplying a default where a declaration is silent;
- selecting among candidates where a reference is ambiguous;
- choosing an interpretation where a value is unexpected;
- retrying where an outcome was not routed.

**Each of these is a governed decision that looks like an implementation detail.** Each is a point
where behavioral authority re-enters a system that was otherwise governed.

## 6. What a runtime must produce

- **The governed consequences the snapshot determines** for the interaction presented, and nothing
  beyond them.
- **Evidence** adequate to establish what was determined and what occurred (SM-8). The evidence
  includes the path taken, sufficient for the path check of Execution Model §12.
- **A refusal, evidenced**, wherever it refuses (§7).

A runtime MUST NOT produce effects the declarations did not establish, and MUST NOT withhold evidence
of effects it did produce. A runtime that produced an effect it cannot account for has placed
something outside governance, whether or not the effect was desirable.

## 7. Refusal is the runtime's one enforcement function

Where the declarations do not answer, the runtime **refuses**. This is the only enforcement function
it performs, and it performs it by declining, not by deciding. It enforces a boundary. It does not
exercise governance. The runtime governs nothing. Where nothing governs, it declines to act by
refusing.

Refusal does not originate behavior. It is the **enforcement of the declarations' boundary**. Where
the declarations answer, the runtime realizes. Where they do not, it refuses. In neither case does
it choose an outcome.

### 7.1 The runtime applies rules. It never chooses them

**Two acts are distinct, and only the second belongs to the runtime:**

| | The act | When | By what |
|---|---|---|---|
| **establishing what governs** | deciding which closure applies, under what authority, composing how | before sealing, at construction | governance (Governance Closure & Authority §10.1) |
| **applying it** | evaluating a sealed assertion against the sealed declarations, and refusing where it is unsatisfied | at execution | the runtime |

A runtime evaluates. **It does not decide what it evaluates, or what follows if the answer is no.**
Construction settled and sealed both before it ran. An evaluation of an already-determined
obligation originates nothing. Run it twice against the same sealed representation and the same
governed state, and it yields the same answer. The runtime supplies no part of that answer.

A party can check the distinction. **A runtime that could have refused differently has decided what
governs.** It could have done so by consulting anything not in the snapshot, by resolving an ambiguity
the declarations left, or by selecting among applicable obligations. It then broke SN-10 and RT-6. A
runtime that could only have refused as it did has applied an obligation.

A runtime MUST refuse, and MUST NOT improvise, default, degrade, retry, or continue, on:

- a snapshot that fails acceptance (§3.1);
- a reference that does not resolve;
- an outcome for which no routing is declared;
- a result that is not a declared outcome of the contract that produced it;
- an obligation, applicable and evaluated, that is not satisfied;
- any condition the declarations do not cover.

**A runtime with a recovery path nobody declared has a second, undeclared runtime inside it.** That
second runtime governs the cases that matter most.

### 7.2 An operator's stop

Sometimes a workflow or a component must stop at once, before a new release can arrive. A system may let
an operator stop it. The system declares the stop as an operation, with the role that may use it. So a
stop is a governed input, and it acts at the next start and the next commit.

- **A stop only narrows.** It starts nothing, permits nothing and replaces nothing.
- **It loses nothing.** A request to a stopped workflow fails and may be tried again. Its deliveries wait.
- **It leaves evidence:** who stopped what, when and why.
- **It ends.** When the operator lifts the stop, the snapshot applies again as before.

Other permissions end in their own ways:

| What ends | Takes effect |
|---|---|
| The proof of who a principal is | at once |
| A role holding | at the next start (Governance Closure & Authority §3.8) |
| A consent | at the next start or commit, and within the age limit of each local copy |
| A grant or a binding | when a new snapshot takes over |

### 7.3 What the runtime tells a caller

**The runtime tells a caller only what a restart cannot take back.** "Accepted for processing" means
that the request will survive a crash. "Done" means that the changes, the outcome and the event will.

## 8. Deliberate incapability

A runtime's ignorance is a **property**, not a limitation to engineer around.

The same agency executes a governed system of any domain. The declarations differ. The runtime does
not. Because it cannot tell one domain from another, it is substitutable, its behavior is
examinable, and it is small enough to reason about.

It is also a security property, and the strongest one available here: **anything a runtime cannot
use as a source of governed behavior cannot become an authority path through it.** A runtime with no
routing logic of its own cannot be manipulated into an alternate route. A runtime with no
interpretation path for unstructured input gives nobody a way to inject behavior through it. Nobody added
these as defenses. They are authority paths that nobody ever built (AI-1, and Architectural
Invariants §9, *security by construction*).

This is a claim about governance surface, not about implementation soundness. A runtime still
suffers the ordinary failures of any built thing: resource exhaustion, memory faults, defects. What
it is free of is an attacker reaching *behavioral authority* through it, because no path exists by
which behavior enters.

Every power given back to a runtime returns surface to an attacker and authority to the engine.
That includes every convenience, every helpful default and every "just in case" fallback.

## 9. Carrying nothing forward

A runtime **carries no behavioral state between executions or across snapshots.**

- It MUST NOT adapt, learn, tune, or accumulate anything that changes a governed consequence.
- It MUST NOT retain anything from a previously accepted snapshot that affects execution against the
  current one.
- It MUST NOT consult evidence of earlier executions in determining a present one (AI-15).

An optimization that cannot change a governed consequence is a mechanism decision, and it is
permitted (§4). An optimization that can is a governed decision, and it is forbidden, however small
the effect. A runtime whose behavior depends on what it has seen before is not deterministic with
respect to the governed execution model. Its executions are no longer functions of the snapshot.

## 10. Multiplicity and substitutability

**One snapshot, many conforming runtimes.**

- Any conforming runtime executing a given snapshot against given inputs and initial state, subject
  to the same declared external interactions, produces the same governed consequences (SN-11).
- A runtime MAY be replaced entirely, with a different implementation, language or substrate,
  without any governed consequence changing.
- Conversely, **declarations may change entirely while the runtime stays the same**. The runtime
  holds no domain meaning to update.

This is the practical form of the whole arrangement. Behavior lives in what travels, so whatever
executes it is replaceable. The governed system outlives any particular agent that ran it.

## 11. What a runtime is not

- **Not an orchestrator.** It does not arrange work. It traverses declared structure.
- **Not a framework.** Nothing extends it with domain behavior. A runtime with an extension point
  through which undeclared governed behavior can enter has an ungoverned path into execution.
  Extensions that carry no governed behavior are mechanism, and this rule does not exclude them.
  Examples are a storage engine, a hardware adapter and a transport binding.
- **Not a policy point.** Governance is in the snapshot. A runtime that carries policy carries
  governance nobody declared and no closure supplied.
- **Not a place for correctness.** Whether a component computes the right answer is not the
  runtime's question, and cannot be. The runtime dispatches against contracts and knows nothing
  beneath them.

## 12. What this document does not specify

- **The internal organization of the agent.** Components, processes, threading, memory and
  concurrency mechanism are unconstrained.
- **The component interface.** The Component Standard owns what a contract is, and how a
  component is bound and invoked.
- **The evidence format.** Evidence, Attestation & Provenance owns what evidence must establish.
- **The interaction boundary.** The Governed Interaction Boundary owns how an interaction reaches the
  runtime in canonical form.
- **Performance.** Nothing here constrains speed, throughput or resource use. A realization may
  trade none of this document away to obtain them.

## 13. Normative invariants

- **RT-1.** A runtime MUST originate no governed behavior, hold no domain meaning, decide no question of
  admissibility, and add nothing to the representation it executes (§2).
- **RT-2.** A runtime MUST consume only an accepted snapshot, an interaction, and declared governed
  state (§3).
- **RT-3.** A runtime MUST establish every acceptance condition before executing against a snapshot,
  and MUST refuse the snapshot whole on any failure (§3.1).
- **RT-4.** A runtime MUST NOT modify, extend, annotate, or repair an accepted snapshot (§3.1).
- **RT-5.** A runtime MAY take a decision only where varying it cannot vary a governed consequence
  (§4).
- **RT-6.** A runtime MUST NOT supply a default, select among ambiguous candidates, interpret an
  unexpected value, or retry an unrouted outcome (§5).
- **RT-7.** A runtime MUST produce the governed consequences the snapshot determines and nothing
  beyond them (§6).
- **RT-8.** A runtime MUST evidence every determination it makes, including every refusal (§6, §7).
- **RT-9.** A runtime MUST refuse wherever the declarations do not answer, and MUST NOT improvise,
  default, degrade, or continue (§7).
- **RT-10.** A runtime MUST NOT carry behavioral state between executions or across snapshots. It
  MUST NOT consult prior evidence in a present determination (§9).
- **RT-11.** A runtime MUST NOT expose an extension point through which domain behavior enters
  execution (§11).
- **RT-12.** Replacing a conforming runtime with another MUST NOT change any governed consequence
  (§10).
- **RT-13.** A runtime MUST NOT establish what governs a subject. It MUST evaluate obligations
  already determined and sealed, and MUST refuse rather than resolve what they leave open (§7.1).
- **RT-14.** A runtime MUST refuse every interaction until its governed state, its bindings and its
  means of evidence and recovery are as the snapshot declares (§3.2).
- **RT-15.** An operator's stop MUST only narrow what a system does, and MUST leave evidence (§7.2).
- **RT-16.** A runtime MUST report to a caller only what survives a restart (§7.3).

## 14. Conformance

The conformance subject of this document is a **runtime**: the execution agency of a governed
system, however organized.

A runtime conforms when all of the following hold:

- it consumes only what §3 permits;
- it verifies before executing;
- it takes no decision that could vary a governed consequence;
- it produces the consequences the snapshot determines, together with evidence of them;
- it refuses wherever the declarations run out.

**Substitution, not inspection, establishes two properties:**

- A runtime holds no domain meaning if it executes a snapshot from a different domain unchanged.
- A runtime originates no behavior if another conforming runtime reaches the same governed
  consequences from the same snapshot.

Neither property is visible from one runtime's behavior on one snapshot. That is exactly where a
runtime that has quietly gained authority looks most correct.

The Conformance Test Specification sets out how to test these properties.
