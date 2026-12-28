# Architectural Invariants

## 1. Scope

This document states the properties that must stay true of any realization of governed computation,
whatever its architecture. It is the third document of Part I:

- the Conceptual Model specifies what the things are;
- the PGC Model specifies what governed computation means;
- this document specifies what must hold of a system that claims to perform it.

Every invariant here derives from the PGC Model, and none adds a requirement of its own. Each
one restates a requirement of the model as a property of a built system. Where an
invariant and the PGC Model appear to differ, the PGC Model governs.

This document names no component, prescribes no mechanism and requires no technique. It states what
must stay true, never how to achieve it.

The keywords MUST, SHOULD and MAY follow RFC 2119.

For each invariant, ask two questions. Does the realization preserve the property? What observation would
reveal a breach? Both answers matter for conformance (§11). The properties in §9 follow from the
invariants. A reviewer who observes only those properties has not established conformance.

## 2. Three tiers, and why they must not be confused

The same case can appear at three levels. Consider a proposal for which the system cannot establish the
applicable closure.

| Level | Question | Example |
|---|---|---|
| **Semantic invariant** · PGC Model, SM-1 … SM-21 | What does governed computation mean in this case? | Under SM-4 the determination is `refuse`. |
| **Architectural invariant** · this document, AI-1 … AI-25 | What would show that a realization failed to implement that meaning? | A system that admits because it could not reach the rule set breaches AI-6. |
| **Implementation technique** · chosen by the realization, stated in no normative document | How might a system preserve the property? | A builder might withhold the candidate output and retain evidence of the refusal. |

A semantic invariant defines governed computation. An account that contradicts it describes a different
computation. An architectural invariant identifies a failure that a reviewer can observe in a realization.
The technique in the last row is illustrative.

### 2.1 The test

A statement is an architectural invariant when all three conditions hold:

1. **A system that looks conformant can violate it.** If no plausible realization could breach it,
   the statement is definitional and belongs to the PGC Model.
2. **Its violation is observable.** Some evidence, representation or refusal tells a system that
   preserves the invariant from one that does not. An invariant nothing could disconfirm constrains nothing.
3. **It names no mechanism.** If stating it requires naming a component, a file format, a language
   feature or a stage, it is a technique.

### 2.2 Techniques are not invariants

A technique is how a particular realization preserves an invariant. Techniques are legitimate and often
excellent. The techniques below are informative.

| Technique | Invariant it serves |
|---|---|
| fully qualified references everywhere | AI-2 — authority and identity are not positional |
| resolution through an index rather than a derived path | AI-2 |
| static imports; no reflective loading | AI-12 — nothing enters execution by discovery |
| environment-provisioned roots; no path synthesis | AI-12 |
| content-addressed identifiers | AI-9 — identity is derived, not assigned |
| a failed build that publishes no candidate output and retains the evidence of refusal | AI-8 — refusal leaves no residue |

Each left-hand entry is one way to obtain the invariant on its right. A realization that obtains the
invariant another way conforms. **A conformance regime that tests the left column tests a choice.
It will reject conforming systems. It will also pass systems that keep the technique and lose the
property.**

## 3. How to read an invariant

Each entry has the same four parts, in the same order:

- **Derives from** cites the requirement of the PGC Model or the Conceptual Model behind it;
- the property says what must stay true;
- **Violated when** says what breaches it;
- **Shown by** says what observation would reveal the breach.

The last three parts are normative. An invariant nobody can check is only an aspiration. **Shown by**
names an observation. It prescribes no test procedure.

The derivation matters too. An invariant with no derivation would be a requirement this document invented,
and Part I invents nothing.

### Comparing two runs

Several entries compare two runs or two determinations. Each comparison holds five things the same:

- the sealed representation;
- the proposal;
- the captured inputs;
- the initial state;
- the governance declared to apply.

A different governed result then shows undeclared influence. Observational content, such as a time in a
trace, may still differ.

### Review questions (informative)

Each question points to the full invariant. An answer to a question alone does not establish conformance.

| Invariant | Where to look | Question |
|---|---|---|
| [AI-1](#ai-1--behavior-originates-in-declaration) | §4 Authority | Which declaration accounts for the behavior? |
| [AI-2](#ai-2--no-ambient-authority) | §4 Authority | Where did a declaration grant the authority to act? |
| [AI-3](#ai-3--the-activities-do-not-trade-places) | §4 Authority | Did each of the three activities stay within its role? |
| [AI-18](#ai-18--standing-is-declared-never-reached) | §4 Authority | Which declaration establishes standing? |
| [AI-19](#ai-19--policy-encloses-behavior) | §4 Authority | Does policy permit every available behavior? |
| [AI-20](#ai-20--authority-only-narrows-on-the-way-down) | §4 Authority | Can a narrower scope expand inherited authority? |
| [AI-21](#ai-21--each-binding-supplies-its-own-fact) | §4 Authority | Which binding supplies each fact, and what supports it? |
| [AI-4](#ai-4--determination-precedes-effect) | §5 Determination | Did the system complete the determination before the effect? |
| [AI-5](#ai-5--resolution-completes-before-what-depends-on-it) | §5 Determination | Did the system resolve each dependency before use? |
| [AI-6](#ai-6--absence-is-not-permission) | §5 Determination | Could failure to establish governance pass as permission? |
| [AI-7](#ai-7--refusal-dominates) | §5 Determination | Can any other result override a refusal? |
| [AI-8](#ai-8--refusal-leaves-no-residue) | §5 Determination | What remains after refusal besides evidence? |
| [AI-25](#ai-25--an-admitted-change-lands-whole-on-the-state-the-system-judged) | §5 Determination | Did the whole permitted change reach the state the system judged? |
| [AI-9](#ai-9--identity-is-derived-sealing-is-real) | §5 Determination | Can a reviewer derive the identity and detect a change after sealing? |
| [AI-22](#ai-22--every-decision-has-one-owner) | §5 Determination | Who owns each business decision and each record type? |
| [AI-23](#ai-23--only-an-atomic-workflow-decides-a-business-change) | §5 Determination | Which atomic workflow decided the change? |
| [AI-10](#ai-10--execution-consumes-a-verified-sealed-representation) | §6 Execution | Which verified sealed representation did execution consume? |
| [AI-11](#ai-11--structure-is-complete-before-execution) | §6 Execution | Did the entire structure exist before execution began? |
| [AI-24](#ai-24--every-rule-about-runs-has-a-declared-enforcement) | §6 Execution | Where does the specification declare enforcement for each rule about runs? |
| [AI-12](#ai-12--nothing-enters-by-discovery) | §6 Execution | Could execution discover an undeclared dependency? |
| [AI-13](#ai-13--effects-occur-only-through-declared-surfaces) | §6 Execution | Which declared surface carried each effect? |
| [AI-14](#ai-14--every-determination-is-evidenced) | §7 Evidence | Can a reviewer account for every determination, including refusals? |
| [AI-15](#ai-15--evidence-is-output-only) | §7 Evidence | Could evidence influence the decision it records? |
| [AI-16](#ai-16--evidence-is-checkable-without-its-producer) | §7 Evidence | Can a party check the evidence independently of its producer? |
| [AI-17](#ai-17--change-occurs-only-by-governed-transformation) | §8 Change | Which governed transformation produced this baseline? |

---

## 4. Authority

### AI-1 — Behavior originates in declaration
*Derives from: SM-1, authority chain (Conceptual Model §3.3)*

Every governed behavior traces to a declaration the system admitted. An agent originates only
behavior that a declaration determines.

This invariant constrains *semantic* behavior, not mechanism. A realization evaluates predicates,
verifies identities, writes evidence and traverses representations. It does these things to preserve
the invariants, and they need no declarations of their own.

**Violated when** an agent decides something no declaration settled. For example, the agent:

- chooses a path;
- supplies a default;
- invents a step;
- resolves an ambiguity by preference.

**Shown by** either of the following:

- behavior that traces to no admitted declaration;
- two runs that hold the five things of §3 the same and reach different governed results.

### AI-2 — No ambient authority
*Derives from: SM-5, PGC Model §7 non-ambient composition; Conceptual Model §3.2*

Authority derives only from declaration. Nothing gains authority from position, containment,
ordering, load order, call site, or the identity of whatever invoked it.

**Violated when** a system permits something because of where it sits or what reached it. For example,
the system:

- trusts a caller for being internal;
- applies a rule for loading first;
- resolves a reference by proximity.

**Shown by** either of the following:

- different determinations from two positions, with the five things of §3 the same;
- authority in evidence that traces to no declaration.

### AI-3 — The activities do not trade places
*Derives from: Conceptual Model §3.3; SM-9*

Each activity holds its own authority:

- construction determines what may be executed;
- execution realizes what the sealed representation determines;
- transformation determines what the declarations are.

No activity takes authority over a determination that belongs to another. Each activity still makes
determinations of its own. Execution, for example, must determine execution-local outcomes.

**Violated when** any of the following happens:

- execution decides admissibility;
- construction runs something to decide admissibility;
- either activity changes declarations that transformation governs.

**Shown by** either of the following:

- an admissibility determination in execution evidence;
- execution during construction to establish whether something may be constructed.

### AI-18 — Standing is declared, never reached
*Derives from: SM-13; AI-2; Conceptual Model, principal and standing*

A realization admits a proposal only where a governing element gives its principal standing. A
principal gains no standing by reaching a surface. A host, a network position or a connection gives
none either. A principal's own claim may identify it, where the profile accepts that. The claim
never gives it standing.

**Violated when** a system admits a proposal whose principal no governing element entitles. For example,
the system:

- treats every process on the local host as the operator;
- treats any open connection as entitled;
- lets a request's own claim grant it access.

**Shown by** either of the following:

- an admission whose evidence names no governing element that gave standing;
- an admission for a principal the governance never named.

### AI-19 — Policy encloses behavior
*Derives from: SM-20; Conceptual Model, policy and behavior*

A system provides every business capability its policy requires, and only capabilities its policy
permits. A change of behavior alone gives the system no new authority.

**Violated when** a system does either of the following:

- offers a capability outside its policy;
- lacks a capability its policy requires.

**Shown by** either of the following:

- a workflow whose capability is missing from the policy;
- a required capability that lacks a workflow.

### AI-20 — Authority only narrows on the way down
*Derives from: SM-14, SM-15, SM-20*

Each part keeps every constraint of the part around it. A domain keeps its platform's constraints, and a
subdomain keeps its domain's. Each may add constraints of its own. A domain also leaves its platform's
declarations as the platform wrote them.

**Violated when** any of the following happens:

- a domain relaxes a platform rule;
- a domain edits a platform declaration;
- a subdomain permits more than its domain does.

**Shown by** either of the following:

- a specification that the domain accepts and the platform refuses;
- a platform declaration that differs from the sealed one.

### AI-21 — Each binding supplies its own fact
*Derives from: SM-18; Conceptual Model, binding*

A system takes each fact from the binding that establishes it. An identification says who asks. A grant
permits a start. A realization says which component does the work. An
evidence obligation says which observations settle a claim. Each binding says why anyone should
believe it.

**Violated when** any of the following happens:

- a system treats recognition as permission;
- a system trusts a component because a permitted caller asked for it;
- a system claims that something happened, and no evidence obligation says what would settle the claim;
- a binding omits its basis.

**Shown by** any of the following:

- a run whose evidence lacks a grant;
- a claim whose observations fit both the case where it holds and the case where it fails;
- a binding that omits its basis.

---

## 5. Determination

### AI-4 — Determination precedes effect
*Derives from: SM-2*

Every effect waits until the determination governing it completes. Nothing applies provisionally
while it waits for a verdict, and no verdict comes from watching effects.

**Violated when** either of the following happens:

- a system does work first and validates it afterwards;
- a determination consults the outcome of the thing it determines.

**Shown by** either of the following:

- effects timestamped or ordered before the determination that permitted them;
- evidence in which the determination's input includes its own result.

### AI-5 — Resolution completes before what depends on it
*Derives from: SM-3*

A realization resolves every reference a determination depends on before it reaches the
determination. An unresolved reference is a failure of the activity that required it. It is never a
condition that a later activity discovers.

**Violated when** an activity does either of the following:

- carries something unresolved forward and expects it to resolve later;
- attempts resolution during execution.

**Shown by** a resolution failure that surfaces at execution. That failure is the observable
signature of a construction that did not complete.

A declared input may still supply a value during execution. The reference to that input resolves
beforehand. The value arrives when the run captures it.

This invariant specifies an order, not a time. Resolution may happen long before execution or just
before it. It must happen *first*.

### AI-6 — Absence is not permission
*Derives from: SM-4*

Inability to determine the applicable governance MUST NOT produce the same outcome as governance
that permits. An unknown closure is not an empty closure.

**Violated when** a realization treats any of the following as nothing to check:

- a governing element it cannot resolve;
- an authority nobody declared;
- a rule set it cannot reach.

**Shown by** an admission whose evidence records no rules, even though the closure should have supplied
applicable rules. That signature tells governed permission apart from unnoticed absence.

Compare two cases. In the first, the system establishes standing, and resolution finds zero applicable
rules. In the second, resolution fails before the system knows the applicable rules. Only the first
establishes that there are no applicable rules. The second requires refusal.

This breach is especially damaging because it can stay invisible from inside the system. The result may look
correct until a proposal arrives that the missing governance would have refused.

### AI-7 — Refusal dominates
*Derives from: SM-5, SM-5a*

When the rules that apply to a proposal yield different consequences, the determination is the most
restrictive of them. No rule admits what another applicable rule refuses. Where several rules
constrain, the proposal must satisfy every constraint. Adding a rule to a closure
never widens what the system may do.

**Violated when** a system combines consequences permissively. For example, the system:

- reads an allowance as overriding a prohibition;
- lets a specific permission defeat a general refusal;
- takes the first or last matching rule as the answer;
- applies one constraint and drops another.

**Shown by** either of the following:

- evidence that records a refusal among the evaluated rules and an admission as the determination;
- an admitted result that breaks a constraint the evidence records.

### AI-8 — Refusal leaves no residue
*Derives from: SM-7*

A refused proposal takes no partial effect. After refusal, the governed state is as though nobody
had made the proposal. The only trace is the evidence of the refusal.

**Violated when** a partial result survives a refusal. Examples:

- output written before the refusal;
- state advanced and not reverted;
- a side effect already emitted.

**Shown by** governed state that differs between a refused proposal and no proposal.

### AI-25 — An admitted change lands whole, on the state the system judged
*Derives from: SM-7a, SM-7b*

A system applies everything its determination permits, and nothing more. It applies the change to the state
it judged. If the state has changed since, the system reaches a new determination. Where a change can apply
partly, the realization determines what state results.

**Violated when** either of the following happens:

- an admitted change comes to rest partly applied;
- a system applies a determination to a state other than the one it judged.

**Shown by** either of the following:

- a resulting state that no determination permitted;
- evidence whose judged state differs from the state the change applied to.


### AI-9 — Identity is derived, sealing is real
*Derives from: SM-10; Conceptual Model, sealing*

A realization derives the identity of a sealed representation from its sealed content. It never
assigns that identity. After sealing, that content does not change. Two sealed representations
bearing the same identity MUST have identical content.

This invariant compares the identities of sealed representations. An artifact inside one keeps its own
declared identity across snapshots, even when its meaning changes (Conceptual Model, *version*).

**Violated when** a realization does any of the following:

- allocates an identity instead of computing it;
- modifies sealed content in place;
- lets two different sealed representations share an identity.

**Shown by** either of the following:

- identical identifiers over different content;
- content that changed while its identifier stayed the same.

### AI-22 — Every decision has one owner
*Derives from: SM-19, SM-21*

Within a domain, one atomic workflow answers for each business capability. One subdomain answers for each
atomic workflow and each record type. The workflow that receives an interaction owns that interaction.

**Violated when** any of the following happens:

- two workflows can take the same business decision;
- a capability lacks a workflow;
- two subdomains can change one kind of record;
- one atomic workflow belongs to two subdomains;
- an interaction belongs to its source, or lacks an owner.

**Shown by** any of the following:

- one capability identity in two workflows;
- a record changed by workflows of two subdomains;
- an interaction whose declared owner differs from the workflow that receives it.

### AI-23 — Only an atomic workflow decides a business change
*Derives from: SM-21; AI-1*

The other parts serve that decision. A boundary translates a request. An interaction carries a trigger. A
component returns an outcome its contract declares. The workflow then chooses the change.

**Violated when** a boundary, an interaction, a component or a supervising process chooses a business
change.

**Shown by** either of the following:

- a business rule inside a component or an interaction;
- a changed record whose evidence lacks an atomic workflow.

---

## 6. Execution

### AI-10 — Execution consumes a verified sealed representation
*Derives from: SM-1, SM-2*

Execution runs only against a representation that a check has confirmed is exactly what
construction authorized. On a mismatch, nothing executes.

**Violated when** execution does either of the following:

- begins without verification;
- continues after a failed verification.

**Shown by** either of the following:

- execution evidence that carries no verification;
- a representation whose identity differs from what construction attested.

This document leaves open when sealing occurs (AI-5). It requires that execution consume something
sealed and verified.

### AI-11 — Structure is complete before execution
*Derives from: SM-3; Conceptual Model, execution*

The structure that execution traverses is complete before traversal begins. Execution constructs,
extends and reroutes no part of it during the run. A declared input may supply a value during the run.
The structure that receives the value stays fixed.

**Violated when** a realization synthesizes a step, route or handler from payload, environment or
accumulated state.

**Shown by** evidence that the realization constructed, extended, rerouted or resolved the structure after
execution began.

Divergent traversals, with the five things of §3 the same, are one observable consequence. They are not
the definition. A structure may mutate dynamically and still traverse identically in any given test.

### AI-24 — Every rule about runs has a declared enforcement
*Derives from: SM-17; AI-11*

Construction judges a system before it runs. So for each rule about runs, the sealed representation says
how the system enforces the rule. It also says what that enforcement rests on.

**Violated when** a system does either of the following:

- claims such a rule and omits its enforcement;
- hides an assumption behind that enforcement.

**Shown by** a rule about runs that lacks a declared mechanism, assumption or proof.

### AI-12 — Nothing enters by discovery
*Derives from: SM-3, PGC Model §7 boundedness*

Only what a declaration states and a determination admitted takes part in a determination or an
execution. Nothing enters by being found, whether by scanning, by convention or by default.

**Violated when** either of the following happens:

- behavior depends on something located rather than declared;
- a default supplies what a declaration omitted.

**Shown by** a governed result that changes with the surroundings while the five things of §3 stay the same.

This is the sharpest single test of a governed system. **Move the system and keep these unchanged: its
sealed representation and the governance declared in it, its proposal, its captured inputs, its initial
state, and any explicitly declared environment. It must then behave the same.** An environment that is a
declared, governed input may legitimately change behavior. An environment that is merely present may
not.

### AI-13 — Effects occur only through declared surfaces
*Derives from: SM-1; Conceptual Model, side effect*

Every effect a governed system has beyond its own governed state passes through a declared, governed
surface. The set of ways the system can affect the world is closed and known.

**Violated when** an effect reaches the world through a path no declaration establishes.

**Shown by** an observed external effect with no matching declared surface in evidence.

---

## 7. Evidence

### AI-14 — Every determination is evidenced
*Derives from: SM-8, PGC Model §8, test 5*

Every determination produces evidence adequate to establish what was evaluated and what resulted. A
determination without adequate evidence governed nothing, whatever it decided. When the system could not
establish the closure, the evidence carries the basis of that failure in place of the closure and rules
(PGC Model §13.2).

**Violated when** either of the following happens:

- evidence records outcomes without the closure and rules that produced them, or without the basis of a
  closure failure;
- a system produces evidence for admissions and not for refusals.

**Shown by** evidence from which a party cannot re-derive the determination.

### AI-15 — Evidence is output only
*Derives from: SM-6; Conceptual Model, trace*

Evidence is never an input to a determination. No part of a system reads the record of what happened in
order to decide what happens.

**Violated when** either of the following happens:

- a determination consults a trace;
- a system replays evidence into itself as state.

**Shown by** a determination whose result changes when someone withholds prior evidence, all else
equal.

An independent checker reads historical evidence to check a determination already made. That check decides
nothing the system does next. A captured input also differs from evidence. The system holds the input in its
own record and supplies it to a replay. Evidence only refers to that record.

### AI-16 — Evidence is checkable without its producer
*Derives from: SM-12, PGC Model §13*

Evidence proves what it records to a party that cannot reach its producer and does not trust it. A
checker re-evaluates the closure and rules the evidence records. It uses the authority and profile
information that the applicable semantic case requires:

- for an ordinary transition, the closure inherited from the baseline;
- for genesis, the proposal's declared governance together with the claimed profile (PGC Model §11);
- for a closure failure, the recorded basis of that failure (PGC Model §14).

A checker never rediscovers a closure from a current environment.

**Violated when** a party can establish what happened only by one of these routes:

- querying the live system;
- reconstructing its environment;
- accepting an unsupported assertion.

**Shown by** a check that a party cannot perform on the evidence alone.

---

## 8. Change

### AI-17 — Change occurs only by governed transformation
*Derives from: SM-9, SM-11*

The declarations of a governed system change only through a transformation of its baseline. A
determination settles that transformation, and evidence records it, as for any other transition.

Genesis alone lacks a previous baseline. Governance still applies to it. The proposal and a profile the
proposal does not author compose its closure (PGC Model §11). After genesis, nothing
constitutes itself. No subsystem, domain, artifact or deployment declares itself into a system by its
own authority.

**Violated when** declarations change by a path other than a determined transformation, or a later
addition claims genesis and supplies its own admission. Examples of the first:

- someone edits the declarations in place;
- a loader injects them;
- a deployment introduces them.

**Shown by** a baseline that differs with no transformation evidence to account for the
difference.

---

## 9. What follows from the invariants

People value governed computation for certain properties. Those properties are **consequences** of the
invariants above, not extra requirements or design goals.

The direction of inference is normative: from the invariants to the properties. **A system can show
these properties without preserving the invariants. It then has them by circumstance, and it will lose
them without warning.** Suppose implementation discipline, not the invariants, produces a system's
determinism. That determinism lasts only until a change brings in an undeclared source of variation.

| Property | Follows because |
|---|---|
| **Determinism** | given the five things of §3, nothing else originates behavior (AI-1) or enters by discovery (AI-12), so the governed result is the same |
| **Replayability** | given the same sealed representation, proposal, captured inputs and initial state, a replay reaches the same governed result (AI-10, AI-11) |
| **Portability** | given an environment that supplies everything the declarations require, behavior lives in the representation rather than the agent (AI-1, AI-3, AI-12) |
| **Auditability** | every determination leaves adequate evidence that a party can check independently (AI-1, AI-14, AI-16) |
| **Verifiability** | structure is closed before it runs, so a checker examines it instead of exploring it (AI-11) |
| **Substitutability** | effects reach the world only through declared surfaces (AI-13), and each binding states its obligations (AI-21), so a component that meets the contract and those obligations may replace another |
| **Governability** | no ungoverned decision is left anywhere for behavior to escape through (AI-1, AI-6, AI-17) |
| **Accountability** | each capability, record type and connection has one owner, so every question has someone to answer it (AI-19, AI-22, AI-23) |
| **Security by construction** | construction excludes undeclared paths to action (AI-1, AI-12). Execution still enforces the applicable grant and declared conditions on each start (AI-4, AI-18, AI-21, AI-24) |

## 10. Violation

An architectural invariant is not a quality target. A violation is not a degree of non-conformance
to trade against other properties. When a system breaches an invariant, it stops being a governed
system with respect to everything downstream of the breach.

Three consequences follow:

- **A breach is not local.** Suppose a system breaches AI-6 in one closure. Then every determination
  that relied on that closure is unestablished, even one that was correct on its own.
- **Nothing compensates for a breach.** Extra checking downstream cannot restore a determination
  that nobody made. A later check may detect a breach, and remediation may restore conformance for
  future transitions. Neither makes the breached transition governed after the fact.
- **Good outcomes do not repair a breach.** A system that behaved acceptably while breaching an
  invariant is the expected case, not a mitigating one (AI-6).

**Example (informative).** This continues the case of §2.

> A builder admits a proposal after failing to establish its closure. A later check finds that the missing
> rules would have permitted it. The original admission and every determination that depended on it remain
> unestablished. Repair can restore conformance for future transitions. It cannot govern the earlier
> transition retroactively.

## 11. Conformance

The conformance subject of this document is a **realization**: a built system that claims to perform
governed computation.

A realization conforms when both conditions hold for **each** invariant AI-1 … AI-25:

1. The invariant holds of the realization.
2. The realization can point to the observation that would show a violation.

The second condition is essential. If a realization cannot demonstrate that it preserves an
invariant, it has only asserted that invariant.

A realization does **not** demonstrate conformance to this document by exhibiting the properties of
§9. Those properties follow from the invariants, but they can also appear without them. A regime that
tests consequences in place of premises makes the error §9 exists to prevent.

The Conformance Model and the Conformance Test Specification own how a party claims, levels and
demonstrates conformance, and what evidence discharges each invariant. This document specifies what
must be true.
