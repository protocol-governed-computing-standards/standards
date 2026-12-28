# Conceptual Model & Terminology

## 1. Scope

This document defines the concepts of Protocol-Governed Computing (PGC) and the relations among them.
Every document in this family uses the meanings defined here.

Start with one question. **What gives software permission to act?** Section 3 follows the answer from
governing declarations through construction to execution. Sections 4–11 define the terms used along the
way. Consult them as needed.

A definition states what a concept means and which distinctions a realization must preserve. A
realization may use any representation that preserves the full meaning. Other standards specify how to
encode, store, name or build particular representations.

This document defines no artifact kind, prescribes no execution behavior and imposes no implementation
structure. Its normative content is:

- the model in §3;
- the definitions and their exclusions in §§4–11;
- the usage rules in §12, expressed as CM-1 … CM-8 in §13.

Section 14 states how a document conforms.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. How the definitions work

Read each entry in two parts. The opening sentence identifies the concept. Where a reader could confuse a
neighboring concept with it, *Distinguish from* states the boundary. Both parts are normative.

For example, a principal may reach a service and still lack standing to make a request. The distinction
matters because the service must decide whether that principal is entitled to ask.

Three rules govern the vocabulary as a whole:

- **This family defines each concept once.** A later document that needs more than this one supplies refines
  the concept it inherits. It does not redefine the term.
- **A definition is independent of representation.** No definition here requires a file, a format,
  a component, a process or a stage.
- **A PGC term is a term defined here.** A document that needs a new term defines it locally and
  says so. Otherwise someone must revise this vocabulary (§12).

**Reading guide** (informative). The guide points to the authoritative text. It adds no definition.

| If you ask… | Start here | Then consult |
|---|---|---|
| What turns a stakeholder's purpose into something the machine can use? | §4 Business intent, declaration and artifact | §3.3 The three activities |
| Who may ask, and who sets the conditions? | §5 Principal, standing and authority | §6 Surface and profile |
| What fixes the version a run uses? | §7 Sealing, snapshot and baseline | §10 Promotion, supersession and version |
| Who decides a business change? | §8 Atomic workflow and step | §6 Domain and subdomain |
| What can an independent party establish? | §9 Evidence, trace and attestation | §11 Conformance and enforcement |
| How does another standard use these terms? | §12 Normative usage | §§13–14 Invariants and conformance |

## 3. The conceptual model

The definitions in §4–§11 give the concepts. This section gives the model: which concepts stand in
which relations. The model is normative. A realization may represent these concepts however it
likes, but it must relate them as the model relates them.

**Example (informative).** The PGC Model uses the same example.

> A reviewer asks to accept an applicant. The request reaches a declared surface. The caller carries it on
> behalf of a principal. A governing element gives that principal standing to make this kind of request. The
> application may still fail a rule, for example because someone has already decided it.
>
> Before this request arrived, construction admitted the declarations and sealed the snapshot. During the
> run, the workflow applies the declared decision to the facts of this application. Afterwards, evidence
> lets someone who was absent check the result.
>
> Keep three questions separate. Who could reach the service? Who was entitled to ask? What did the
> applicable rules permit in this case?

### 3.1 The four senses of governance

**PGC standardizes how artifacts carry a governance system, and how those artifacts determine construction
and execution.** Ordinary usage applies the one word *governance* to four senses. This family keeps them
apart.

| Sense | What it is |
|---|---|
| **Governance** | the discipline: establishing, enforcing, verifying, evolving, and retiring the conditions under which software may act and may change |
| **Governance system** | the authorities, rules, mechanisms, and evidence through which a particular software system is governed |
| **Governance artifacts** | the declarative representations of that system — the form in which it is carried |
| **Execution of declared behavior** | the runs that realize what those declarations say the system does |

A statement can be true in one sense and false in another. A governance system may be sound even if its
artifacts are incomplete. The artifacts may be complete even when the execution that follows is
inadequate.

**Behavior** always means what the declarations say the system does (§5). A run is one occurrence of its
execution.

This family occupies the **arrows**, not any single sense:

```
Governance ──▶ Governance system ──▶ Governance artifacts ──▶ Execution of declared behavior
                    └──────── what PGC standardizes ────────┘
```

People usually treat software governance as a *practice*: something they do around software. PGC moves
governance *inside* the software, as content the software itself consumes. That content determines what
construction builds and what execution runs. So one statement answers whether PGC is a governance
standard, a software architecture or an execution model.

An artifact is the unit of declared content. It becomes a governing element only when it declares
something that governs another subject. A workflow, a component contract and a constitution are all
artifacts. Of the three, only the constitution is always a governing element. If the two concepts
merged, the difference between governed content and the governance over it would disappear.

### 3.2 The relations

The family relies on the relations below and no others. Two rules constrain the set. Read them before you
follow a chain of relations.

- **Each relation stands on its own evidence.** Nobody may infer one relation from another.
  An element scoped to a subject may still lack authority over it. An artifact may be present and
  not admitted. A constructed thing may still fail to conform. A principal may reach a surface and
  hold no standing there.
- **Position establishes no relation.** Containment, ordering, location and load order relate
  nothing.

The group titles below help you find a relation. They carry no meaning of their own.

**What establishes authority?**

| Relation | Holds between | Meaning |
|---|---|---|
| **declares** | artifact → what it states | the artifact is the statement, not a report of one |
| **governs** | governing element → governed subject | the element determines what the subject may be or do |
| **has authority over** | governing element → subject | by what right the element governs |
| **is scoped to** | governing element → extent | how far it reaches |
| **entitles** | governing element → principal | the principal has standing to present a class of proposal |
| **narrows** | policy → policy | the first permits no more than the second |

**Who owns the work and what can others reach?**

| Relation | Holds between | Meaning |
|---|---|---|
| **belongs to** | transition or interaction → atomic workflow; atomic workflow or record type → subdomain; subdomain → domain | the second owns the first |
| **carries** | atomic workflow → business capability | the workflow alone decides for that capability |
| **composes** | parts → whole | separately owned parts become one governed whole |
| **exposes** | domain → surface | what is reachable across a boundary |

**How does a change become executable?**

| Relation | Holds between | Meaning |
|---|---|---|
| **transforms** | baseline × purpose → baseline | one governed state becomes the next |
| **admits** | closure → artifact | the artifact becomes part of the system |
| **constructs** | declarations → snapshot | construction produces the authorized representation |
| **supersedes** | governed thing → governed thing | one replaces another, references resolved |

**What happens during a run?**

| Relation | Holds between | Meaning |
|---|---|---|
| **starts** | trigger → atomic workflow | a run of the workflow may begin on that trigger |
| **calls** | step → component contract or operation | the step reaches its work through that interface |
| **reads** | atomic workflow → record type | a run of the workflow may use facts from records of that type |
| **changes** | atomic workflow → record type | a run of the workflow may create, change or remove records of that type |
| **announces** | atomic workflow → event | a commit of the workflow makes that fact known |
| **realizes** | component → component contract | the component does what the contract declares |
| **binds** | binding → declared name × real thing | the name stands for that thing in one environment |
| **executes** | runtime × snapshot → result, evidence | determined behavior is realized |

**What can a party check afterwards?**

| Relation | Holds between | Meaning |
|---|---|---|
| **evidences** | record → determination or occurrence | a party can establish afterwards what happened |
| **conforms to** | subject → requirements | the subject satisfies them, demonstrably |

### 3.3 The three activities

A governed system's life consists of exactly three activities.

| Activity | Question | Input | Result |
|---|---|---|---|
| Transformation | What shall the declarations say? | Purpose and the current baseline | Declarations for the proposed change |
| Construction | Which declarations may enter the executable representation? | The declarations under judgment | The authorized snapshot, when construction succeeds |
| Execution | What occurs under that snapshot? | The authorized snapshot, state and governed inputs | Result and evidence |

These activities connect four states: *purpose → declarations → snapshot → result and evidence*. Each
activity produces evidence, and the system keeps it. For the next change, the baseline is the snapshot then
in force. Section 10 explains when promotion changes that baseline. PGC Model §11 covers the first baseline.

- **Transformation** determines what the declarations are. Its input includes the current baseline.
  If the baseline did not change, the system did not change.
- **Construction** determines whether those declarations may exist, and produces the authorized
  representation. It decides admissibility, never adequacy.
- **Execution** realizes what the snapshot already determines. It originates nothing.

Each activity is also a governed subject, transformation included. So one model governs every change.

This is a model of *activities and their authority*, not of components. One agent may perform all
three activities, and three agents may divide one. What stays fixed is which activity holds which
authority. **Construction determines what may be executed. Execution realizes what the snapshot
determines.** Neither activity takes the other's part. The authority chain runs:

```
governance → declarations → construction → authorized snapshot → execution
```

Each link determines the next and reaches no further. The declarations state the behavior, and the
snapshot carries it. Construction determines which declarations may reach the snapshot. This division is
the source of everything the family requires about determinism, replay, refusal and evidence.

## 4. Foundational concepts

### Purpose

<a id="term-protocol-governed-computing"></a>**Protocol-Governed Computing (PGC).** A model of computing in which explicit, machine-consumable
declarations, sealed into versioned snapshots, determine what software may construct and may execute.
Software constructs and executes only what those declarations authorize.

<a id="term-governed-system"></a>**Governed system.** A system whose construction and behavior depend on explicit governing
declarations. Its code realizes those declarations and decides nothing in their place. When an action
needs a declaration that is missing, the system does not act.

<a id="term-business-intent"></a>**Business intent.** The purpose that stakeholders state for a system. People work out the system's
declarations from its business intent and its requirements.

- *Distinguish from a declaration.* A declaration determines the system. Business intent explains why
  someone wrote the declaration. A machine consumes the declaration alone.

<a id="term-business-capability"></a>**Business capability.** A business decision or action that a system must be able to carry out, such
as accepting an applicant. A declaration gives each capability its identity. People fix its meaning and
scope there, whatever name a workflow gives it. Within a domain, exactly one atomic workflow carries each
capability.

- *Distinguish from a component contract.* A business capability is what the system can do for its
  stakeholders. A component contract is an interface through which one step reaches its work.

### Declared content

<a id="term-declaration"></a>**Declaration.** A machine-consumable statement that establishes a governed fact, constraint,
relationship or permitted behavior. A declaration is the decision itself. It does not describe a
decision made elsewhere. Declarations are the substance of PGC.

- *Distinguish from documentation.* Documentation describes a system and has no effect on it. A
  declaration determines the system. A system that diverges from its declaration is in violation,
  not merely out of date.
- *Distinguish from configuration.* Configuration parameterizes behavior that already exists. A
  declaration establishes whether the behavior exists at all.

<a id="term-declarative"></a>**Declarative.** The property of stating governed facts, constraints, relationships and permitted
behavior without prescribing the procedure that realizes them. A declarative statement may state
what must, may or must not occur. It omits the control procedure that brings that about.

- *Distinguish from imperative.* The line does not fall between *what* and *what to do*. An
  obligation states what must be done, and it is declarative. The line falls between the governed
  semantics and the steps that realize them. The declaration carries the semantics. The steps lie
  outside it.

<a id="term-artifact"></a>**Artifact.** A single, bounded, identified declaration, together with everything needed to interpret
it. The artifact is the unit of identity, of governance and of change. People and systems govern,
supersede and reference things one artifact at a time. They version them one snapshot at a time.

<a id="term-artifact-kind"></a>**Artifact kind.** The declared classification of an artifact. It determines what the artifact may
declare, what it must carry and what may be said about it. The artifact's own declaration states its
kind. Nobody infers the kind from the artifact's name, location or content.

<a id="term-governed-subject"></a>**Governed subject.** Whatever a governing element applies to: an artifact, a class of artifacts, a
construction, an execution, a boundary, or another governing element. Governance is always
governance *of* something. A governing element with no subject governs nothing.

## 5. Governance

### What governs

<a id="term-software-governance"></a>**Software governance.** The establishment, enforcement, verification, evolution, and retirement of
the rules, constraints, authorities, and evidence that determine what software **may do, must do,
and must not do** within a defined context of use, across its lifecycle, in pursuit of a defined
purpose.

The definition has four dimensions and one span. Each one carries weight:

| Dimension | Establishes |
|---|---|
| **Rules** | normative requirements — what must hold |
| **Constraints** | limits on behavior — what may and may not occur |
| **Authorities** | who or what may authorize an action or a change |
| **Evidence** | demonstration that the rules were in fact followed |

The **span** is the whole lifecycle, from inception to retirement. Governance must cover who may
change what software does, as well as what it does. Without the first, it is incomplete where it
matters most. *Who or what may change what the software does* is a governance question, not a
process question. This family treats it as one throughout.

<a id="term-governance"></a>**Governance.** The rules, constraints, authorities and evidence that determine what software may do,
must do and must not do, together with the work of keeping them in force. In this family, the
unqualified term always means *software governance* as defined above. It is the governance of the
software itself: its construction, its execution and its change.

- *Distinguish from governance as subject matter.* A governed system may have a domain whose
  business is governing something in the world, such as agents, transactions, licences or people.
  That domain is an application built with this family. Its rules are business declarations like
  any other. They are not the governance this family defines, and a document MUST NOT conflate the
  two. One determines what the software may do. The other is what some software does.
- *Distinguish from adjacent governance disciplines.* Corporate, data, hardware and IT governance lie
  outside this family's scope. A governed system may have to meet an obligation from one of them.
  That obligation enters as a declaration like any other. From then on, software governance governs
  it.
- *Distinguish from review.* People review a system and judge it.
  Governance is content the system holds, and it determines what the system can do. A system can
  pass review and still be ungoverned, if nothing in it changed.
- *Distinguish from policy.* Policy is the part of governance that says what must hold. Governance also
  says by what authority a policy binds, what enforces it and what evidence shows it. A governing
  declaration and its enforcement are inseparable. An unenforced governing declaration is a defect,
  not a weaker form of governance.

In PGC, governance is a property of the system. The system carries it inside, as declarations it
consumes. Nobody applies it to the system from outside as a discipline (§3.1).

<a id="term-governing-element"></a>**Governing element.** A declaration whose subject is another part of the system, rather than its
own behavior. Governing elements determine what may exist, what must hold, who may act and what is
exposed.

<a id="term-policy"></a>**Policy.** The declarations that say what a scope requires, what it permits and what it rules out.
Policy bounds behavior and bindings. The policy of an inner scope may narrow what the scope around it
permits, and never widen it.

<a id="term-behavior"></a>**Behavior.** The declarations that say what a system does: its workflows, their steps, and the
results they return or the events they announce. Behavior claims one policy, and construction judges
it against that policy.

- *Distinguish from policy.* Compare two well-formed specifications that differ in one declaration
  alone. When one of them does more, that declaration is behavior. When one of them may do more,
  because fewer refusals apply, that declaration is policy.

<a id="term-binding"></a>**Binding.** A declaration that connects a declared name to one real thing in an environment, and
states the grounds for relying on that connection. A binding adds no meaning to the name.

- *Distinguish from policy.* Policy sets the bounds of every binding. Each binding stays inside them.
- *Distinguish from evidence.* A binding says what the system relies on. Evidence says what happened.

### Who may ask

<a id="term-principal"></a>**Principal.** The party on whose behalf someone presents a proposal. A principal may be a person, a
system, or a class of either. A principal holds no authority of its own. Governing elements decide
what it may present.

- *Distinguish from the caller.* A caller is whatever reaches a surface and carries the proposal,
  such as a tool, a process or a connection. The principal is the party the caller acts for. A caller
  that reaches a surface establishes nothing about the principal.
- *Distinguish from artifact identity.* Identity & Addressing specifies how a system identifies an
  artifact. A profile decides how a system identifies a principal. The two questions have different
  answers and different evidence.

<a id="term-standing"></a>**Standing.** A principal's entitlement to present a class of proposal to a subject. Only a
governing element declares standing. A principal never gains it from reach, from position or from
its own claim.

- *Distinguish from reachability.* Reachability is a fact about what a principal can get to.
  Standing is a governed fact about what it may present there.
- *Distinguish from authority.* Authority is a governing element's capacity to bind a subject.
  Standing is a principal's entitlement to ask. A governing element gives standing only under its
  own authority.

<a id="term-authority"></a>**Authority.** The capacity of a governing element to bind a subject. It answers the question *by
what right does this determine that?* Authority is always declared. An element never assumes it and
never gains it by position. An element does not govern a subject because it precedes it, contains
it, or loaded before it.

<a id="term-scope"></a>**Scope.** The extent of a subject to which a governing element applies. Scope answers *how far*.
Authority answers *by what right*. The two are independent. An element may hold authority over a
subject and still have a scope that excludes it.

### What applies

<a id="term-obligation"></a>**Obligation.** What a governing element demands of a subject: something that must hold of the
subject, or something the subject must or must not do. A demand that nothing can evaluate is not an
obligation.

<a id="term-governance-closure"></a>**Governance closure.** The complete set of governing elements that apply to a subject, together with
the determination of how they combine. A closure is *closed* in the strict sense. Governance enters or
leaves it only by a declared entry or exit. A closure that holds no further rules differs from a
closure that the system cannot establish.

<a id="term-admission"></a>**Admission.** The governed act by which a candidate first becomes part of a governed system. The act
has a determination and a result. A thing never joins the system by sitting where the system would
find it.

- *Distinguish from presence.* Presence is a fact about where something is. Admission is a fact
  about what the system has accepted. Presence admits nothing.

---

The Governance Closure & Authority Standard specifies the semantics of authority, scope, standing,
admission and closure: how a realization determines and composes each one. This document specifies
only that they are distinct concepts and that none follows from another.

## 6. Structure and composition

### Boundaries

<a id="term-domain"></a>**Domain.** A bounded region of a governed system that owns its declarations and answers for them. A
domain is a governance boundary, not a directory, a package or a team.

<a id="term-subdomain"></a>**Subdomain.** A part of one domain that owns a set of record types and atomic workflows. A run
changes the records of one subdomain alone.

- *Distinguish from a domain.* A domain is a boundary of governance. A subdomain is a boundary of
  change inside it, and acts under the domain's authority.

<a id="term-surface"></a>**Surface.** What a domain or system exposes to another. A surface is declared. Only what is on the
surface is reachable across the boundary, whatever else exists behind it.

### Combining parts

<a id="term-composition"></a>**Composition.** The act of bringing separately owned parts of a governed system into one governed
whole, on a stated basis for combining them. Composition is an act with a result. Parts that only
sit side by side are not composed.

<a id="term-profile"></a>**Profile.** A declaration of which facilities of this family a governed system selects, constrains
or requires, which values it sets for them, and which conformance claims it must support. A profile
selects. It does not redefine.

<a id="term-platform"></a>**Platform.** A governed composition that provides a defined governance and execution surface for the
workloads and domains composed into it, under a named profile.

- *Distinguish from a thing that can be pointed at.* An act of composition under a profile
  constitutes a platform. No repository, package, deployment or installation is a platform, however
  completely it contains one. The composition and its profile make the platform, and neither is a
  location.

---

The Normative Platform Profile specifies what constitutes a particular platform, how platforms
relate to the profiles that constitute them, and whether any platform is minimal.

## 7. Construction

### Judging candidates

<a id="term-construction"></a>**Construction.** The activity that turns authored declarations into an authorized representation
that may be executed. Construction admits, resolves, validates, constructs, projects, verifies
and attests. This document leaves open how many agents perform it, and whether it runs long before
execution or just before it.

<a id="term-admissibility"></a>**Admissibility.** The property of a candidate declaration that meets the structural and governance
requirements for joining a governed system: that it *may* exist. Construction determines
admissibility. Admissibility says nothing about quality, usefulness or behavioral adequacy.

- *Distinguish from adequacy.* Whether a thing may exist and whether it does what was wanted are
  different determinations, with different evidence. Whatever judges admissibility may not also
  judge adequacy. Otherwise the two merge into one act that nobody can examine.

<a id="term-resolution"></a>**Resolution.** The act of turning a reference into the thing it refers to. Where the family
requires resolution during construction, an unresolved reference is a construction failure. It is
never a condition that execution discovers.

### Representing a decision

<a id="term-projection"></a>**Projection.** A deterministic, machine-consumable representation of governed information, derived
from a defined source. A projection carries meaning already settled. It never adds meaning of its
own.

<a id="term-sealing"></a>**Sealing.** The act that makes a constructed representation immutable and gives it an identity
derived from its content. Once sealed, the representation can change only by becoming a different
representation.

<a id="term-snapshot"></a>**Snapshot.** A sealed, immutable representation of a governed system, identified by its content. It
holds all the governed behavior and declared dependencies that execution needs. Execution consumes a
snapshot only after accepting it.

<a id="term-baseline"></a>**Baseline.** The snapshot that defines what a governed system currently *is*, and from which its
next transformation starts. A system has exactly one baseline at a time. A run changes business
records and leaves the baseline as it is.

## 8. Execution

### Execution and its agent

<a id="term-execution"></a>**Execution.** The activity of carrying out behavior that a snapshot already determines, for given
inputs and a given initial state. Execution evaluates declared conditions, and produces results and
evidence. It originates no behavior.

<a id="term-runtime"></a>**Runtime.** The agent that performs execution. It applies the determinations the snapshot prescribes,
and it evaluates the declared conditions that depend on this run. Its limits define it: it originates no
domain meaning, decides no question of admissibility, and adds nothing to the snapshot it executes. A
runtime is a role, not a component. A realization may fill the role with any number of programs or
processes.

### Declared work

<a id="term-workflow"></a>**Workflow.** A declared structure of governed steps and the transitions between them. It states
which operations may occur, and what follows each outcome. The runtime follows the declared
transitions. It never infers or invents one.

<a id="term-atomic-workflow"></a>**Atomic workflow.** A workflow that carries exactly one business capability. No other atomic
workflow in its domain carries the same one. It decides whether the action may proceed and which changes, if
any, it requires. One subdomain owns it, together with every record type it may change. It is atomic because
one business decision needs one owner, and a split would divide that decision. When it asks another domain
for something, the workflow that receives the request owns the decision there.

- *Distinguish from atomicity.* Atomicity says that changes take effect together. An atomic workflow is
  one business decision, however many steps or components carry it out.

<a id="term-step"></a>**Step.** A position in a workflow's declared structure. At a step, execution calls one declared
operation and reports one of its declared outcomes. A step is part of the structure the workflow
declares. It is never a unit of work formed while the workflow runs.

<a id="term-component-contract"></a>**Component contract.** The declared interface of one unit of computational or external work: its
inputs, outputs and enumerated outcomes. The contract is the entire interface. Execution sees nothing
below it. One component may replace another when it meets the contract and every obligation of the binding,
including declared effects and recovery duties. A matching interface alone is insufficient.

<a id="term-component"></a>**Component.** An executable that realizes a component contract. Execution reaches a component only
through its contract, and only the component its binding names.

### A particular run

<a id="term-trigger"></a>**Trigger.** An occurrence on which a run may begin, by a declared start path. It takes one of five
forms: a command from a principal, an event, a service request, a reply or a deadline. A trigger
offers an occasion. Governance decides whether a run begins.

<a id="term-run"></a>**Run.** One execution of one atomic workflow, from its trigger to its outcome. When an event of a
run starts another workflow, that workflow has a run of its own.

<a id="term-outcome"></a>**Outcome.** One of the results that a contract enumerates. Only enumerated outcomes can occur. A
realization that can produce any other does not meet the contract.

<a id="term-refusal"></a>**Refusal.** The determination that a proposed act may not proceed, because an applicable requirement
is not satisfied or because the system cannot establish which governance applies. The act does not
happen, and the system records the grounds. Refusal is a governed outcome. It is neither an error
condition nor a failure of the mechanism that produced it.

- *Distinguish from degradation.* Degradation continues in a reduced form and hides the violation
  that caused it. Refusal stops and makes the violation the result.

### What can change

<a id="term-governed-state"></a>**Governed state.** State whose location, owner and permitted changes a declaration sets.
Execution maintains governed state. It does not own that state and does not decide its
shape.

<a id="term-record-type"></a>**Record type.** The declaration of one kind of business fact a system stores: its fields, what makes a
record the same record, and the states it passes through. One subdomain owns each record type.

<a id="term-record"></a>**Record.** One stored instance of a record type. Records are governed state. Only an atomic workflow
in the subdomain that owns the record type decides a change to one.

- *Distinguish from evidence.* A record holds a business fact, and a later run may read it. Evidence
  holds what happened, and no determination reads it.

<a id="term-side-effect"></a>**Side effect.** An effect of execution that reaches beyond the governed system's own state. A
declaration names every side effect, and the set is closed. Governance covers a system's ability to
affect the world.

## 9. Evidence

### What the records establish

<a id="term-evidence"></a>**Evidence.** The record that lets a party who did not observe a determination, a construction or an
execution establish it afterwards. A system produces evidence as a governed obligation, not as a
byproduct of running.

<a id="term-trace"></a>**Trace.** Evidence of an execution: the account of what occurred. Execution writes the trace as it
proceeds and never reads it back as an input. A trace has a required scope, and execution records every
occurrence within it. Once a party establishes that the trace is complete for that scope, an absent
occurrence did not happen within it. A trace that lacks a required entry is inadequate.

<a id="term-attestation"></a>**Attestation.** A statement by an identified party that a named artifact or record has a stated
property, such as its integrity or its origin. A verifier relies on it only as far as the verifier
trusts that party. Attestation is about a thing. Evidence is about an event.

<a id="term-provenance"></a>**Provenance.** The derivation relation between a governed thing and what it came from. Provenance
answers *where did this come from*. Evidence answers *what happened*. Attestation answers *who
vouches for it*.

### What repetition requires

<a id="term-captured-input"></a>**Captured input.** A value that a non-deterministic component produces during execution. The system
records it once, where the component produces it, and treats it from then on as a governed input. A
component is non-deterministic when its declared inputs do not determine its result: it reads a clock,
draws a random value, or asks something outside the governed system. A captured input is an input. It is
neither a decision nor evidence.

- *Distinguish from observational content.* Observational content may vary between executions and
  never affects a governed consequence. A captured input may affect governed consequences. So the
  system records it, and holds it constant wherever anyone compares two executions.
- *Distinguish from evidence.* Evidence records what happened and is never an input. The system
  holds a captured input in its own record. Evidence refers to that record. It is not that record.

<a id="term-determinism"></a>**Determinism.** The property that the same governed input, against the same sealed representation
and the same initial state, determines the same result and the same governed consequences. Governed
input includes every captured input. Determinism also requires that the evidence of the execution
stays sufficient to establish that determination. Determinism follows from where behavioral
authority sits. It is not a feature of the execution agent.

- *Distinguish from byte-identical evidence.* Evidence may carry observational material, such as
  when a thing occurred, what vouched for it, or what the environment was. That material may vary
  between executions while every governed consequence stays the same. The Evidence, Attestation &
  Provenance Standard specifies which parts of evidence are deterministic and which are
  observational. Determinism is a property of the determination, not of every byte of the record.

<a id="term-replay"></a>**Replay.** The re-execution of a past run from the same sealed representation, the same initial
state and the same inputs. Where the past run captured an input, replay takes the recorded value, and
never re-invokes the step that produced it. Replay re-executes an artifact. It does not reconstruct an
environment.

## 10. Change

### Changing a baseline

<a id="term-transformation"></a>**Transformation.** The governed act that produces a governed system's next baseline from the current
one, or its first baseline at genesis. Transformation is itself a governed subject, with its own
declarations, determinations and evidence. It is not a process that surrounds a governed system and
stands exempt from it.

- *Distinguish from authoring.* Authoring produces a candidate beside the system. A transformation
  produces a baseline. If the baseline did not change, the system did not change.

<a id="term-candidate"></a>**Candidate.** A proposed part of a governed system that awaits admission. People may store and
examine it. Until the system admits it, it is no part of the system.

<a id="term-promotion"></a>**Promotion.** The governed act that installs an admitted candidate as the new baseline. Promotion is
the moment a governed system changes. It verifies integrity and re-judges nothing. It relies only on
determinations the system has already reached.

### What keeps its identity

<a id="term-supersession"></a>**Supersession.** The relation by which one governed thing replaces another, together with the rules
for what becomes of references to the replaced thing. The successor always declares it. Deleting,
renaming or abandoning a thing does not supersede it.

<a id="term-version"></a>**Version.** A declared identifier of a snapshot's content. A change of meaning in any artifact is a
new snapshot. The artifact keeps its identity, and the snapshot that holds it fixes its meaning.

- *Distinguish a snapshot's identity from an artifact's identity.* A snapshot's identity comes from its
  content, so different content means a different snapshot. An artifact keeps its declared identity across
  snapshots, even when its meaning changes. A rule that compares identities names which one it compares.

## 11. Conformance

### Making a claim

<a id="term-conformance"></a>**Conformance.** The relation between a subject and the requirements that apply to it, when the
subject satisfies them and evidence lets an independent party establish that it does.

<a id="term-conformance-subject"></a>**Conformance subject.** What a conformance claim is about. A claim must name its subject. Without a
subject it is not a claim. The Conformance Model §3 sorts subjects into seven classes, and treats a system
instance as a composite of them. Evidence about one subject does not discharge a claim about another.

### What the system must maintain

<a id="term-enforcement"></a>**Enforcement.** The activity by which a governed system evaluates the obligations that apply,
determines what follows and carries it out, refusal included. Enforcement is something the system
does. Conformance is a judgment about the system. A system may enforce perfectly and still fail to
conform.

<a id="term-invariant"></a>**Invariant.** A property required to hold of a governed system at all times, not at one moment or on
one path. An invariant must hold everywhere, not only where something checks it. A property that
holds only under a check belongs to the check, not to the system.

## 12. Normative usage

Use this section when writing or revising another document in the family.

- A document of this family MUST use the terms defined here with the meanings defined here.
- A document MUST NOT redefine a term defined here. Where it needs more, it MUST refine the inherited
  concept and say what it is refining.
- A document that introduces a term not defined here MUST define it. It MUST NOT define the term so
  that it overlaps a term defined here. Two names for one concept is a defect.
- A document MUST preserve each distinction that §4–§11 draws as *distinguish from*. A document that
  treats two distinguished concepts as one is non-conforming, even if its requirements are otherwise
  sound.
- A profile MUST NOT alter the meaning of any term defined here. A profile may select facilities. It
  may not rename or re-scope a concept.
- The document whose subject matter principally establishes a term MUST define it. Two cases follow:
  - A term belongs here if several parts of the family need it and its identity depends on no later
    standard's mechanism.
  - A term belongs to a later standard if it exists principally because of that standard's subject
    matter. This document MUST NOT define it.

  **Semantic primacy decides ownership, never the order in which documents appear.** The contrary
  rule would turn this document into a warehouse for every term written down first.
- A change that adds, removes or alters a definition here is a revision of this document. Whoever
  revises it re-examines every document that used the affected term. A terminology change is never
  editorial.

## 13. Normative invariants

### Meaning

- **CM-1.** A document of this family MUST use the terms defined here with the meanings defined here
  (§12).
- **CM-2.** A document MUST NOT redefine a term defined here. Where it needs more, it MUST refine the
  inherited concept and state what it is refining (§12).
- **CM-3.** A document introducing a term not defined here MUST define it. It MUST NOT define the term
  so that it overlaps a term defined here (§12).
- **CM-4.** Every document that relies on a distinction drawn in §4–§11 as *distinguish from* MUST
  preserve it (§12).
- **CM-5.** A profile MUST NOT alter the meaning of any term defined here (§12).

### Relations

- **CM-6.** A document MUST relate the concepts as §3 relates them. It MUST introduce no relation §3
  does not provide, and MUST NOT draw an inference between relations that §3.2 forbids (§3, §14).

### Revision and ownership

- **CM-7.** A change that adds, removes or alters a definition here MUST be a revision of this
  document. Whoever makes that revision MUST re-examine every document that used the affected term
  (§12).
- **CM-8.** The document whose subject matter principally establishes a term MUST define it. A
  document MUST NOT assign ownership of a term by the order in which documents appear (§12).

## 14. Conformance

The conformance subject for this document is a specification document in this family. Evaluate
implementations under the standards that govern them.

A document conforms to this document when all of the following hold:

- Each PGC term it uses is either defined here and used with that meaning, or defined by the
  document itself without overlapping the vocabulary here.
- It preserves throughout every *distinguish from* distinction it relies on.
- It relates the concepts as §3 relates them. It introduces no relation §3 does not provide, and no
  inference between relations that §3.2 forbids.
- Its own subject matter principally establishes every term it defines. None of those terms belongs
  here or to another standard.
- None of its requirements depends on a reading of a term that this document excludes.

A conflict between this vocabulary and another document of the family is a defect in one of them.
The family resolves it by ruling, and by revising the document found wrong. It never lets both
documents carry a term in two senses.
