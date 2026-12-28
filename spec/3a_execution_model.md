# Execution Model

## 1. Scope

A run carries out one workflow. This document specifies what a run may do, and what anyone can conclude
from it.

| Question | Where to look |
|---|---|
| What is a run, in terms of the PGC Model? | §2 |
| Who decides what happens next? | §3, traversal |
| What does a step report, and what if it fails? | §4, outcomes |
| Where do a step's inputs come from? | §5 |
| How does a run change records or the world? | §§6–7 |
| What is an event? | §8 |
| Can a workflow contain other work? | §9, composition |
| What if the declarations have no answer? | §11, refusal |
| How do we check a run afterwards? | §12 |

**Example (informative).** The workflow that accepts applicants has three steps.

> 1. Check the inputs. The step reports *passed* or *failed*.
> 2. Read the applicant. The step reports *found* or *not found*.
> 3. Move the applicant to *accepted*. The step reports *updated* or *not pending*.
>
> For each outcome, the workflow already states the next step or the end. The run reads that route and
> follows it. Nobody decides the route while the run is under way.

This is the first document of Part III. The others build on it:

- the Snapshot Standard specifies what execution consumes;
- the Runtime Standard bounds the agent that performs it;
- the Component Standard specifies the units of work that steps call;
- Evidence, Attestation & Provenance specifies what a run must record;
- Records & Transactions specifies what a run changes;
- Interaction specifies how a run starts.

This document assumes no process, machine, scheduler, network or number of nodes.

This document introduces the terms **traversal**, **routing**, **outcome vocabulary**, **declared
composition** and **continuation**, and refines the Conceptual Model's **step**. The Conceptual Model,
the PGC Model or Part II defines every other term it uses.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. Execution as a governed transition

Execution is the PGC Model's transition schema applied to one subject:

| | In execution |
|---|---|
| `S` | the governed state under a sealed representation |
| `π` | an interaction presented to the system, with the captured inputs its execution records |
| `C` | the closure the sealed representation supplies for that interaction |
| `S′` | the governed state after |
| `ε` | the evidence of what was determined and what occurred |

Everything the PGC Model requires of a governed transition holds here without amendment:

- determination precedes effect;
- the determination evaluates every rule the closure supplies;
- a refused interaction leaves no residue;
- every determination produces evidence.

**Execution adds no semantics of its own.** It is the same determination, over a different subject.

## 3. Traversal without decision

<a id="term-traversal"></a>**Traversal** is the execution of a declared workflow structure. The system admits an interaction. It
then follows the workflow step by step. Each step calls one operation. State changes and effects occur
as declared, and the system writes evidence. No step invents behavior.

*Refining the Conceptual Model's* **step**: within a run, a step is the unit traversal advances through,
and the position from which it calls one operation. The Conceptual Model states what a step is.
Execution adds where a step comes from: a step is a position the sealed representation carries, and it
stays fixed for the duration of the run (§3.2).

```
sealed representation  →  workflow  →  step  →  declared operation  →  outcome
```

The path taken is **a reading of the declarations, not a computation over them**.

### 3.1 What this means precisely

"Declarative execution" does not mean that a system is configured rather than coded. It means that
**no step of execution originates behavior**:

- execution evaluates only branches the declarations settled;
- execution plans, generates and extends no structure;
- execution infers no meaning from a value, a name, a context or a caller;
- no default supplies what a declaration omitted.

Each step faithfully realizes behavior already determined (AI-1).

**A step may compute. It may not invent rules.** A component may compute whatever its contract requires.
That includes which of its declared outcomes obtains. The declarations supply the rules for that
computation and the routing that follows it.

### 3.2 Routing is data

A workflow is a **governed structure of steps**. <a id="term-routing"></a>**Routing** is the declared mapping from each
outcome of a step to what follows it. Traversal advances by *declared routing*. A step completes and
reports one of its enumerated outcomes. That outcome selects the next step, by routing settled before
execution began.

**Execution reads where to go. It never decides.** So the sealed representation determines a run, and
the engine does not.

- Routing MUST be resolvable from the sealed representation alone.
- An executing agent MUST NOT compute routing from a payload, an environment, an accumulated state,
  or the identity of a caller.
- An executing agent MUST NOT add, remove, or reroute a step during a run (AI-11).

### 3.3 What a step may call

Each step resolves to **one** operation. The profile states which forms of call its platform admits.
Common forms are:

- a component contract, which computes something or acts outside the system (Component Standard);
- a state operation, which reads or changes a record (Records & Transactions §4);
- a service request, which asks another member (Composition & Federation §7.3).

### 3.4 What a workflow takes in

**A workflow takes only the inputs it uses.** Each input serves a decision, a change or a computation of
that workflow. An input that serves none only collects facts about people. An optional input states the
value it has when it is empty.

**A workflow that changes an existing record names that record in an input.** The system then knows,
before the run starts, which record the run concerns. It can keep runs on that record in order.

## 4. Outcomes

An **outcome** is one of the enumerated results a step's contract declares. The set of outcomes a
contract declares is its <a id="term-outcome-vocabulary"></a>**outcome vocabulary**, and that set is closed.

### 4.1 Outcomes are the only routing signal

Traversal advances on outcomes and on nothing else. Execution MUST NOT route on a returned value, an
error class, a state inspection, or anything a contract did not declare as an outcome.

A conforming component produces only outcomes its governing contract declares. A realization can
still produce a result that is not a declared outcome. That is why refusal exists. When it happens,
the execution is non-conforming, and execution **MUST NOT route on that result**. Three things are
distinct here and MUST stay so:

- what the declarations permit;
- what a realization actually produced;
- what execution must do when the second departs from the first.

**The obligation falls on the second and third, never on the first.** No obligation of this family
forbids a realization from *producing* an undeclared result. Nothing could enforce that, and an
obligation nothing can refuse is not in force (EN-1). The family forbids **admitting** one. To admit
one means routing on it, recording it as an outcome, letting an effect follow from it, or treating it as
anything but the occasion for refusal. **Execution must detect an undeclared result. It must not
tolerate one.** A realization that could not detect it could not refuse it either.

### 4.2 Failure is a declared outcome

**The negative path is as declared as the positive one.** A component that can fail declares its
failure outcomes alongside its successes. Construction settles the routing for each before execution.

Many systems invent retries, fallbacks and defaults at the moment of need. In a governed system, each of
those is a declared outcome with declared routing. **A recovery path nobody declared is behavior nobody
governed.**

### 4.3 An unrouted outcome is a refusal

When a step reports an outcome for which the traversal declares no routing, execution **refuses**.
It MUST NOT select a default path, halt silently, or treat the absence of routing as completion.

An unrouted outcome means the declarations are incomplete for a case that arose. That is a finding
about the declarations, and refusal is what makes it one.

The rule holds at every level of a declared composition (§9). A composed step that reports an outcome
with no declared continuation refuses. It does not proceed to the next composed step.

Construction refuses such declarations before execution (Governed Construction §7.1). This refusal
stays in place as the safeguard for any case construction did not reach.

### 4.4 An outcome named for refusal is not a refusal

A profile or a contract chooses its outcome vocabulary (§14). Either one may name an outcome
`refused`, `denied` or `rejected`. **Such an outcome is a declared result of a component. It is not
a governance refusal, and a system MUST NOT conflate the two.**

| | What happened | What follows |
|---|---|---|
| **a governance refusal** (Enforcement & Refusal §6) | a proposal was not permitted | nothing proceeds; the refusal is evidenced with what refused it, under what closure and authority (EN-8) |
| **an outcome named for refusal** | the component completed and reported a declared result | traversal routes on it like any other outcome, and something proceeds |

EN-8 requires a refusal to establish **that nothing proceeded**. An outcome exists to be routed on, and
routing is proceeding. Suppose a realization treats a routed outcome as discharging a governance
refusal. It has then recorded that nothing proceeded while something did. A party checking the evidence
cannot tell which happened.

So a contract or profile that uses such a name carries the distinction explicitly:

- the outcome is the component's report about its own subject matter;
- the refusal is a determination about whether the component could be reached at all;
- no evidence of the first is evidence of the second.

**Where a name cannot carry the distinction, change the name.** The family reserves no outcome names,
and it does not need to. This section fixes what a name may not do, whatever the name is.

### 4.5 A captured input is judged before it routes

A non-deterministic component produces a captured input (Conceptual Model, *captured input*).
**Neither the captured input, nor the outcome of the component that produced it, may select a
route.** Traversal reaches routing through a deterministic step that evaluates the captured input
and reports one of its own declared outcomes.

- A step that dispatches a non-deterministic component MUST have one declared continuation. Its
  outcome selects nothing.
- Where the non-deterministic component fails to produce a value, execution refuses (§11). It does
  not route on the failure.
- The system MUST record the captured input before anything consumes it (Component Standard §5.3).

The rule keeps routing where §3.2 puts it. Every route still follows a declared outcome of a
deterministic determination. A non-deterministic value may influence a route only after a
deterministic step has judged it, and the judgement is what the route follows.

## 5. Inputs and resolution

A step receives its inputs through **declared references**, resolved against results the traversal
has already produced.

- A step MUST NOT search for its inputs, infer them from context, or select among candidates.
- Every reference a step depends on MUST resolve before that step is dispatched (AI-5).
- An unresolvable reference during execution is a refusal. It is the observable signature of a
  construction that did not complete.

## 6. Governed state

**Governance defines state. Execution maintains it.** Declarations settle which entities are stored,
under whose ownership, and which transitions are permitted. Execution does not decide these while
running.

### 6.1 A state transition is declared behavior

A change to governed state is governed exactly as control flow is. When a step writes, **the
write performed, the location targeted and the conditions permitting it were all determined before
execution began.**

Execution does not decide *that* the state changes, or *how*, any more than it decides which step
comes next. It realizes a transition the declarations already settled.

What a system may become is part of what it may do. So the declarations settle both. Records &
Transactions specifies how one run's changes take effect together.

### 6.2 Ownership

- Every governed store has a declared owner.
- **A system MUST write a governed store only through a declared transition that the governance
  applicable to that store authorizes.** Ownership means the owner controls that authorization. It does
  not give anyone else direct write access. Another subdomain or domain may ask for a change. The owning
  subdomain's workflow then decides it, in a run of its own (RC-2, RC-4). **Nothing gains write authority
  merely by being able to address or access a store** (AI-2).

### 6.3 What a store declares

**A store declares what it holds, so nothing about its contents is left for execution to decide.**

- **A store declares each kind of entity.** A governed store MUST declare each kind of entity it holds,
  with a closed set of typed fields and the fields that identify an entity.
- **An entity keeps its identity.** No transition can change the fields that identify an entity.
  An entity whose identity could change would become a different entity without any declaration
  saying so.
- **A store declares its relations.** A store that relates entities MUST declare each relation. The
  declaration names the two kinds of entity it joins and states its cardinality.
- **A lifecycle is coherent.** Where a store declares the states an entity passes through, every
  declared state MUST be reachable from an initial state. Every state that is not final MUST have a
  declared transition out of it. A state nothing reaches is dead declaration. A state nothing leaves
  traps every entity that enters it.

These are properties of the declarations, so construction can check them before anything runs. A record
type is the declaration of one kind of entity, and Records & Transactions builds on these rules.

## 7. Effects and the mutation boundary

An **effect** is a change that reaches beyond the system's own governed state.

- **The set of ways a system can affect anything is closed and declared** (AI-13). There is no
  implicit write path, no incidental output and no side channel.
- **Execution MUST respect the effect boundary its governing contract declares.** A component
  declared as non-effecting MUST NOT produce an external effect, and MUST NOT reach one indirectly.
  The Component Standard owns which distinctions of component exist, what they are called, and how
  a component declares which one it is. This document specifies only that the declared boundary
  binds execution.

So a system can list everything it can do to the world.

## 8. Events

An **event** records that a declared moment occurred. It is evidential (Governance Semantic Ontology
§4.1), and it governs nothing.

- **An event MUST NOT by itself cause a subsequent execution.** Any subsequent activity MUST arise from a
  declared interaction or from the declared execution structure.
- **Recording an event causes nothing.** A receiver may declare that it waits for an event. That
  declaration is an interaction. It delivers the event to the receiver, and the receiver's own
  governance decides whether a run starts.

The event supplies the occasion and its declared values, which the receiver takes through its start path.
The receiver never reads the sender's trace or evidence to decide what to do (EV-4). Its own declarations
and the current state decide. So a system's history never becomes a rule. Interaction specifies the start
path, the grant and the delivery.

## 9. Composition

- **The governed structure MUST represent any composition, repetition, nesting, or concurrency that
  affects execution before execution begins. The executing agent MUST NOT introduce any of them.** This
  document does not specify how a structure represents these, whether through a step, a declared
  relation or another form.
- **Every level of a declared composition is traversal.** A <a id="term-declared-composition"></a>**declared composition** is a contract
  realized as governed steps, each dispatching a contract of its own. Each composed step is a step.
  It reports one of the outcomes its dispatched contract declares. It advances only by the
  <a id="term-continuation"></a>**continuation** the composition declares for that outcome: the next composed step, an end of the
  composition with a declared outcome, or a route. Every requirement on steps holds at every level
  (EX-18).
- Declarations settle the composition rules before execution. Two workflows are related only when a
  declaration relates them. Running side by side or sharing state does not relate them.
- A step's result MUST conform to the surface its governing contract declares. **Execution may route
  a result. It may not redefine one.**

## 10. Boundary neutrality

**A workflow cannot tell how an interaction arrived, and MUST NOT be able to.**

Execution receives interactions in the canonical semantic form that the applicable interaction boundary
defines. It **MUST NOT vary its behavior according to the transport or arrival mechanism**. The boundary
requires a canonical semantic form. This document does not specify what form it takes. A workflow that
could detect its transport could behave differently per caller. That is origination by another name. It
would make behavior a property of the arrival path, not of the declarations.

The Governed Interaction Boundary owns the mechanics of the boundary. This document specifies that
execution sits *behind* it. The traversal never sees how an interaction was carried.

## 11. Refusal

Execution may meet a case the declarations do not answer: an unresolvable reference, an unrouted
outcome, an undeclared condition, or a violated obligation. Then it **refuses**. It does not
improvise, default or degrade.

Refusal is **the enforcement of the declarations' boundary**. Where the declarations answer, execution
realizes. Where they do not, execution refuses. In neither case does it decide.

## 12. What a run establishes

Execution originates nothing, so a run supports two independent checks. The second is the one that
matters:

| Check | Question | Establishes |
|---|---|---|
| **Result** | does the result conform to what the governing contract declared? | result conformance |
| **Path** | was the path recorded in evidence contained in the sealed representation? | path conformance |

The first check tests the result against its contract. **The second tests the architecture.** It asks
whether the sealed representation permitted what happened. That is a question about governance, not
about the answer produced. A system can produce acceptable results by ungoverned means, and only the
second check detects that.

**Neither check establishes that the result was the right one to want.** Whether an execution solved
the problem it was meant to solve is a judgment against an intent this document does not carry. That
judgment belongs to the mechanism that validates against declared intent, not to execution
semantics.

A party performs both checks against evidence, and need not have observed the run (AI-16).

## 13. Structural independence

Where steps are independent, the declarations state that independence. It is not a scheduling
decision.

- Where a system exhibits concurrency, it **reads that concurrency from the declared structure**. The
  concurrency is not engineered into the agent that performs execution.
- **Executions MUST NOT depend on undeclared ambient state.** Where independence is declared, no
  undeclared shared state or interaction may introduce a dependency between executions. Executions
  may interact through governed state where declarations establish that they do. This rule excludes
  only dependency nobody declared.

This document requires no concurrency and forbids none. It requires that a system declare whatever
independence it exploits. Then a run's meaning does not depend on how much parallelism the substrate
happened to apply.

## 14. What this document does not specify

- **The environment.** Node count, process model, scheduling, distribution and placement are
  unconstrained. A deployment decision changes *where* execution happens. It MUST NOT change what
  execution means.
- **The agent.** The Runtime Standard owns what performs execution and how it is organized
  internally.
- **The component model.** The Component Standard owns contracts, kinds of component and bindings.
- **The outcome vocabulary.** A profile selects which outcomes a system's contracts declare. This
  family does not.

## 15. Normative invariants

- **EX-1.** Execution MUST NOT originate behavior. Every step MUST realize behavior the sealed
  representation already determined (§3).
- **EX-2.** Traversal MUST advance only on declared outcomes, according to routing resolvable from the
  sealed representation alone (§3.2, §4.1).
- **EX-3.** An executing agent MUST NOT compute routing from payload, environment, accumulated state,
  or caller identity (§3.2).
- **EX-4.** An executing agent MUST NOT add to, remove from, or reroute the structure it traverses
  during a run (§3.2).
- **EX-5.** An executing agent MUST NOT route on a result that a contract does not declare as an
  outcome, admit it into the governed transition, or record it as an outcome. Such a result MUST produce
  refusal. An outcome for which no routing is declared MUST produce refusal (§4.1, §4.3).
- **EX-6.** Failure paths MUST be declared outcomes with declared routing. A realization MUST NOT
  provide an undeclared recovery, retry, fallback or degraded path (§4.2).
- **EX-7.** An executing agent MUST resolve a step's inputs from declared references. It MUST NOT
  search for or infer them (§5).
- **EX-8.** Every change to governed state MUST be a transition the declarations determined,
  including its target and its permitting conditions (§6.1).
- **EX-9.** A system MUST write a governed store only through its owner's declarations (§6.2).
- **EX-10.** The set of effects a system can produce MUST be closed and declared. A realization MUST NOT
  provide an implicit effect path (§7).
- **EX-11.** An event MUST NOT by itself trigger execution. A run MAY begin on an event only along a
  start path its receiver declares, under a grant the receiver's governance admits. The determination to
  start MUST rest on that path, that grant and the current governed state (§8).
- **EX-12.** A step's result MUST conform to its governing contract's declared surface (§9).
- **EX-13.** Traversal MUST NOT observe how an interaction arrived (§10).
- **EX-14.** Where the declarations do not answer, execution MUST refuse, and MUST NOT default,
  improvise, or degrade (§11).
- **EX-15.** An execution MUST produce enough evidence for the path taken to be independently checked
  against the sealed representation (§12).
- **EX-16.** A system MUST NOT treat an outcome as a governance refusal, whatever its name. It
  MUST NOT report a refusal as a routable outcome (§4.4, EN-8).
- **EX-17.** A captured input, and the outcome of the non-deterministic component that produced it,
  MUST NOT select a route. They MAY influence routing only through the declared outcome of a
  deterministic step that evaluates the captured input (§4.5).
- **EX-18.** At every level of a declared composition, an outcome for which no continuation is
  declared MUST produce refusal. Execution MUST NOT proceed past it, and MUST NOT treat a missing
  continuation as a default (§4.3, §9).
- **EX-19.** A governed store MUST declare each kind of entity it holds, with a closed set of typed
  fields and the fields that identify an entity. Every transition MUST leave those identifying fields
  unchanged (§6.3).
- **EX-20.** Each relation between stored entities MUST name the two declared kinds of entity it
  joins and state its cardinality (§6.3).
- **EX-21.** Where a store declares a lifecycle, every declared state MUST be reachable from an
  initial state, and every state that is not final MUST have a declared transition out of it (§6.3).
- **EX-22.** Each step MUST resolve to exactly one operation, in a form of call that the profile admits
  (§3.3).
- **EX-23.** A workflow MUST take only inputs that serve its decision, its changes or its computations.
  An optional input MUST state its value when empty (§3.4).
- **EX-24.** A workflow that changes an existing record MUST name that record in an input (§3.4).

## 16. Conformance

The conformance subject of this document is an **execution**: a single run of a governed system,
together with the evidence it produced.

An execution conforms when all of the following hold:

- Every step it performed was a step the sealed representation contained, reached by declared
  routing on a declared outcome (EX-1, EX-2, EX-5).
- No structure was constructed, extended or rerouted during it (EX-4).
- Every state change and every effect passed through a declared, owned surface (EX-8 … EX-10).
- It refused where its declarations did not answer, rather than proceeding, at every level of
  composition (EX-14, EX-18).
- Its evidence supports the path check of §12 by a party that did not observe it (EX-15).

**An execution that produced the expected result is not thereby conformant.** The result is one
check, and the weaker one. A run may reach an acceptable answer by a path the sealed representation
did not contain. That run is a non-conforming execution that happens to look successful. The path
check exists to catch exactly that case.

The Conformance Model and the Conformance Test Specification own how a party claims, levels and
demonstrates conformance, and what evidence discharges each invariant above. This document specifies
what an execution must be, not how a claim about one is established.
