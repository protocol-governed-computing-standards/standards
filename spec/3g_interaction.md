# Interaction

## 1. Scope

Something always sets a run in motion: a person asks, another run finishes, or time passes. This
document specifies how runs start and how one run leads to another.

| Question | Where to look |
|---|---|
| How does one decision lead to the next? | §2, an example |
| What may start a run? | §3, five triggers |
| What must be declared before anything can start? | §4, the start path and the grant |
| In which order does a system check a request? | §5 |
| What does a run tell others? | §6, events |
| How does an event reach those who wait for it? | §7, delivery |
| How does a process wait for something? | §8, joins and deadlines |
| How can a start end? | §9 |

The Execution Model specifies what happens inside a run. Records & Transactions specifies what a run
changes. The Governed Interaction Boundary specifies how a request from outside becomes a trigger.
Composition & Federation adds the manifest's permission when a trigger crosses between domains.

This document introduces the terms **start path**, **grant**, **guard**, **delivery**, **parked
delivery**, **join** and **deadline**. It refines *grant*, which the PGC Model lists among the four
bindings. The Conceptual Model, the PGC Model, Part II or an earlier document of Part III defines every
other term it uses.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. A chain of runs

This example is informative.

> A customer places an order. It ships once somebody has paid for it and picked it.
>
> 1. The customer asks for the order. A run creates it, in the state *ordered*, and announces "order
>    placed".
> 2. The customer pays. A run moves the order to *paid* and announces "order paid".
> 3. The shipping workflow waits for that event. It finds the order unpicked, so it starts nothing.
>    Picking will start it later.
> 4. The warehouse picks the order. A run moves it to *picked* and announces "order picked".
> 5. The shipping workflow takes that event, finds the order *picked*, and ships it.
>
> An order that stays unpaid for an hour expires. Time starts that run.

Each run decided one thing. The state of the order remembered how far the process had come. Nobody ran
the process as a whole.

## 3. Five triggers

| Trigger | What happened | Who may cause it |
|---|---|---|
| **Command** | A principal asks for an action | A person or a system, with standing |
| **Event** | A run committed and announced a fact | A run of this domain or of another member |
| **Service request** | Another member asks for an action | A member that the manifest permits |
| **Reply** | Another member answers a request | The member that was asked |
| **Deadline** | A record stayed in one state for a declared time | The platform's scheduler |

**A trigger offers an occasion. The receiver decides.** An event reports what happened and orders
nothing. The run that announced it neither knows nor chooses who acts on it.

**A trigger and its path only connect.** Every choice of a business change belongs to an atomic workflow
(AI-23).

## 4. The start path and its grant

Two declarations must exist before a run can start.

A <a id="term-start-path"></a>**start path** says how one trigger reaches one workflow. It names the trigger, and it says where each
input comes from: a value the trigger carries, or a fixed value the path states.

A <a id="term-grant"></a>**grant** gives permission to start one workflow along one start path. It is a binding (Governance
Semantic Ontology §3.1). It names:

- the trigger it admits;
- for a command, the principals or principal roles that may ask;
- the facts about the principal that the platform must have proved first;
- the owner's reason.

| Path | Grant | Result |
|---|---|---|
| declared | declared | a run may start |
| declared | missing | nothing starts |
| missing | declared | nothing starts |

The two answer different questions. The path says *how* a trigger arrives. The grant says *whether* it
may start anything. The domain's policy bounds both, so no grant can permit what policy rules out.

A <a id="term-guard"></a>**guard** is a condition that must hold before a start path or a step goes on, such as "the order
is picked". A guard tests and chooses nothing. The state may change between the test and the commit.
So the system checks the guard again when the run commits (PGC Model §8.1).

## 5. The order of checks

A refusal can give something away. "That applicant is already accepted" tells a stranger that the
applicant exists. So a system checks who is asking first, and reveals facts only to those who may learn
them.

For a command, the system checks in this order:

1. the facts about the principal that the grant needs;
2. the role in which the principal acts;
3. the shape and type of each input;
4. the principal's relation to the record;
5. the acts that policy keeps apart (Governance Closure & Authority §3.8);
6. the domain's rules and the guard.

When a request fails an early check, its caller learns nothing about the later ones.

## 6. Events

An event records that a run committed (Execution Model §8). An event declaration states its name, its
meaning, the values it carries and its **subject**: the one record the fact is about.

- **A run that commits record changes announces one event.** A refused or failed run announces none.
- **The event commits with the changes** (RC-4). So the event exists exactly when the fact does.
- **An event carries only declared fields of the records its run changed.** It leaves out every value
  that someone may erase (CO-10).
- **An event never changes.** A correction is a new event.
- **An event names its cause.** A reader can follow a chain of runs back to the person or the deadline
  that began it.

A system may also announce an event for a run that only reads.

## 7. Delivery

A <a id="term-delivery"></a>**delivery** brings one event to one start path. The receiver may be slow or broken, and the system
may stop halfway. Four guarantees make chains of runs dependable.

| Guarantee | Meaning |
|---|---|
| **Every path hears it** | Each start path that takes the event receives it. A slow receiver delays only itself |
| **It takes effect once** | The system may deliver twice. Once a path has handled the event, a second delivery changes nothing |
| **Order for each record** | Events about one record arrive in the order they committed. Events about different records may arrive in any order |
| **Failure has an owner** | After a declared number of failed attempts, the system sets the delivery aside |

A <a id="term-parked-delivery"></a>**parked delivery** is one that the system set aside after repeated failure. A named party answers for
it and releases it. It holds back later events about the same record on the same path, because those
must stay in order. All other events go on.

## 8. Waiting

A run is short. It ends with one outcome. **A process that waits keeps the wait as the state of a
record.** The order in §2 waits in the state *paid*. Anyone can see what waits, and for what.

### 8.1 Joins

A <a id="term-join"></a>**join** is a start path that takes an event only while the record the event concerns stands in a
listed state. In §2, shipping joins two facts: paid and picked. Whichever comes second finds the order
ready.

If two such events arrive together, both may pass the guard. Once one run
commits and makes the guard false, the check at commit stops the other (RC-5).

### 8.2 Every arrival has an answer

An event can find its record in any state that its lifecycle allows. For each of those states, the
design says one of these:

- this path takes the event;
- a later event or deadline will start the workflow;
- a workflow keeps the fact for later;
- the event no longer matters, and why.

Without an answer, a payment that arrives after an order expired would vanish. Construction works out
the states from the lifecycle and refuses a design that leaves one open.

A reply counts only for the latest request. An answer to an older request changes nothing.

### 8.3 Deadlines

A <a id="term-deadline"></a>**deadline** is a trigger that arises when a record has stayed in one state for a declared time.
The time counts from the moment the record entered that state. If the record has moved on, the
deadline starts nothing.

**Time enters a run only as a declared trigger or a captured input.** The platform's scheduler reads the
clock. A workflow never does, so a run gives the same result when a verifier repeats it.

### 8.4 Circles

Runs that start one another can form a circle: A starts B, and B starts A. Left alone, it may never stop.
So every circle of automatic starts passes through a deadline or a person.

## 9. How a start ends

An event may reach several start paths, and each path then has a delivery of its own. The system may also try
a failed delivery again. So endings belong to attempts. **Each attempt to start a run reaches exactly one of
five endings, and each ending leaves evidence.**

For example, one path commits while another fails. The second path tries again. Its first failure stays on
record, and the change that the first path committed stands.

The system makes at least one attempt for each trigger, at each start path that takes it. A command or a
service request that no path takes ends in refusal. An event that no path takes starts nothing, and nobody
owes it an attempt.

| Ending | Meaning | Records changed | Event |
|---|---|---|---|
| **Refused** | The trigger lacked a path, a grant or a proved fact | none | none |
| **Not taken** | The guard was false, so no run started | none | none |
| **Declined** | The workflow judged the case and said no | none | none |
| **Failed** | The run could not finish | none | none |
| **Committed** | The workflow decided, and its changes hold | all it decided on, which may be none | one, when it changed records. A run that only read may announce one (§6) |

A caller may ask again after any ending. After *committed*, a repeat gets the first outcome. After any other
ending, the system judges the request afresh. Records & Transactions §7 says which repeats it refuses
(RC-7).

A delivery counts as handled after any ending but *failed*. Handling it may leave every record as it was.
After a declared number of failures, the system parks the delivery (§7). The delivery then stays open until
the party who answers for it releases it. This document cannot promise that the party will act.

An uncertain outcome (Records & Transactions §8) is a committed ending.

## 10. What this document leaves open

- **How a system carries events:** queues, logs, brokers and partitions are its own choice.
- **How many attempts** a delivery gets before the system parks it. A profile states the number.
- **How often the scheduler looks at the clock,** and so how late a deadline may fire.
- **How a platform proves a fact about a principal.** A profile states which methods it accepts.

## 11. Normative invariants

### Starting a run

- **IA-1.** Each start path MUST pair with exactly one grant for the same trigger. A run MUST start only
  along a declared path, under its grant (§4).
- **IA-2.** A grant MUST stay within its domain's policy. A system MUST have proved each fact about the
  principal that the grant needs before the run starts (§4).
- **IA-3.** A start path MUST fill each required input from a value its trigger carries or from a fixed
  value the path states (§4).
- **IA-4.** A trigger, a path, a grant or a guard MUST NOT choose a business change (§3, §4).
- **IA-5.** A system MUST prove the facts about a principal before it runs any check whose answer could
  reveal a role, a record or a value to the caller (§5).

### Announcing and delivering

- **IA-6.** A run that changes records MUST announce exactly one event. A run that does not commit MUST
  announce none (§6).
- **IA-7.** An event MUST name its subject where it carries a record. It MUST carry only declared fields
  of records its run changed (§6).
- **IA-8.** Each event MUST reach every start path that takes it, and MUST take effect there at most once.
  A system MUST handle each delivery or, after a declared number of failures, MUST park it with a named party
  who answers for it (§7, §9).
- **IA-9.** Events about one record MUST reach each start path in the order they committed (§7).

### Waiting and ending

- **IA-10.** A join or a deadline MUST name a state that the record can reach and leave. A deadline MUST
  state its time (§8.1, §8.3).
- **IA-11.** For each state in which a trigger can find its record, a design MUST say what happens to
  the trigger. Construction MUST refuse a design that leaves one unanswered (§8.2).
- **IA-12.** Every circle of automatic starts MUST pass through a deadline or a person (§8.4).
- **IA-13.** A system MUST make at least one attempt for each trigger, at each start path that takes it. It
  MUST refuse a command or a service request that no path takes. Each attempt MUST reach exactly one ending
  of §9, and that ending MUST leave evidence (§9).

## 12. Conformance

The conformance subject of this document is an **interaction**: a trigger and the system's response to it,
with the path, the grant and the workflow it reaches, where they exist.

An interaction conforms when all of these hold:

- each path has one matching grant, both stay within policy, and the system refuses a start that lacks either
  (IA-1 to IA-4);
- a refused caller learned nothing they may not know (IA-5);
- a run that changed records committed exactly one event with its changes, and a run that did not commit
  announced none (IA-6, IA-7);
- the event reached each path that takes it, in commit order for its record. It took effect there at most
  once, or the system parked it (IA-8, IA-9);
- every wait can end, and every attempt has an ending on record (IA-10 to IA-13).

**Take something away and look again.** Remove the grant, and nothing may start on that path. Deliver again an
event that a path has handled, and the records must stay as they were. Send two events to a join whose first
commit makes its guard false, and one run may commit that change. A chain that works on a good day has shown
none of this.

The Conformance Model and the Conformance Test Specification specify how a party claims and demonstrates
this.
