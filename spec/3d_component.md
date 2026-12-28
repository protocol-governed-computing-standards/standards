# Component

## 1. Scope

Somewhere, real code or a real person does the work. This document specifies how a governed system uses
that work and stays in control of it.

| Question | Where to look |
|---|---|
| What does the system know about a component? | §§2–4, its contract |
| Which components may change the world? | §5, effects |
| How does a name become a real component, and why trust it? | §6, the realization binding |
| What does a contract leave unproved? | §7 |
| When may one component replace another? | §8 |
| Does a component carry any authority? | §9 |

**Example (informative).** The applicant system needs to check an email address. The *contract* says:
give it a text, and it answers *valid* or *invalid*. The *component* is the program that does the check.
The *realization binding* says which program that is, and why the system trusts it. Execution knows only
the contract. A better program can take over tomorrow, once a new binding says why it is fit.

The Execution Model specifies when a step calls a component. This document prescribes **no form for the
component**. It may be local code, a remote service, a hardware function or a manual procedure.

This document introduces the terms **effecting**, **non-effecting**, **non-deterministic** and **basis
of fitness**, and refines **component contract**, **component** and **binding**. The Conceptual Model,
the PGC Model or Parts II–III defines every other term it uses.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. A contract and a component

A **component contract** is the declared interface of one unit of work. A **component** does that work.

```
component contract     what is declared    governed, and known to execution
        │  realization binding
component              what does the work  known to execution only through the contract
```

**To the governed system, the contract is everything.** A system's declarations reach exactly to the
contract and stop there.

## 3. The contract

A **component contract** declares:

| Declares | Meaning |
|---|---|
| **inputs** | what the component requires, and in what form |
| **outputs** | what it produces on each outcome |
| **outcomes** | the closed, enumerated set of results it may report |
| **effect disposition** | whether it may produce effects beyond governed state (§5) |
| **determinism disposition** | whether its declared inputs determine its result (§5.3) |

All five declarations are closed. The contract declares the complete interface and disposition that
matter to execution. The set of possible values may still be unbounded, as long as the contract states
what it accepts.

### 3.1 The contract is the entire interface

**Execution knows the contract and nothing beneath it.** It does not know what the component means,
how it is realized, what it does internally or what it costs. It knows only that the component
takes these inputs and reports one of these outcomes.

This ignorance is deliberate. An agent that knew more could act on what it knew. It would then originate
behavior (AI-1, RT-1).

A contract realized by a **declared composition** (Execution Model §9) does not hide that composition.
The composition is governed structure, and execution traverses it. Beneath it lies one component for
each contract that its composed steps call.

### 3.2 Outcomes

A contract's outcomes are the **only** thing traversal routes on (EX-2). Consequently:

- The outcome set MUST be closed and enumerated. "Whatever the component returns" is not an
  outcome set.
- **A contract declares failure outcomes alongside successes.** A component that can fail declares
  how. The workflow routes each failure like any other outcome (EX-6).
- A component that reports something outside the set has violated its contract. Execution refuses
  and MUST NOT route on it (EX-5). **The undeclared value does not thereby become an extra outcome.**
  Only declaration extends an outcome set. A returned value never does.
- **A composed step answers for every outcome of the contract it dispatches.** Its continuations
  cover the outcome set that contract declares. A subset declared beside it does not narrow that
  set. Two declarations of one outcome set can disagree, and only the dispatched contract's
  declaration governs (CP-13).
- **An outcome named for refusal is a declared result, not a governance refusal** (Execution Model
  §4.4, EX-16). A contract that names one carries the distinction explicitly and does not rely on
  the word. What the component reported about its own subject matter is not a determination that
  the component could be reached.

## 4. Inputs and outputs

- A component receives its inputs through declared references resolved before dispatch (EX-7). It
  MUST NOT reach for anything else: not context, not environment, not ambient state, and not the
  identity of whatever invoked it.
- A component's outputs MUST conform to what its contract declares for the outcome reported (EX-12).
  Execution may route an output. It may not redefine one.
- **A component's only channel to execution is its declared outcome and outputs.** It has no side
  channel, no out-of-band signal, and no shared location for conveying governed information the
  contract did not declare. What a component does internally is its own business.

## 5. The effect distinction

Every component declares whether it may produce effects beyond the governed state of the system.
The distinction is **enforced, not conventional**.

### 5.1 Non-effecting components

A component declared <a id="term-non-effecting"></a>**non-effecting** produces no effect beyond returning its declared outputs.

- It MUST NOT write governed state, reach an external system, or produce any governed or external
  effect other than returning its declared outputs. Incidental consequences of computing, such as
  time taken and resources consumed, are not effects in this sense.
- **It MUST NOT invoke an effecting component**, directly or transitively. A non-effecting
  component that can reach an effect through another component is effecting, and its declaration
  is false.
- It MAY invoke other non-effecting components.

Without the word *transitively*, one more hop would reach any effect.

### 5.2 Effecting components

A component declared <a id="term-effecting"></a>**effecting** may produce effects beyond returning its declared outputs. Every
effect it may produce is within what its contract declares.

**The set of effecting components is the system's entire governed mutation surface.** There is no
implicit write path and no incidental output. Effects reach the world only through declared effecting
components (EX-10).

So a system can answer the question *what can you do to the world?* Records & Transactions §8 specifies
what happens when nobody knows whether an effect took place.

### 5.3 Non-deterministic components

A component is <a id="term-non-deterministic"></a>**non-deterministic** when its declared inputs do not determine its result. It reads
a clock, draws a random value, or asks something outside the governed system. Its contract MUST
declare that it is non-deterministic.

- Each result it produces is a **captured input** (Conceptual Model, *captured input*). The system
  MUST record the result once, where the component produces it, before anything consumes it.
- Its result and its outcome select no route. A deterministic step must judge the result first
  (EX-17).
- The non-deterministic disposition is independent of the effect disposition. A non-deterministic
  component may be non-effecting, such as one that reads a clock.

A contract that declares a component deterministic makes a claim that substitution can test (§8). A
component whose result varies for the same inputs breaks that claim.

## 6. Binding

A **realization binding** ties a contract to one component. It belongs to the category *Binding*
(Governance Semantic Ontology §3.1).

- A system MUST declare each binding. Execution never reaches a component by discovery, naming convention,
  location, or registration that happened at load (AI-12, AI-2).
- A binding MUST resolve before the component is dispatched (AI-5). An unresolved binding at
  execution is a refusal. It is the signature of a construction that did not complete.
- **A binding carries no semantics.** It says which component meets a contract. It never modifies,
  extends, narrows or reinterprets what the contract declares. A binding that changes a contract's
  meaning is an undeclared amendment to governance.
- A contract MAY have different bindings in different systems, or over time. A change of binding is a
  governed transition.

### 6.1 Why the component is fit

A component is fit when it meets its contract and every obligation that comes with it: its effects,
its recovery after a failure, its cost and its evidence. The <a id="term-basis-of-fitness"></a>**basis of fitness** gives the grounds
for relying on the component to meet one of these. The binding states a basis for each. The basis is
one of two things.

| Basis | States |
|---|---|
| **A passed check** | which check ran, on which component and which contract |
| **A trust decision** | who decided, by what authority, what it covers and when to look again |

A component that cannot reach the network needs no test to show that it stays off it. So show an
obligation by structure where possible, and by testing where not.

The binding also states what the component costs to run. The system can then stop a run that goes past
its bound.

### 6.2 One component for each call

Each call has exactly one component in effect. A profile may allow several components for one contract,
such as one for each type of processor. The choice then rests on declared facts about the place. It
never rests on the content of the request, because that choice would be a business decision. Evidence
names the component that ran.

A place outside the system's own environment is an outside system. A protected value that goes there is
disclosed (Evidence, Attestation & Provenance §13).

## 7. What the contract bounds — and what it does not

If components are ordinary code, has behavior simply moved *into* the code? The answer has three parts.

**First, the contract bounds the shape.** The contract declares inputs, outputs, outcomes and effect
disposition. A party determines conformance to them, and never assumes it. A component cannot widen its
outcomes, reroute execution, produce an undeclared effect, or reinterpret what it was asked for.
Whatever it does, it does inside those bounds.

**Second, the contract does not establish that the component is correct.** A component can satisfy
its contract completely and still compute the wrong thing. **This residue is real, and this document
does not close it.** No declaration of shape can determine that an implementation computes what was
wanted.

**Third, no *ungoverned* behavior survives in the gap.** The component contributes effort, not
authority. It cannot change what may be reached, what may follow, what may be affected, or what the
system may become. Construction settled all of that upstream. The residue is a question of
correctness. A party judges correctness by validating a realized system against **declared intent**.
Something other than dispatch makes that determination.

A reader who believes that the contract implies correctness will stop looking for whatever checks it.

## 8. Substitutability

**One component may replace another when it meets the contract and every obligation of the binding.** A
matching interface alone is insufficient (Conceptual Model, *component contract*). Execution then cannot
tell the two apart.

- Two components of one contract MUST produce the same declared outcome and the same governed
  outputs for the same inputs. Otherwise at least one does not satisfy the contract. For a
  non-deterministic component, the comparison holds the captured inputs constant (§5.3). Observational
  content that is not a governed output may differ without violating the contract. Examples are a
  measurement, a generated identifier, and a reading taken at the moment of execution.
- Replacing a component MUST NOT change any governed consequence, and MUST NOT require a change to any
  declaration but the binding.
- A component MUST NOT be depended upon for anything its contract does not declare. Code that
  relies on a component's incidental behavior has taken a dependency that the governed system does
  not carry and cannot honor.

Substitutability is not a convenience. It is the observable form of the claim that behavior lives in
the declarations. If swapping a component changed something governed, behavior was living in the component.

## 9. Components carry no authority

A component contract is a declared artifact, governed as any other artifact is. It has an identity,
a declared classification, a closure, and obligations that apply to it.

- **A component is not a source of authority.** It performs work. It does not determine what may be
  done (GO-8). A component whose invocation confers permission has become a governing element nobody
  declared.
- **Invocability is not permission.** A component that exists and can be reached is not thereby open to
  a given principal, interaction or state (AI-18). The governance applicable to that determination
  decides whether it may be reached. The component's presence does not.

## 10. What a component is not

- **Not a function.** A function is one way to realize a contract. Nothing about a component
  requires local invocation, synchronous return or a single address space.
- **Not a service.** A service is another way. Nothing requires remoteness, a network or an
  independent lifecycle.
- **Not a plugin.** A component is declared and bound, not discovered and loaded. The difference is
  whether something admitted it.
- **Not an extension point.** Adding a component extends what a system may do only through
  declaration and admission. A component placed where something will find it extends nothing.

## 11. What this document does not specify

- **How a component is realized**, in what language, on what substrate, or with what lifecycle.
- **How a contract is expressed.** Any form serves that closes inputs, outputs, outcomes and effect
  disposition.
- **What outcomes a system's contracts declare.** A profile selects an outcome vocabulary.
- **How correctness is validated.** The residue of §7 is judged against declared intent, elsewhere.
- **What kinds of component a system distinguishes** beyond the effect disposition this document
  requires. A profile may distinguish more. It may not collapse this one.

## 12. Normative invariants

- **CP-1.** A component MUST be reachable only through its declared contract (§3.1).
- **CP-2.** A contract MUST declare closed sets of inputs, outputs, and outcomes, and MUST declare its
  effect disposition (§3).
- **CP-3.** Execution MUST NOT depend on anything beneath a contract (§3.1).
- **CP-4.** A result that is not a declared outcome MUST NOT be routed on (§3.2).
- **CP-5.** A component MUST NOT acquire inputs other than through declared references (§4).
- **CP-6.** A component MUST NOT communicate with execution other than through its declared outcome
  and outputs (§4).
- **CP-7.** A non-effecting component MUST produce no effect and MUST NOT invoke an effecting
  component, directly or transitively (§5.1).
- **CP-8.** Every effect a system produces MUST pass through a declared effecting component (§5.2).
- **CP-9.** A system MUST declare each binding, and the binding MUST resolve before dispatch. It MUST
  NOT alter what the contract declares (§6).
- **CP-10.** A component MUST replace another only where it meets the contract and every obligation of
  the binding. The replacement MUST NOT change a governed consequence, and MUST NOT require any
  declaration but the binding to change (§8).
- **CP-11.** A component MUST NOT be a source of authority, and its reachability MUST NOT constitute
  permission to reach it (§9).
- **CP-12.** A contract MUST declare whether its component is non-deterministic. The system MUST
  record each result a non-deterministic component produces as a captured input, before anything
  consumes it (§5.3).
- **CP-13.** A composed step MUST declare a continuation for every outcome its dispatched contract
  declares. The set it answers for MUST be the dispatched contract's declared outcome set, not a
  subset declared beside it (§3.2).
- **CP-14.** Each call MUST have exactly one component in effect. Where a profile allows several, the
  choice MUST rest on declared facts about the place, and MUST NOT rest on the content of the request
  (§6.2).
- **CP-15.** A realization binding MUST state the component's cost and its basis of fitness for each
  obligation. The basis MUST show what the binding claims (§6.1).

## 13. Conformance

The conformance subject of this document is a **component with its contract and its binding**. It
conforms when all of the following hold:

- its contract closes what §3 requires;
- its binding is declared and resolves before dispatch;
- its binding states a basis of fitness for each obligation;
- it reports only declared outcomes and produces only effects its disposition permits;
- nothing about it is reachable or dependable except through the contract.

**The effect disposition is the claim most easily made falsely.** A non-effecting declaration is
satisfied on every run that does not take the effect path. Observed runs do not establish the
disposition. The absence of any reachable path from the component to an effect, direct or
transitive, establishes it.

The Conformance Test Specification sets out how to test that.
