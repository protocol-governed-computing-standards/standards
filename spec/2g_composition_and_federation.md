# Composition & Federation

## 1. Scope

Many systems join domains that different parties own. This document specifies how those domains form
one governed whole while each one keeps its own authority.

| Question | Where to look |
|---|---|
| What does a joined system look like, from start to finish? | §2, an example |
| Who sees the system as one whole, and who holds authority? | §3 |
| What is a federation? | §4 |
| Which releases work together, and who agreed to that? | §§5–6, the manifest and its acceptance |
| What may pass between two domains, and who permits it? | §7, crossings |
| What do the members owe one another? | §8, duties |
| How does a member join, leave or change places with another? | §9 |
| When is the whole ready? | §10 |

Governance Closure & Authority specifies what an authority is. Domain Profiles specifies what a domain
declares. This document specifies what happens **between** domains. The Execution Model specifies events
and runs. Interaction specifies how one starts the other.

This document introduces the terms **manifest**, **member**, **subsystem**, **crossing**, **published
event**, **service contract**, **service request**, **local copy**, **duty** and **governed exit**. It
refines *composition* from the Conceptual Model and *federation* from Governance Closure & Authority. Part I
or an earlier document of Part II defines every other term it uses, except *event*, which the Execution
Model defines.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. One composition, from start to finish

This example is informative. It continues the applicant example of the PGC Model.

> A *people* domain decides who becomes a user. An *accounts* domain, owned by another party, opens accounts
> for accepted users.
>
> 1. Each domain names the composition in its own profile. That is how its authority agrees to join.
> 2. A manifest pins one release of each domain. It lists one crossing: accounts may receive the event
>    "applicant accepted".
> 3. A reviewer accepts an applicant. The people domain commits the acceptance and announces the event.
> 4. The event crosses, because the manifest lists it. The accounts domain checks its own grant, and
>    then opens an account under its own rules.
> 5. Later the user asks to be forgotten. A duty in the composition says that each member settles the
>    request and reports back in time.

Two authorities took part, and each decided only its own matters. The manifest decided what could pass
between them. It decided nothing inside either domain.

## 3. Two views of one system

People look at the same domains in two ways (PGC Model §2.6).

| View | Follows | Groups domains into | Holds authority |
|---|---|---|---|
| **Stakeholder** | purpose | a system, made of subsystems | no |
| **Governance** | authority | compositions of domains that stand side by side | yes, in each domain |

A <a id="term-subsystem"></a>**subsystem** groups the domains that serve one major business purpose, such as finance. It gives
stakeholders a place to state the capabilities they expect. They can then check that the domains of the
subsystem together provide each one. Several parties may provide the domains of one subsystem.

**A subsystem carries no authority.** Its domains keep all of it. So a change of grouping changes
nothing about who governs what.

Responsibility divides level by level.

| Level | View | Question for the designer |
|---|---|---|
| System | Stakeholder | Which outcomes must the system provide? |
| Subsystem | Stakeholder | Which domains together serve this purpose? |
| Domain | Governance | Which party governs these capabilities? |
| Subdomain | Governance | Which records change together? |
| Atomic workflow | Governance | Which one capability does this workflow carry? |

## 4. Composition and federation

A **composition** of domains joins them through a manifest (§5). A <a id="term-member"></a>**member** is a domain that the
manifest joins, by the identity of one sealed release.

A composition is a **federation** when both of these hold:

- its members answer to two or more distinct authorities (Governance Closure & Authority §3.2, §3.3);
- each of those authorities accepts the composition (§6).

A composition whose members all answer to one authority is a composition and no more. Two regions of one
authority's concerns do not make a federation.

**Federation is a relation, and the manifest records it.** The relation holds among authorities. Nobody
admits a relation. A system admits, seals and supersedes the manifest. The manifest is a normative
element (Governance Semantic Ontology §3), because it says which interactions may occur.

**A composition refers to its members. It does not contain them.** Each member keeps its identity, its
authority, its records and its own schedule of releases. A domain may be a member of several compositions.

This document adds no relation to those of the Conceptual Model (§3.2 there). The manifest *composes*
members and *governs* crossings. A duty *governs* the members it binds. A crossing carries a trigger. The
trigger *starts* a run only where the receiving workflow's path, grant and conditions allow it.

## 5. The manifest

A <a id="term-manifest"></a>**manifest** is the declaration that joins domains into one composition. It lists:

- each member, by the identity of one sealed release;
- each published event that one member may receive from another (§7.2);
- each service request that one member may make of another (§7.3);
- the duties that the members owe together, or the element that declares them (§8).

Five rules bound it.

- **It pins.** The manifest names one sealed release of each member. "The latest release" names nothing that
  anyone can check.
- **It refers.** The manifest copies nothing from a member and changes nothing in one. It holds no authority
  over a member's own subjects.
- **A system admits it like any other declaration.** Construction judges the whole composition: the pinned
  releases, the crossings between them and the duties. Members that each pass alone may still fail together.
- **It has a steward.** The steward is the party that proposes each manifest version and answers for it.
- **It has a history.** Each version names the version it replaces. The first version replaces none, and it
  names the baseline that construction judges it against.

A member's new release enters the composition only through a new manifest version. Until then, the
composition uses the release the manifest pins. So old and new releases can exist at once, and everyone
can say which ones work together.

## 6. Acceptance

**Each member's authority accepts the composition.** The member names the composition in its own sealed
profile. It does so before any manifest lists that release. Construction refuses a manifest that lists a
member whose profile lacks the acceptance.

The order matters. A manifest that came first would claim a member that had not agreed.

Construction counts the distinct authorities behind the members. It reports a federation only when it
finds two or more (§4).

Acceptance gives the composition no power over the member's own subjects. It permits what the manifest
lists, and it binds the member to the duties the manifest carries at that version. A new duty binds a
member only after the member accepts it in a release of its own.

## 7. Crossings

A <a id="term-crossing"></a>**crossing** is a published event, a service request or a reply that passes from one member of a
composition to another. A member can reach another in three ways:

- it receives a **published event**;
- it makes a **service request**;
- it receives the **reply** to a service request.

### 7.1 Three parties agree to every crossing

| Who | Declares |
|---|---|
| The member that offers | that it publishes the event, or serves the contract |
| The manifest | that this crossing may pass between these two members |
| The member that receives | the path that takes it, and the grant under which a run starts |

A crossing goes ahead only when all three agree. **Reach permits nothing.** A domain that can address
another domain still needs each of the three. The manifest permits the crossing alone. The receiver's
own governance decides what the crossing starts.

Construction checks the three against the sealed releases that the manifest pins.

### 7.2 Published events

An event stays private to its domain until the domain declares it published. A <a id="term-published-event"></a>**published event** is
an event that its domain makes available to other members, with a declaration of the values it
carries. Other members may depend on the event and on those values, and on nothing else about the
domain.

For example, the accounts domain may depend on "applicant accepted" and on the user reference it
carries. The steps the reviewer followed stay the people domain's own concern.

### 7.3 Service requests

A <a id="term-service-contract"></a>**service contract** is an interface that several domains may implement. It states the requests a
provider accepts, the replies it gives and how long a caller waits. A <a id="term-service-request"></a>**service request** is a
request by one member that one provider act under one service contract.

- **The provider decides.** It authorizes the request under its own policy, as it would any other proposal.
- **The caller handles silence.** The contract sets a time limit. When no reply arrives in time, the caller
  follows an outcome it declared for that case.
- **A repeated request changes nothing more.** Each request has an identity, and the provider applies the
  checks of Records & Transactions §7. Once the request has committed, a valid repeat gets the first reply.
  If nothing has committed, the provider judges the request again.

Because providers share a contract, one can take the place of another. Which provider serves a given
person is a business fact, and the caller keeps it as a record.

### 7.4 Values that someone may erase

Some values must stay erasable, such as a person's address. An event spreads into the records of every
member that receives it, and those copies last. So two rules hold.

- **An event leaves every erasable value out.** It carries an identifier instead. When a person asks to
  be forgotten, that request crosses as an event with the same identifier. Each member then applies its
  own rules.
- **A reply may carry an erasable value, for one run only.** Only the run that asked may use it. A
  later run that the reply starts may not (CO-10). The receiver keeps the value out of its records, its events
  and its evidence.

### 7.5 Local copies

A domain sometimes needs another domain's facts for its own decisions. It may ask each time (§7.3), or
it may keep a local copy. A <a id="term-local-copy"></a>**local copy** is a set of records that a domain keeps of another domain's
facts. The domain builds it from the owner's published events.

- The copy names its source. The source domain stays the authority for the facts.
- The copy states how old it may be and still support a decision.
- A decision uses the copy only within that limit. Past the limit, the domain waits or refuses.

## 8. Duties

A <a id="term-duty"></a>**duty** is an obligation that the members of a composition owe together. Each member's rules bind
that member alone. A duty covers what no single member can promise, such as forgetting a person
everywhere.

### 8.1 What a duty states

| Part | Question | Example |
|---|---|---|
| **Subject** | What does it concern? | a person's contact details |
| **Action** | What must happen? | erase |
| **Recipient** | Who learns something, if anyone? | nobody |
| **Bound members** | Who owes it? | every member that keeps the details |
| **Start** | What begins it? | the person asks to be forgotten |
| **Time** | By when, or for how long? | within 30 days |
| **Exceptions** | Which other duties come first? | a legal duty to keep invoices |
| **Answerable party** | Who answers for a missing report? | the composition's steward |

A member's own fields may use other names. So the composition names the classes of data its duties use,
and each member says which of its fields belong to each class.

### 8.2 Two duties can conflict

One member must erase a message within 30 days. Another must keep its copy for a year. Each rule is
sound alone, and no transfer can satisfy both.

Two duties conflict when all four of these hold:

1. they cover a common subject;
2. they bind a common member;
3. their times overlap;
4. their actions are opposites.

| Action | Opposite |
|---|---|
| keep | erase |
| disclose or notify | withhold |
| perform | refrain |

A conflict ends when one duty names the other as an exception.

A check has three possible answers: the duties hold together, they conflict, or the check cannot tell.
**"Cannot tell" never passes by itself.** A person with the authority decides, and the manifest records
the decision and its reason.

**A member of several compositions owes the duties of each.** One composition cannot see another's
duties. The member's own construction sees them all, because its profile accepts each composition. So
that construction compares them, together with the member's own rules.

### 8.3 Each member reports

When a duty starts, each bound member reports the outcome it owes. A member with nothing to do still
reports, so silence always means something is missing. If a report is late, the duty stays open, and the
answerable party answers for it.

## 9. Joining, leaving and replacing

**A domain joins in two acts.** It accepts the composition in a release of its own (§6). A new manifest
version then pins that release.

**A member leaves by a governed exit.** A <a id="term-governed-exit"></a>**governed exit** is the act by which a member leaves a
composition and answers for what it held. Others may still rely on what it decided, kept or promised. So
the exit takes three stages.

| Stage | What the manifest says | What the member does |
|---|---|---|
| **Announce** | the member leaves on a stated date | starts no new work with the others |
| **Hand over** | who takes over each thing the member held | finishes or moves its open requests |
| **Close** | the member is gone | nothing: every later crossing to it is refused |

The closing version answers five questions.

| What the member held | What the manifest answers |
|---|---|
| **Authority** over decisions that others rely on | Who decides now, and by which declared act? |
| **Records** that others need | Who keeps them, and who may read them? |
| **Duties** still open | Who completes each one, or why does it end? |
| **Proof** of past runs | Where can a verifier read it, and for how long? |
| **Identifiers** that others stored | Who answers for them, or does nobody? |

A member that leaves one composition still owes its duties in every other.

**One manifest version can replace a member.** It records the exit of one domain and the entry of another.

**A member may disappear without an exit.** The five questions then stay open, and the composition's steward
answers them in a new manifest version. That version records that the member itself accepted nothing.

## 10. When a composition is complete

A composition is *complete for a declared purpose* when all of these hold:

- every interface that its members use resolves in the pinned releases;
- the manifest lists every crossing that the purpose needs;
- the members' own rules and the shared duties hold together (§8.2);
- each duty names its bound members and the party that answers for it.

Construction reports what is missing or in conflict before it admits the manifest.

## 11. What this document leaves open

- **How a crossing travels.** Any transport may carry it, and members may run on different platforms.
- **Where a system keeps a manifest,** and in what form.
- **Whether a composition may itself be a member of another.** This revision gives no rule for it.
- **How a member proves its identity** to another. A profile decides that.
- **How a system delivers, repeats or orders events.** Interaction specifies that.

## 12. Normative invariants

### The manifest and its members

- **CO-1.** A system MUST join domains only through a manifest that it admits and seals (§4, §5).
- **CO-2.** Each manifest version MUST pin exactly one sealed release of each member, by identity (§5).
- **CO-3.** Each manifest version after the first MUST name the version it replaces. The first version MUST
  name the baseline that construction judges it against (§5).
- **CO-4.** Construction MUST refuse a manifest that lists a member whose own sealed profile lacks
  acceptance of the composition (§6).
- **CO-5.** A system MUST treat a composition as a federation only where its members answer to two or
  more distinct authorities, and each of those authorities accepts it (§4).
- **CO-6.** A manifest MUST NOT change a member's declarations, and MUST NOT hold authority over a
  member's own subjects (§5).

### Crossings

- **CO-7.** A member MUST reach another only by a published event, a service request or a reply that the
  manifest lists (§7). A listed service request covers its reply.
- **CO-8.** The receiving member's own governance MUST authorize whatever a crossing starts. The manifest's
  permission MUST NOT stand in for it (§7.1).
- **CO-9.** A domain MUST declare each event that other members may depend on as published, with the
  values it carries. For an event crossing, a receiver MUST depend only on the published event and
  the values it declares (§7.2).
- **CO-10.** An event MUST NOT carry a value that a declared change can erase. A member that receives
  such a value in a reply MUST use it only within the run that asked, and MUST NOT keep it (§7.4).
- **CO-11.** A local copy MUST name its source and state its limit of age. A decision MUST NOT rest on a
  copy past that limit (§7.5).

### Duties and exits

- **CO-12.** A duty MUST state its subject, action, bound members, start, time, exceptions and
  answerable party. It MUST state a recipient where its action tells someone something (§8.1).
- **CO-13.** Construction MUST refuse a manifest whose duties conflict, and a member's release whose own
  rules and accepted duties conflict. Where a check cannot tell, a person with the authority MUST
  decide, and the system MUST record the decision and its reason (§8.2).
- **CO-14.** Each bound member MUST report the outcome it owes in time. A duty without that report MUST
  stay open, and its answerable party MUST answer for it (§8.3).
- **CO-15.** Construction MUST refuse a manifest version that closes a member's place while any of the five
  questions of §9 lacks an answer.

## 13. Conformance

The conformance subject of this document is a **composition**: a manifest, the releases it pins and the
duties its members owe.

A composition conforms when all of these hold:

- the manifest pins, refers and names its predecessor (CO-1 to CO-3, CO-6);
- each member's own profile shows its acceptance, and the name *federation* rests on a count of
  authorities (CO-4, CO-5);
- each crossing has its three declarations, and the values it carries follow §7.4 and §7.5 (CO-7 to CO-11);
- the duties hold together, and each open duty has a party that answers for it (CO-12 to CO-14);
- each member that left has all five answers (CO-15).

**A refusal shows more than a working crossing does.** Remove one of the three declarations of §7.1, and the
crossing must stop. A composition that still passes the message relies on reach.

The Conformance Model and the Conformance Test Specification specify how a party claims and demonstrates
this.
