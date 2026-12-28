# PGC Model

## 1. Scope

A governed system decides whether a proposed change may proceed **before** it makes the change.
It then makes exactly the change the decision permits and produces evidence that lets an
independent party check the decision. If it refuses the proposal, it records why and leaves the
proposed change unapplied.

The Conceptual Model defines the concepts of Protocol-Governed Computing (PGC). This document
explains how they work together. One model governs a change to the declarations, the construction of a
snapshot and a run under that snapshot.

| Question | Where to look |
|---|---|
| How does a system express business intent and assign responsibility? | §2, the five layers and the parts of a system |
| How does the system decide what may change? | §§3–7, state, proposals, rules and authority |
| How can we tell whether a change was governed, including a refusal? | §§8–9, the conditions for a governed transition |
| How does the same model apply throughout the system's life, including its first baseline? | §§10–11, the three activities and genesis |
| Can someone who saw none of this check the result? | §§12–14, determinism, evidence and conformance |
| What must a conforming account of governed computation preserve? | §§15–17, limits, invariants and conformance requirements |

The meaning of *governed* is the same for every activity, governance vocabulary and artifact kind.
Documents that define kinds, execution, construction or transformation inherit that meaning.
They may specify how to realize it. They may not change it.

This document also introduces terms of its own. The term index after §17 says where to find each one.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. The model in five layers

Business intent states what stakeholders want to achieve. Requirements state what the system
must provide. People express both in a language the system can interpret. The specification
records the declarations for one particular system.

Consider a system that lets a reviewer accept an applicant. This example runs through the whole
document. It illustrates the model and adds no requirement. The five layers answer five questions about
that one decision.

| Layer | Question | In the applicant example |
|---|---|---|
| **Language** | What can we express? | We can name an applicant, a reviewer, an operation and the applicant's possible states. |
| **Rules** | What must hold? | Only a reviewer with standing may accept an applicant, and only while the application is pending. |
| **Specification** | What does this system declare? | One workflow carries the decision to accept. Its declarations identify the records it may change and the outcomes it may report. |
| **Execution** | What may happen? | A run may accept a pending applicant or refuse a request. Its history shows which occurred. |
| **Binding** | Who and what give the declarations effect, and how can anyone verify the result? | The platform recognizes the reviewer, checks the grant, uses the selected implementation and makes the relevant observations available to a verifier. |

**One pass through the example.** A reviewer asks to accept an applicant. The system establishes that the
reviewer may make this request. It then checks every applicable rule. Suppose the application is pending
and every rule admits the change. The system accepts the applicant and records the basis for its decision.
Suppose instead that the application is already closed and a rule forbids acceptance. The system leaves it
closed and records the refusal. A verifier can later check either decision from the evidence.

**Where to go next.** To follow a single request, continue at §3. For the definitions of the five layers,
read §§2.1–2.5. For ownership and the tests of policy coverage, read §§2.6–2.9. For what *correctly
implemented* means, read §2.10.

The layers describe one system from five angles. Their numbers set no order of work. For example,
the specification and its binding together determine which executions are possible. The same
transition model (§4) governs changes in every layer.

### 2.1 Language — what can be expressed

The <a id="term-language"></a>**language** is the means of writing a specification. It names concepts, relates them, says which
forms are valid, constrains values and references, and gives each part its meaning. This family of
standards and the platform supply its five parts.

| Part | What it defines |
|---|---|
| Vocabulary | Concepts, kinds and categories |
| Relations | Typed connections, the role and kind at each end, and how many participants each role allows |
| Grammar | How to form declarations and expressions and how to compose declarations |
| Type system | The types of values, references and wholes made up of several kinds |
| Semantics | What each concept, relation and expression means |

A list of workflows and record types cannot tell us which subdomain owns each one. The relations
supply that meaning. The language declares the shape of each relation, including the kind it
reaches and how many instances it can reach. Where the other end must know the relation, the
language also declares its inverse.

The language can express equality. A rule requires particular values to be equal. Similarly, the
language defines *principal*. A binding specifies how a platform recognizes a particular person
as that principal.

### 2.2 Rules — what must hold

A rule states a condition the system can evaluate and what follows from the result (§5). Rules
can apply to a specification, to a proposed change or to what happens over time.

The standards family supplies the rules common to all systems. A profile adds rules for its
platform. A domain adds rules for itself. Each source retains the earlier requirements and can
only narrow what they allow. A domain may add names for its own workflows and record types.
Set those additions aside. The platform's declarations remain as the platform wrote them, and the
platform accepts what remains.

Write `T` for the rules in force and `M` for a specification. The expression `M ⊨ T` means that
`M` satisfies every rule in `T`.

```text
T_family ⊆ T_profile ⊆ T_domain

M ⊨ T_domain  ⟹  M ⊨ T_profile  ⟹  M ⊨ T_family
```

A single requirement may need several checks. What a check examines determines when and how
the system can perform it.

| What does the rule judge? | How is it checked? |
|---|---|
| The specification itself | Construction checks the declarations before execution. |
| Each step of every run | Execution checks the step when it occurs. |
| A stretch of history within one run or across several runs | Execution tracks the obligation. Evidence shows whether it was met. |
| Two or more histories considered together | An argument over the model establishes the property. Structural rules support that argument. |

### 2.3 Specification — what this system declares

A <a id="term-specification"></a>**specification** is a finite set of declarations and the relations between them. The authority
over the system supplies those declarations. A snapshot seals the specification.

A specification is <a id="term-complete"></a>**complete** when all three conditions hold.

1. Every required decision has a declared basis.
2. Every reference resolves.
3. Every applicable structural rule holds.

If a decision is missing, the person with authority to make it supplies the answer (AI-12).
*Complete* describes the specification. *Closed* describes the governance closure that establishes
which governing elements apply (§7).

Every structural check reads the specification and fixed, declared inputs. It must finish and
return the same yes-or-no answer for the same inputs.

A finite specification can allow histories of unbounded length. Construction cannot observe future runs.
So for every rule about runs, the specification declares how the system enforces it. It also declares
what that enforcement relies on: a mechanism, stated assumptions or a proof. Construction checks this
declaration. Execution and later review supply the observations.

### 2.4 Execution — what may happen

The specification stays fixed while the system runs. Records can change. A <a id="term-history"></a>**history** is an
ordered account of the triggers a system receives and of what follows from them. It includes each attempt
to start a run, each step and its outcome, and every change to a record. A refusal before a run starts
belongs to the history too. So does a trigger that is still waiting.

For specification `M` and binding `β`, write `H(M, β)` for the set of histories they allow.
To check an observed history `h`, ask whether it belongs to that set.

```text
h ∈ H(M, β)
```

Each run must satisfy the tests for a governed transition in §8. The trigger and its inputs form the
proposal (§§4 and 10).

Some obligations extend beyond a single run. A deadline rule, for example, names the start and end of the
interval and the clock that measures it. The history violates the rule if time runs out before the required
outcome occurs.

### 2.5 Binding — what the names refer to

A binding declaration ties a name in the specification to one real thing in an environment.
Each of the four bindings establishes a different fact.

| Binding | What it connects | What establishes the connection |
|---|---|---|
| **Identification** | A declared party and the party the platform recognizes | The method proves the facts the binding claims. |
| **Grant** | A declared way to start a workflow and permission to use it | Policy permits the grant and its conditions hold at the start. |
| **Realization** | A component contract and one implementation | The component meets the contract and all associated obligations. |
| **Evidence obligation** | A claim about what happened and the observations that settle it | The verifier can distinguish the cases in which the claim holds from those in which it does not. |

Each binding states its basis. Either the bound thing passed a check or a named party decided
to trust it. A trust decision states what it covers and when someone reviews it.

A system takes each fact from the binding that supplies it. In the applicant example:

- Identification establishes who the reviewer is.
- A grant states when the reviewer may start the workflow.
- A realization identifies the component.
- An evidence obligation states what a verifier must be able to establish.

### 2.6 Who owns each part of the system?

Stakeholders group domains by the business purposes they serve. This view helps people check
whether the system provides the outcomes they expect. A group has no authority over its domains.

The governance view follows authority. Each domain answers to its own authority or to the
authority above it. Domains stand alongside one another and a composition joins them. The two
views describe the same domains. Authority starts at the domain.

Use three questions to divide the work until every decision, fact and connection has one owner.

| Question | How to draw the boundary |
|---|---|
| Who decides? | Assign each business capability to one owner within the domain. State the policy that limits the decision. |
| Which facts must change together? | Keep changes that must succeed or fail together in one subdomain. |
| What does another part need to know? | Have that part declare what it reads or receives and its authority to act. |

### 2.7 Decisions, facts and interactions

| Part | Responsibility | Owner |
|---|---|---|
| **Atomic workflow** | Decides whether one business action may proceed and which changes it requires | Its subdomain |
| **Record type** | Describes one kind of business fact the system may store and the states its records may pass through | Its subdomain |
| **Interaction** | Carries a trigger from its source to a receiving atomic workflow and tests whether the trigger applies | The receiving workflow |

An <a id="term-interaction"></a>**interaction** is the declared means by which one trigger reaches one receiving atomic workflow,
with the test of whether the trigger applies.

Only the atomic workflow decides a business change. The source owns the fact it announces.
Each receiver acts under its own governance and decides what to do about that fact.

For example, accepting an applicant might prompt another subdomain to open an account.
Acceptance and account opening are separate decisions. Each change stays inside one subdomain, and
each workflow settles its own. The interaction carries the trigger between them. Longer processes follow
the same pattern. Interactions connect the workflows, and record states govern when each can
proceed.

### 2.8 Which capabilities must the system provide?

The <a id="term-capability-surface"></a>**capability surface** of a part is the set of business capabilities within its boundary.
For any part `v`, distinguish three sets.

| Set | Meaning |
|---|---|
| `Q_v` | Capabilities the policy requires |
| `B_v` | Capabilities the part specifies |
| `P_v` | Capabilities the policy permits |

The specification must cover every requirement and stay within policy. It can leave some
permissions unused.

```text
Q_v ⊆ B_v ⊆ P_v
```

For each inner part `c` of `v`, the inner policy may permit only what the outer policy permits.
The behavior of `c` must also stay within both its own permissions and the behavior of `v`.

```text
P_c ⊆ P_v
B_c ⊆ B_v ∩ P_c
```

A system can gain new authority only through a change of policy.

### 2.9 Does the partition cover the whole?

Check coverage at each boundary. Every inner part's specified surface lies within the enclosing
surface. Taken together, the immediate parts must cover that surface.

```text
B_c ⊆ B_v             for each part c inside v
⋃ B_c = B_v           over all immediate parts c of v
```

Within a domain, each atomic workflow carries exactly one business capability and each specified
capability belongs to exactly one workflow. Let `g` be the domain and `K_i` the set containing
the capability of workflow `i`.

```text
|K_i| = 1
K_i ∩ K_j = ∅         for different workflows i and j
⋃ K_i = B_g           over all atomic workflows in g
```

An unassigned capability is a gap. Two owners of the same capability create an overlap.
Two workflows may still call the same operation while carrying different business capabilities.

**Two parts provide the same capability only when both name one declared capability.** People judge whether
two descriptions mean the same thing. They record their answer by naming one capability in both places. A
check then compares identities and never wording.

Suppose two domains each accept applicants. If both name the capability that their system declares, a check
finds one capability with two providers. If each domain names a capability of its own, the check finds two
capabilities, however alike the descriptions read.

### 2.10 When is a system implemented correctly?

Evidence shows what happened in the runs that took place. It cannot speak for a case that no run has
reached. A claim about every possible run needs an argument over the model.

A system is a <a id="term-correct-implementation"></a>**correct implementation** of its specification when three claims hold, under premises
that the claimant states.

| Claim | What it says | What its failure means |
|---|---|---|
| **Sound design** | Every rule about runs holds over the histories the specification allows. | The declarations allow something the rules forbid. |
| **Faithful realization** | The specification allows every history the real system can produce. | The software does something the declarations rule out. |
| **Progress** | The system handles every trigger it receives, or parks it with a named party who answers for it (Interaction §§7, 9). | A trigger waits, and nobody answers for it. |

Write `T_runs` for the rules about runs, and `R` for the set of histories the real system can produce,
described in the terms of the model. Some rules stay true when histories are taken away. Write `T_keep` for
those.

```text
Sound design             H(M, β) ⊨ T_runs
Faithful realization     R ⊆ H(M, β)

Together                 R ⊨ T_keep          where T_keep ⊆ T_runs
```

`T_keep` holds every rule that limits each history, such as "only the owner's workflow changes a record". It
also holds every rule that compares each pair of histories. A rule that requires some other history to exist
falls outside it, because the real system may lack that history. Such a rule needs an argument about `R`
itself.

Progress needs an argument of its own too. A system that does nothing satisfies the first two claims. A
comparison of finished runs cannot show progress either, because a trigger that waits forever never appears
among them.

**The specification speaks of contracts, never of code.** `H(M, β)` takes from each component only what its
contract allows. So a faithful realization needs each component to meet its contract for every input the
contract accepts.

In the applicant example, sound design means that no order of runs accepts a closed application. Faithful
realization means that the running system produces only those orders. Progress means that each reviewer's
request reaches an ending.

**A correct implementation has three limits.**

- **It rests on its premises.** They cover what the argument takes as given, such as the compiler, the
  machine and the answers of outside systems. If a premise fails, the conclusion falls with it.
- **It is relative to the specification.** It cannot show that the rules say what people meant. People judge
  that. It also covers only what the contracts state. A contract that gives only the shape of a result leaves
  the value open (Component §7).
- **It is only as strong as its support.** A checked proof covers every case its claim names. A bounded search
  covers the cases up to its size, and a test covers the cases it ran. A machine can check a proof, but nobody
  can promise to find one for every system.

This section defines a term and adds no requirement. The Conformance Model §7.6 says what a claim must state
when it rests on a proof, a search or a review.

## 3. Governed state

To judge a proposed change, first identify what the rules apply to and what is true about it now.

This document refines *governed state* from the Conceptual Model. At a given moment, the
**governed state** `S` assigns a value to everything the applicable governance closure covers.
It is the subject of governance.

Completeness here is relative to the closure. The state settles every question the closure can ask about
it. The closure does not govern what the state leaves open. Stored data becomes governed state when a
closure applies to it.

In the applicant example, the application's current status is part of the state the system judges.

**Governed state includes the governing declarations themselves.** The same model governs a change to them.
A proposal to change the rules for accepting applicants needs the same kind of decision as a proposal to
accept an applicant. One mechanism therefore governs both the system and its own governance.

## 4. From proposal to transition

A reviewer asks to accept an applicant. That request is a proposal. A <a id="term-proposal"></a>**proposal** asks for one
change to a governed state. It names its principal, the party on whose behalf someone presents it. It
has no effect until a determination settles it. The system determines whether it may proceed. Only
then can the application change. Evidence must show how the system reached its decision and what
followed.

The system first establishes which declarations govern this request, by what authority, and how their
rules combine. Together these form the **governance closure**.

```text
Current state S  ─┐
Proposal π       ─┼──▶  determine(S, π, C)  ──▶  Δ  ──▶  (S′, ε)
Closure C        ─┘                        decision     next state and evidence
```

| Symbol | Meaning |
|---|---|
| `S` | Governed state to which the proposed change would apply |
| `π` | **Proposal**. The change someone asks for |
| `C` | Governance closure. It establishes which governing elements apply, their authority and how their rules combine (§7). |
| `Δ` | **Determination**. The value that settles the proposal |
| `S′` | Resulting governed state |
| `ε` | Evidence of the determination and its result |

A <a id="term-determination"></a>**determination** is the value that settles a proposal: admit it, admit it with constraints, or
refuse it. The system reaches it by evaluating the rules the closure supplies for this state and
proposal, and combining their consequences. If the system cannot establish the closure, the
determination is a refusal (§7.1). The transition that applies a determination is separate from it.

A <a id="term-transition"></a>**transition** `τ` brings together the initial state, the determination, the resulting state and
the evidence. The resulting state may equal the initial state.

```text
τ = ⟨ S, Δ, (S′, ε) ⟩       where Δ = determine(S, π, C)
```

This notation also lets us describe a transition that fails the tests for governance. Section 8
gives those tests. Four properties guide them.

- **Priority.** The determination completes before the change. It MUST NOT depend on observing
  the change it determines.
- **Totality.** Every proposal reaches a determination. The system admits it, possibly with constraints,
  or refuses it.
- **Closure-completeness.** When the closure is established, the determination evaluates every
  applicable rule. A result reached from part of the rule set is not a determination.
- **Evidence.** The determination produces evidence sufficient to establish what was evaluated
  and what resulted (§13).

## 5. Rules and evaluation

A governing element places an obligation on a subject. A <a id="term-rule"></a>**rule** expresses that obligation in a form
the system can evaluate: a condition on a governed state, a proposal or a transition, and what follows
from each value the condition can yield. An intention for which no rule exists has no effect in this
model.

Every rule has exactly two parts.

| Part | Question | Example |
|---|---|---|
| **Predicate** | What value does the condition yield for `(S, π)`? | Is the application pending? |
| **Consequence** | What follows from each possible value? | If pending, this rule admits the proposal. Otherwise it refuses. |

A <a id="term-predicate"></a>**predicate** is the condition of a rule. It yields one value for each state and proposal in its
domain, and it changes nothing. A <a id="term-consequence"></a>**consequence** is the response that a rule assigns to one value of
its predicate: admit, constrain or refuse.

The <a id="term-rule-set"></a>**rule set** consists of all the rules the applicable closure supplies for `(S, π)`. The
closure alone supplies it. Nobody authors a separate list alongside the closure, and no rule
outside that set affects the determination.

<a id="term-evaluation"></a>**Evaluation** applies a predicate to `(S, π)`. The predicate must yield a value for every pair
in its domain. Evaluation must leave governed state unchanged. If a predicate changed the facts
it was checking, the system could no longer repeat the determination on the same basis.

## 6. How rules combine

Before a proposal can proceed, a governing element in the closure must give the principal
**standing** to present that proposal. Authority comes from the governing declarations. Neither
the request itself nor a favorable rule result supplies standing.

Each rule yields exactly one of three consequences.

The system first establishes the closure and the principal's standing (§7). If it cannot establish both,
it refuses under §7.1. Otherwise it evaluates every rule and combines the results as follows. The table
gives the order of precedence, from strongest to weakest.

| Consequence | When it determines the result | What happens |
|---|---|---|
| **refuse** | At least one rule refuses | The proposal does not proceed. |
| **constrain** | No rule refuses and at least one constrains | The proposal may proceed only in a form that satisfies every applicable restriction. |
| **admit** | No rule refuses or constrains | The proposal may proceed on its own terms. This includes the case where the closure establishes standing and supplies no rules. |

**Dominance** settles which consequence applies. A refusal prevails over every other result.
A constraint prevails over an admission. After one rule refuses, the system still evaluates the
remaining rules, so the determination covers the full rule set.

**Conjunction** settles which restrictions apply. If one rule limits the records a reviewer may
see and another limits the fields the reviewer may see, the result must respect both limits.
A result that respects only one of them is insufficient.

These two requirements ensure that adding a rule can only preserve or narrow what may proceed.
If one rule could cancel another's refusal or restriction, adding a rule could expand permission.
Rules never grant authority.

## 7. Establishing the governance closure

Does the pending-application rule govern this request? To decide, the system must establish three things:
which declaration supplies the rule, why that declaration has authority here, and how its rule combines
with the others. A list of predicates alone loses that information.

The governance closure `C` determines all three matters for the state and proposal.

```text
(S, π) ──▶ applicable governing elements, their authority and their composition
                                      │
                                      ▼
                             rule set for evaluation
```

Evidence must preserve the connection between each rule and the authority under which it
applied (§13). Every closure has three properties.

| Property | Requirement |
|---|---|
| **Determinacy** | The same state and proposal yield the same rule set. |
| **Boundedness** | The rule set is finite and known before evaluation begins. Evaluation cannot depend on discovering another rule as it proceeds. |
| **Non-ambient composition** | Declared authority and scope determine the rule set. Position, ordering, containment and load order establish no authority or scope. |

### 7.1 When the closure cannot be established

The system may be unable to resolve a governing element, establish its authority, establish the
principal's standing or bound the rule set. In each case the model determines `refuse` before
rule evaluation begins. This is a **closure-failure determination**.

| What the system established | Did it evaluate rules? | Determination |
|---|---|---|
| The closure gives the principal standing and supplies no rules. | There are no rules to evaluate. | Admit on the basis of standing. |
| The closure or the principal's standing could not be established. | No. The basis for evaluation is missing. | Refuse because the closure failed. |
| The closure and standing were established and at least one rule refused. | Yes. Every applicable rule was evaluated. | Refuse because of the rule result. |

The last two cases need different remedies. In the second, someone must declare what was missing. In the
third, someone must change the proposal.

**Absence of applicable governance and inability to determine applicable governance MUST NOT
produce the same outcome.** A system may admit on an established absence of further rules, provided the
closure gives the principal standing. An unknown closure is different. If the system treated it as an empty
rule set, it would change the subject on no established basis. No later record could supply that basis.

## 8. When a transition is governed

A <a id="term-governed-transition"></a>**governed transition** is a transition whose determination, result and evidence pass every test
for its case. A transition that fails any one of them is **ungoverned**, even if governance would have
permitted the result.

Most transitions rest on an established closure. They must pass five tests.

| Test | What must be true |
|---|---|
| 1. Applicable closure | The system established `C` for the actual state `S` and proposal `π`. |
| 2. Complete evaluation | It evaluated every rule that `C` supplied for that pair. |
| 3. Correct combination | The determination was the dominant consequence of the evaluations, with all constraints combined. |
| 4. Exact result | The resulting state is what the determination permits, and nothing more. |
| 5. Independent evidence | The system produced evidence sufficient for a party who did not observe the transition to establish tests 1–4. |

When the system cannot establish the closure, it must refuse. §8.4 gives the tests for that refusal.

### 8.1 Use the state that was judged

Suppose two reviewers propose changes to the same pending application. Both determinations use
the pending state. If the first change takes effect, the second would now apply to a different
state. The second proposal needs a determination for that state.

More generally, suppose a realization determines two proposals against the same state and applies both.
At most one is then a governed transition on the original basis. The
realization must establish the closure for the state to which each transition actually applies.

### 8.2 Apply the whole result

Test 4 rules out both excess and shortfall. If a determination permits a particular set of changes,
applying only some of them can leave the system in a state no determination permitted.

**A realization in which a transition can apply partly MUST determine what state results.** It may
prevent partial application, complete the change or bring the system to a state some determination
permits. The choice of mechanism lies outside this model.

### 8.3 Establish the decision independently

A permitted result reached without a determination fails the governance tests. So does a transition
that satisfies tests 1–4 but leaves too little evidence to establish them. An observer who must
take the system's word for what happened cannot check the determination.

Evidence is therefore **constitutive**. It is part of what governance is, rather than a record kept about
governance. In a **governed system**, every transition of governed state is a governed transition. A single
path that allows an ungoverned change defeats the claim for the system.

### 8.4 When no closure could be established

A refusal for closure failure (§7.1) has no established closure and no rule results. It has its own five
tests.

| Test | What must be true |
|---|---|
| 1. Real failure | The system identified the prerequisite it could not establish: a governing element, its authority, the principal's standing or a bound on the rule set. The sources it used leave that prerequisite unestablished. |
| 2. No evaluation | The system evaluated no rule. |
| 3. Refusal | The determination is `refuse`. |
| 4. Unchanged state | No part of the proposal took effect. |
| 5. Independent evidence | The system produced evidence sufficient for a party who did not observe the transition to establish tests 1–4. |

A transition that passes these tests is a governed transition. These tests support only a refusal. Every
admission must pass the five tests at the start of this section.

## 9. Refusal

A refusal is a completed determination. The proposal leaves the governed state unchanged and
the system produces evidence of the refusal.

```text
τ = ⟨ S, refuse, (S, ε) ⟩
```

For example, a reviewer may have standing to request acceptance even after someone has decided the
application. If the pending-state rule refuses, the system leaves the application as it was and records
the reason.

- **Refusal is an outcome.** A correct refusal means the decision mechanism worked.
- **Refusal requires evidence.** Without a record, a refused proposal looks like one never made.
- **Refusal stops the proposal.** A constraint may allow a restricted form. A refusal allows no
  part of the proposal to proceed. A system that applies a reduced version after refusal fails test 4 of
  §8, or of §8.4 for a closure failure.

## 10. One transition model for three activities

The five layers describe the system. The three activities describe what changes during its life.
Each activity uses the transition in §4. The subject and proposal differ, while priority, totality,
closure-completeness and evidence apply to all three.

| Activity | Initial state `S` | Proposal `π` | Result `S′` when admitted |
|---|---|---|---|
| **Transformation** | Current baseline | A change to the declarations | Next baseline |
| **Construction** | Authorized declarations | A candidate declaration | Authorized representation |
| **Execution** | Governed state under a snapshot | An interaction presented to the system | Governed state after the interaction |

For the applicant example, transformation determines what the declarations say about acceptance.
Construction determines which declarations may enter the authorized snapshot. Execution realizes
what that snapshot determines for a particular application.

Three consequences follow.

1. **A change to governance is a governed transition.** A change to the acceptance rule needs a
   determination under a closure, and evidence of that determination. A path that bypasses this process
   leaves the system ungoverned with respect to its own governance, however carefully it governs runs.
2. **Admission requires a determination.** Construction determines whether a candidate may enter the
   authorized representation. A candidate's presence alone cannot admit it.
3. **Each activity supplies the basis for the next.** A baseline, an authorized representation
   and an execution state are different objects. What continues across them is the authority
   chain from the Conceptual Model. Each activity determines what its immediate successor may
   use and reaches no further. The same model governs each link, so the chain needs no fourth
   activity or external supervisor.

## 11. Genesis — establishing the first baseline

Every later transition inherits its closure from a baseline. <a id="term-genesis"></a>**Genesis** is the governed transition
that constitutes a platform and gives it a first baseline. Its input is the <a id="term-empty-governed-state"></a>**empty governed state**
`∅`, the legitimate state before genesis, in which nothing is declared and nothing is governed.

```text
∅ ──────▶ first baseline
```

The first change must itself be a governed transition. Otherwise every later transition would depend on a
baseline whose authority nobody had established. Genesis differs only in where the closure
comes from.

### 11.1 Two sources for one closure

Only at genesis does the proposal supply part of its own closure. It declares the governance
of the proposed baseline. The determination is **reflexive** because it evaluates the proposed
baseline against that governance.

Self-consistency alone would let a proposal declare no rules and satisfy them all. To prevent
that empty guarantee, a genesis proposal MUST name the profile it claims. The profile comes
from outside the system being constituted. The proposal names it but neither contains nor
authors it.

| Source | What the proposed baseline must satisfy |
|---|---|
| Governance declared in the proposal | The baseline must be consistent with its own declarations. |
| Externally claimed profile | The baseline must meet the requirements of the claimed profile, including the limits on standing. |

Both conditions must hold. The profile can refuse what the proposal's own governance would admit.

### 11.2 Who has standing at genesis?

No domain exists yet. The claimed profile states which principals may hold standing in the first
baseline and for which declared operations. This includes standing to propose that baseline.
The governance declared in the proposal can give standing only within those limits. A domain
composed later gives standing only on its own surfaces (Governance Closure & Authority §3.6).

### 11.3 Determining genesis

Let `C_π` be the governance declared in the proposal and `P` the claimed profile's requirements.
The symbol `⊕` means that the two sources compose under the dominance and conjunction rules of §6.

```text
C_gen(π, P) = C_π ⊕ P
Δ = determine(∅, π, C_gen(π, P))
```

If the proposed baseline violates its own governance or the profile, genesis refuses it.
If the system cannot establish the closure needed to evaluate the proposal, it refuses for
closure failure (§7.1). The evidence distinguishes these reasons.

Genesis remains subject to §8. A genesis refused for closure failure must pass the tests of §8.4. To
admit the first baseline, the system does five things:

1. It establishes the combined closure.
2. It evaluates every rule.
3. It takes the dominant consequence.
4. It produces exactly the permitted state.
5. It provides evidence of the first four.

## 12. Determinism

Given the same governed state, proposal and closure, the system must reach the same determination.
The same determination, applied to the same state, must yield the same resulting state.

```text
same (S, π, C)  ⇒  same Δ
same (S, Δ)     ⇒  same S′
```

The first guarantee follows from total, effect-free evaluation (§5), the composition of consequences
(§6) and a determinate, bounded closure (§7). The second is a further requirement. The initial
state and the determination fix the state update. Nothing else may alter it. Both guarantees
belong to the model and apply to every implementation.

In execution, the proposal includes every *captured input* as defined in the Conceptual Model.
If two runs capture different values, their proposals differ and so may their determinations.
When the state, closure and proposal, including all captured inputs, are the same, both the
determination and the resulting state are the same.

Evidence may still vary in observational details that have no governed consequence. Each
execution must independently meet the evidence requirements in §13.

## 13. Evidence of a determination

A party who did not see a transition must be able to establish how the system decided and what
it did. **Adequate evidence** answers every question for its case.

### 13.1 When the closure was established

For a transition `τ` under an established closure, adequate evidence `ε` answers six questions.

| Question | What the evidence establishes |
|---|---|
| 1. On whose behalf did someone present the proposal, and what established that principal's standing? | The principal, by name or class, and the governing element that gave the principal standing |
| 2. What governed the proposal? | The closure that applied, including the authority of its governing elements |
| 3. Which rules applied? | The complete rule set supplied by that closure |
| 4. What did the checks find? | The value each predicate yielded |
| 5. What was determined? | The dominant consequence, including the combined restrictions where applicable |
| 6. What took effect? | That the resulting state `S′` was exactly the state the determination permitted |

In the applicant example, suppose the evidence holds only the status "accepted". It leaves three things
open: whether the reviewer had standing, whether the application was pending, and whether the system ran
the required checks. Evidence must establish the determination as well as the result.

### 13.2 When the closure could not be established

For a closure failure, adequate evidence answers five questions.

| Question | What the evidence establishes |
|---|---|
| 1. What did someone propose, and on whose behalf? | The proposal, and the principal it named |
| 2. What did the system judge it against? | The relevant state and the pinned sources the system used to look for the closure |
| 3. What was missing? | The prerequisite the system could not establish |
| 4. Why does it count as missing? | The basis on which the system found it unestablished |
| 5. What followed? | The refusal, that no rule was evaluated and that the state is unchanged |

A label that says "refused" is insufficient. The evidence must let a checker tell a closure failure from a
refusal by rule.

### 13.3 What a checker may rely on

An independent checker works from the evidence alone. It needs no prior observation of the transition, no
copy of the governed state and no trust in the system that produced the evidence.

The Evidence, Attestation & Provenance Standard specifies which parts of the evidence must be identical
across executions and which may vary as observations. This document requires only that evidence answer the
questions for its case.

## 14. Checking conformance for one transition

A transition **conforms** when it is governed under §8 and its determination is correct. An independent
checker establishes correctness in one of two ways.

| Case | What the checker does |
|---|---|
| The system established the closure | Re-evaluate the closure and rules recorded in the evidence. The dominant consequence must match the one recorded for the transition. |
| The system could not establish the closure | Re-examine the basis recorded in the evidence. That basis must leave the prerequisite unestablished. Confirm that the system evaluated no rule and that no part of the proposal took effect. |

### 14.1 What the checker uses

The checker works from the evidence. It MUST NOT rediscover the closure from a live system or the
current environment. In both cases, it must leave a gap in the historical evidence as a gap. For
example, a change to the reviewer's standing today cannot establish what standing the reviewer held when
the application was accepted.

The checker re-derives the determination and compares the results. It needs no access to the
running system and does not repeat the execution.

### 14.2 How to report a defect

Non-conformance takes two forms. Report which test failed so the remedy addresses the cause.

| Form | What went wrong | Where to look |
|---|---|---|
| **Ungoverned transition** | A test in §8 failed. Examples include a missing determination, a change under an unestablished or partial closure, incomplete evaluation, a result outside the determination or inadequate evidence. | The mechanism that governs the transition. Adding a rule cannot repair a bypass. |
| **Incorrect determination** | The system reached a determination, and the check against the recorded basis yields a different one. | The rule or its evaluation. More enforcement of the same incorrect decision cannot repair it. |

### 14.3 What a claim covers

A system conforms with respect to a set of transitions when each transition in that set conforms.
A claim about the system must identify the transitions and their evidence. Without them there
is no conformance claim.

This document defines the relation between one transition and its governing requirements.
The Conformance Model explains how the relation extends to an artifact, a governed
representation, an implementation or a system instance. Section 17 gives the requirements
for any account of governed computation.

## 15. Limits of the model

The model deliberately leaves five choices to other documents or implementations.

| Topic | What this document leaves open |
|---|---|
| Time | The model orders a determination before the change it governs. A deadline rule names its clock. The model leaves duration, concurrency and wall-clock scheduling unspecified. |
| Distribution | The state, closure and determination may be together, replicated or partitioned. Their meaning stays the same. |
| Artifact kinds | Concepts such as atomic workflow and record type require no particular artifact kind. A realization may add kinds without changing the meaning of governance. |
| Representation | The model prescribes no encoding, schema or format. |
| Rule expression | A predicate may use any language or notation that supports total, effect-free evaluation. |

## 16. Normative invariants

The identifiers below remain the reference points for conformance. The groups follow the
questions a reviewer asks about a system.

### Determination and evaluation

- **SM-1.** Every change to governed state MUST be a governed transition (§4).
- **SM-2.** A determination MUST complete before the transition it governs occurs.
- **SM-3.** Where a closure is established, a realization MUST reach each determination over the
  complete rule set the closure supplies. A partial evaluation MUST NOT yield a determination.
- **SM-4.** Where a closure cannot be established, the determination MUST be `refuse` (§7.1).
- **SM-5.** Consequences MUST compose by dominance, and no rule may admit what another refuses (§6).
- **SM-5a.** Where several applicable rules constrain, their constraints MUST compose by
  conjunction. A proposal satisfies the composed constraint only where it satisfies every
  constituent constraint (§6).
- **SM-6.** A predicate's evaluation MUST NOT alter governed state.

### Refusal and application of the result

- **SM-7.** A refused proposal MUST NOT partly proceed (§9).
- **SM-7a.** An admitted transition MUST NOT come to rest having applied part of what its
  determination permits. Where a realization can apply a transition partly, it MUST determine what
  state results (§8.2).
- **SM-7b.** A realization MUST establish the closure for the state the transition applies to (§8.1).

### Evidence, change and repeatability

- **SM-8.** Every determination MUST produce evidence adequate by §13.
- **SM-9.** Transformation of the declarations MUST itself be a governed transition (§10).
- **SM-10.** The same `(S, π, C)` MUST yield the same determination. The same determination applied
  to the same governed state MUST permit the same resulting state (§12).
- **SM-11.** A realization MUST determine a genesis transition reflexively, against the closure its
  proposal declares. It MUST also satisfy the profile it claims, and it MUST NOT be exempt from §8 (§11).

### Verification and standing

- **SM-12.** A conformance check MUST re-evaluate the closure and rules recorded in evidence. For a
  closure failure, it MUST re-examine the recorded basis of that failure instead. It MUST NOT rediscover
  a closure from a live system or current environment (§14).
- **SM-13.** Every proposal MUST name its principal. A realization MUST admit a proposal only where
  its closure gives that principal standing. Otherwise the determination MUST be `refuse` (§6,
  §7.1).

### Specification and binding

- **SM-14.** A specification MUST satisfy every rule that applies to it from this family, from its profile
  and from its domain. A later source MUST NOT permit what an earlier one rules out (§2.2).
- **SM-15.** A domain MUST leave each declaration of its platform as the platform declared it (§2.2).
- **SM-16.** A check of a specification MUST end, and MUST depend only on the specification and on fixed,
  declared inputs (§2.3).
- **SM-17.** For each rule about runs, a specification MUST declare how the system enforces the rule. It
  MUST also declare what that enforcement rests on (§2.3).
- **SM-18.** Each binding MUST state which name it ties, which real thing it ties the name to, and its
  basis. A realization MUST take each fact from the binding that supplies it (§2.5).

### Capabilities and ownership

- **SM-19.** Within a domain, each specified business capability MUST belong to exactly one atomic workflow,
  and each atomic workflow MUST carry exactly one (§2.9).
- **SM-20.** A specification MUST include every capability its policy requires, and only capabilities its
  policy permits. The policy of an inner part MUST permit only what the policy of the part around it
  permits (§2.8). A check of any of these MUST compare capabilities by their declared identity, and MUST NOT
  compare their descriptions (§2.9).
- **SM-21.** Each atomic workflow and each record type MUST belong to exactly one subdomain. Only an atomic
  workflow may decide a business change. An interaction MUST belong to the workflow that receives it,
  and MUST NOT choose a change (§2.7).

## 17. Conformance requirements for an account of governed computation

The Conformance Model and the Conformance Test Specification define conformance subjects,
claims, levels and demonstration procedures. This document supplies the semantic requirements
they use.

Any account of governed computation, whether supplied by another document in this family or
by an implementation, must satisfy every requirement below.

| Subject | Requirement |
|---|---|
| Form of a change | Describe every change of governed state as a transition under §4. |
| Governance | Require every test of §8 that applies to the case, for every transition it treats as governed. |
| Refusal | Treat refusal as a completed outcome with the effect specified in §9. |
| Composition | Combine consequences by dominance and refuse when the closure cannot be established (§§6–7). |
| Standing | Admit a proposal only when the closure gives its principal standing. |
| Evidence | Produce evidence adequate under §13 for every determination. |
| Origin | Constitute the first baseline only as §11 permits. |
| Continuity | Change governed state only through governed transitions, including changes to declarations. |
| Ownership | Assign one owner to each decision, fact and connection (§§2.6–2.7 and 2.9). |
| Policy | Keep specified behavior within policy and each inner part within its enclosing part (§§2.8–2.9). |

## Term index

This document introduces the terms **language**, **specification**, **complete**, **history**,
**capability surface**, **interaction**, **correct implementation**, **proposal**, **determination**, **transition**, **rule**,
**predicate**, **consequence**, **rule set**, **evaluation**, **governed transition**, **empty governed
state** and **genesis**. The Conceptual Model defines every other term, with the meaning given there.

| Term | Defined in |
|---|---|
| language | §2.1 |
| specification, complete | §2.3 |
| history | §2.4 |
| interaction | §2.7 |
| capability surface | §2.8 |
| correct implementation | §2.10 |
| proposal, determination, transition | §4 |
| rule, predicate, consequence, rule set, evaluation | §5 |
| governed transition | §8 |
| empty governed state, genesis | §11 |
