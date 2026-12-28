# Domain Profiles

## 1. Scope

A system usually covers several parts of a business: people, orders, accounts. A **domain** is one such
part, with an owner who answers for it. A <a id="term-domain-profile"></a>**domain profile** states what the domain governs, what it may
do and what it accepts as part of a larger whole. This document specifies that profile. It also draws the
line between what a platform governs and what a domain decides.

| Question | Where to look |
|---|---|
| Who writes a domain profile? | §1.1 |
| What makes something a domain? | §2 |
| Who decides what: platform or domain? | §3 |
| Is a domain an authority of its own? | §4 |
| What does it declare? | §5 |
| How is a domain divided inside? | §5.2, §5.3, subdomains |
| What must it accept? | §6 |
| How do domains deal with each other? | §7 |
| How does a domain arrive, split or go? | §10 |

**Example (informative).** The people domain of an applicant system lists three capabilities: register,
accept and reject. Its policy permits no others. A designer then writes a workflow that merges two
applicants. Construction refuses it, because the policy leaves that capability out. The owner may change
the policy first. That is a decision of its own, on record.

### 1.1 Who writes it

A domain profile is a **profile** in the sense the Normative Platform Profile specifies. It narrows and
never widens. It redefines nothing and exempts nothing. **It extends neither the authority of the platform
profile nor that of the family.**

One thing differs. **The domain's owner accepts the domain profile, and the domain's own snapshot seals
it.** For a domain that is a concern, the authority above it accepts (§4). That is safe, because the domain
profile never judges the domain alone:

| Profile | Written by | What it does for the domain's snapshot |
|---|---|---|
| **platform profile** | a party outside the domain | the snapshot claims it, and is judged against it (SN-7, NP-7) |
| **domain profile** | the domain | adds restrictions of the domain's own |

So a domain can bind itself further, and can never free itself.

**A domain is a subject of profiling.** Whether that subject is itself an authority is determined
under Governance Closure & Authority. The name "domain" does not settle the question (§4).

This document introduces the term **domain profile**.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. What a domain is

A **domain** is a bounded region of a governed system that owns its declarations and answers for them
(Conceptual Model, *domain*).

**A domain is a governance boundary.** It is not a directory, a package, a repository, a team, a
deployment unit or a namespace. In some system, one of those may coincide with a domain. The
coincidence is that system's arrangement. It is not what makes the domain a domain.

- A domain is *bounded*. What belongs to it is determinable, and everything else lies outside it.
- A domain *owns*. It is responsible for its declarations and answers for them (Governance Closure &
  Authority §4).
- A domain is *within*. It exists inside a larger governed system whose governance reaches it.

**A domain boundary and an execution environment boundary are unrelated.** An environment boundary,
such as a cluster, a namespace, an account or a region, does not establish a domain. A domain does not
establish an environment. Where they coincide, that is an arrangement. Neither constitutes the other,
and neither constitutes an authority (Execution Environment Profiles §4, CA-2).

## 3. The ownership boundary

Where does platform governance end, and where does domain governance begin?

| | Owns | Examples of what it settles |
|---|---|---|
| **platform** | how anything is governed, constructed, executed, and evidenced | the declaration surface, the kind vocabulary, the closure mechanism, the execution model, the boundary contracts |
| **domain** | what its own subjects are, and what may be done with them | its workflows, its component contracts, its stores, its obligations over its own subjects |

> **The platform governs the *form* of governance. The domain governs its own *subjects*.**

A domain does not decide *how* governance works: what a closure is, what refusal means, or whether
evidence is produced. It decides *what its rules are*, within a mechanism it does not own.

### 3.1 The domain does not weaken what reaches it

Platform governance **reaches into** a domain. Domain governance does not reach out.

- A domain MUST NOT weaken, exempt itself from, or reinterpret any governance applicable to it
  (NP-4).
- A domain MUST NOT declare an obligation that contradicts one already applicable. Where its
  declarations and the platform's compose, they compose by dominance like any others (GS-8). The
  domain can only add restriction.
- **A domain that could relax what governs it would be an authority over the platform.** That is the
  opposite of what a domain is.

## 4. Is a domain an authority?

**Sometimes. The standard supplies the test. It does not supply the answer for any system.**

A domain is a distinct governance authority only if it satisfies what Governance Closure & Authority
requires of one (CA-3). It needs a declared constituting act. It must also answer all five questions,
from declared artifacts alone:

- who the authority is;
- what constituted it;
- what subjects fall within it;
- **what decision it may make that no other authority may**;
- how it relates to the authorities above and beside it.

It must also satisfy the independence test (CA-4).

A domain that does not satisfy these is not thereby illegitimate. **It is a concern, governed under
the authority above it** (Governance Semantic Ontology §7.2). It is organized, named, indexed and
governed, with no jurisdiction of its own. That is an ordinary and correct arrangement.

What is not permitted is the third case:

- **A realization MUST NOT treat a domain that fails the test as an authority.** A domain MUST NOT
  acquire jurisdiction by being named, bounded, deployed separately, or owned by a different team
  (CA-2).
- **A concern classification MUST NOT constitute an authority** (CA-6).

Whether the domains of a particular system are authorities or concerns is a determination about that
system, made under its own governance. This document does not decide it. A profile that asserts it
without discharging CA-3 has asserted it, not established it.

## 5. What a domain declares

A domain profile declares, for the domain it profiles:

| Declares | Meaning |
|---|---|
| **its subjects** | what the domain owns and is responsible for |
| **its capabilities** | the business capabilities its policy requires, and the ones it permits (§5.1) |
| **its subdomains** | the parts it divides into (§5.2) |
| **its governance** | the obligations applicable to its subjects under the governing authority — its own, where it has constituted authority (§4) |
| **its component contracts** | the contracts through which its work is reached (Component Standard) |
| **its workflows** | the structures through which its work is ordered (Execution Model) |
| **its stores** | the governed state it owns, what may write to it, and the entities, relations and lifecycles each store declares (Execution Model §6.2, §6.3) |
| **its boundary exposure** | what of it is reachable from outside, and how (Governed Interaction Boundary, Governed Inspection) |
| **its compositions** | each composition it agrees to join (Composition & Federation §6) |
| **its authority claim** | whether it claims to be an authority, and on what basis (§4) |

The last row is not optional. **A domain profile that does not state whether the domain is an
authority or a concern has left the question to whoever needs an answer.** Different parties will
answer it differently, each reasonably.

### 5.1 The capabilities it requires and permits

A domain's policy lists two sets of business capabilities. Some it **requires**. Others it only
**permits**. Construction compares the lists with the workflows (PGC Model §2.8):

| Construction finds | Result |
|---|---|
| a required capability that no workflow carries | refuse: something is missing |
| a workflow whose capability the policy leaves out | refuse: nobody allowed it |
| a permitted capability that no workflow carries | admit: the domain may add it later |

Without the lists, construction could compare nothing. Nobody could then tell a missing workflow from one
that the owner never wanted.

### 5.2 Subdomains

A domain divides into **subdomains** (Conceptual Model). Each covers one part of the domain's business,
and owns the record types and the atomic workflows of that part. A small domain has one.

| | Domain | Subdomain |
|---|---|---|
| **Question it answers** | Who decides the policy? | Which records change together? |
| **Authority** | its own, or that of the authority above it (§4) | none of its own; it acts under the domain's |
| **Released** | as a whole, in a snapshot | with its domain |

Each atomic workflow and each record type names its subdomain. The subdomain declares its name and its
purpose, and holds no list of its members. Inside it, each term has one meaning (MB-19).

**A subdomain bounds every change.** One run changes records in one subdomain (RC-4). So the designer puts
facts that must change together into one subdomain.

### 5.3 Across subdomains

| What a workflow needs from another subdomain of its domain | How it gets it |
|---|---|
| a fact | a declared read (RC-3) |
| a change | an event, on which a workflow over there decides and commits by itself (Interaction §6) |
| a lasting connection to a record | a reference |

A **relation** between records and a **reference** differ. A relation joins two records, and either side
can end it. If its ends sat in two subdomains, a run in one could change the other. So a relation stays
inside one subdomain. A reference is a field that names another record. It changes nothing over there. When
the other record goes, its subdomain announces that, and the holder of the reference decides what to do.

**Many reads across a boundary are a warning.** When most workflows of one subdomain read the records of
another, the designer has probably cut in the wrong place.

## 6. What a domain accepts

By being part of a governed system, a domain accepts obligations it cannot decline:

- **Its declarations are governed.** They are admitted, determined and refused like any others. A
  domain has no private admission path (GC-4).
- **Its changes are transformations.** A domain evolves through governed transformation against a
  baseline, not by editing what it owns (TR-1, TR-15).
- **Its effects are enumerable.** Everything it can do to the world passes through declared effecting
  components (CP-8). Its reach is part of what the composed system can state about itself.
- **Its state is owned, and its writes are authorized** (Execution Model §6.2). Owning a store means
  controlling what may write to it, not merely holding it.
- **It is subject to composition obligations.** Rules that quantify over the whole are determined over
  the whole. A domain that is admissible on its own may still make a composition inadmissible
  (GC-11).
- **It carries no exemption for being new, small, experimental or internal.**

## 7. Between domains

A domain is bounded, and the boundary means something:

- **A system MAY declare and permit reads across a boundary.** What one domain exposes to another is a
  declared surface. Only what is exposed is reachable (Conceptual Model, *surface*). Between members of a
  composition, a fact travels as a published event or as the reply to a service request (CO-7).
- **The governance applicable to the store authorizes a write across a boundary. Reach never does**
  (Execution Model §6.2). A domain that can address another domain's state has not thereby gained the
  right to change it. A run changes records only in its own subdomain (RC-4). So another domain can only
  ask, and a workflow of the owner decides.
- **A domain MUST NOT depend on another domain's internals.** It may depend on what the other
  declares. What the other happens to do gives it no promise.
- **Cross-domain dependence is declared, and so it is visible.** A composition can state which domains
  depend on which, because every dependence passed through a declaration.

Where two domains are two authorities, the relation between them is **federation** (Governance Closure &
Authority §9). Where they are two concerns of one authority, they remain that authority's concerns.

Composition & Federation specifies how domains join through a manifest, what may pass between them and
how a domain leaves.

## 8. Domain kinds

A domain MAY **propose artifact kinds for admission** into the vocabulary its profile declares. It
does not create them. Admission is the vocabulary's act, not the domain's (KV-3).

- To admit one, a system names the semantic category it occupies, the provenance it carries (GO-3,
  Governance Semantic Ontology §8), and its kind contract.
- **Admitting a domain kind MUST NOT require an ontology revision** (GO-12). Suppose a domain kind
  cannot be classified under an existing category. That has not revealed a gap in the ontology. More
  often it has revealed that the kind is two things, or that it is a concern rather than a
  classification.
- A domain kind is admitted into the vocabulary the system's profile declares (KV-6). Every rule that
  governs any kind governs it. **A domain does not have a private vocabulary.**

## 9. Governance as subject matter

A domain's business may itself be governing something in the world, such as agents, transactions,
licences, access or people.

**Such a domain is an application built with this family. It is not the governance this family
defines**, and a reader MUST NOT conflate the two (Conceptual Model §5).

| | Is | Governed by |
|---|---|---|
| the family's governance | what determines what the software may construct and execute | this family |
| a governance domain's rules | business declarations about a subject in the world | the platform, like any domain's declarations |

The distinction has a practical consequence that is easy to get wrong: **a domain that governs
something in the world has no more authority over the system than any other domain.** Its subject
matter being governance does not make its declarations governing elements of the platform. A system
that let them become so would have a domain deciding how the platform governs, and §3.1 forbids
that.

## 10. Adding and removing a domain

- **A new domain arrives by a governed transformation** of the system it joins (TR-1). The domain's
  declarations are candidates. Each is determined admissible or refused like any other.
- **A domain MUST NOT claim genesis.** A system's first transformation is its only one without a
  baseline (TR-15a). A domain introduced later, however whole and self-contained, is introduced by
  transformation against a baseline that exists (Governed Transformation §12.5).
- **Removing a domain is also a transformation.** It invalidates every reference to what it removed.
  A composition that keeps a reference to a removed domain's subject is inadmissible. The removal is
  what must be determined complete, not the absence noticed later.

### 10.1 A subdomain becomes a domain

A subdomain may one day need its own owner, its own releases, its own regulator or its own place to run.
It then becomes a domain. Little changes, because its records and transactions already kept to themselves.

| Before | After |
|---|---|
| its declarations belong to the old domain | each one has a new identity that names what it supersedes (Identity & Addressing §2.5) |
| declared reads between the two | local copies, each with a source and a limit of age (CO-11) |
| events inside one domain | published events between two members, under a manifest (CO-9) |
| the old domain's owner decides | the new domain's owner decides, and its profile says which compositions it joins |

The new domain's first snapshot is no genesis. Construction judges it against the platform's baseline
(DP-11).

## 11. What this document does not specify

- **What domains a system has**, or how many.
- **Whether any particular domain is an authority or a concern** (§4). This document supplies the
  test. The determination is per system.
- **How domains are arranged**: in repositories, packages or deployments. None of those is a domain
  (§2).
- **What a domain's business is**, or what subjects it governs.
- **Whether a domain is separately versioned, released or operated.** That is arrangement, not
  governance.

## 12. Normative invariants

- **DP-1.** A domain MUST NOT weaken, exempt itself from, or reinterpret governance applicable to it
  (§3.1).
- **DP-2.** A domain's declarations MUST compose with applicable governance by dominance. A domain
  MUST NOT declare an obligation that contradicts one already applicable (§3.1).
- **DP-3.** A realization MUST NOT treat a domain that fails the authority test as an authority, and a
  domain MUST NOT acquire jurisdiction by being named, bounded, deployed separately, or separately owned
  (§4).
- **DP-4.** A domain profile MUST state whether the domain claims to be an authority or is a concern
  (§5).
- **DP-5.** A domain MUST have no private admission path. Construction admits its declarations as it
  admits any others (§6).
- **DP-6.** A domain MUST change only through governed transformation against a baseline (§6, §10).
- **DP-7.** The governance applicable to the store written MUST authorize a write across a domain
  boundary. Reach MUST NOT authorize it (§7).
- **DP-8.** A domain MUST NOT depend on another domain's internals. Dependence MUST be on what the
  other declares (§7).
- **DP-9.** Admitting a domain kind MUST NOT require an ontology revision, and a domain MUST NOT hold
  a private vocabulary (§8).
- **DP-10.** A domain whose subject matter is governance MUST NOT thereby acquire authority over the
  platform (§9).
- **DP-11.** A domain MUST NOT claim genesis (§10).
- **DP-12.** A domain's policy MUST state the business capabilities it requires and the ones it permits
  (§5.1).
- **DP-13.** A domain MUST declare each of its subdomains and its purpose. Each atomic workflow and each
  record type MUST name a declared subdomain of its own domain (§5.2).
- **DP-14.** A declared relation between records MUST join record types of one subdomain. A record MUST
  name a record of another subdomain only by reference (§5.3).
- **DP-15.** A snapshot MUST NOT claim a domain profile in place of the profile that SN-7 requires (§1.1).

## 13. Conformance

The conformance subject of this document is a **domain profile**: what a domain declares, what it
claims, and what it accepts.

A domain profile conforms when all of the following hold:

- it declares its subjects, its capabilities, its subdomains, its governance and its authority position;
- it stands beside the claimed platform profile, and never in its place;
- it adds restriction without relaxing anything;
- it holds no private admission path or vocabulary;
- it depends on other domains only through what they declare;
- it accepts the obligations of §6 without exception.

**Look for authority gained by arrangement.** A domain may have its own repository, its own
deployment, its own owner and its own releases. It then looks like a sovereign, and people will treat
it as one. None of those four facts is a constituting act (CA-2). The test is CA-3's fourth question,
asked of the declarations, not of the arrangement: **what decision may this domain make that no other
authority may?** A domain with no answer is a concern, whatever its infrastructure suggests.

The Conformance Model and the Conformance Test Specification own how this is required and evaluated.
