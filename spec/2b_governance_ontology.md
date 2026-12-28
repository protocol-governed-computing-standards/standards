# Governance Semantic Ontology

## 1. Scope

Every element of a governed system plays one part in it. One element defines a term. Another states a rule.
Another records what happened. This document names those parts, called **semantic categories**, and the
obligations that come with each.

It answers one question: *what role does this element play in the governed system?* Other documents
answer the neighboring questions:

| Question | Answered by |
|---|---|
| *what type of artifact is this?* | the Kind Vocabulary |
| *what may this artifact declare?* | the Machine Block Standard |
| *by what right does this govern that?* | Governance Closure & Authority |
| *what happens when governance is evaluated?* | Enforcement & Refusal |

**Example (informative).** The PGC Model's applicant example has an element in each category.

| Element | Category |
|---|---|
| what an application is, and the states it passes through | Definitional |
| "only a pending application can be accepted" | Normative |
| the interface of the component that checks an address | Contractual |
| the workflow that accepts an applicant | Operational |
| the reviewer | Participatory |
| the declaration that lets reviewers start that workflow | Binding |
| the record of who accepted whom, and why | Evidential |

**This ontology is subordinate to the Governance Standard.** It classifies elements whose governance
semantics that document has already specified. It establishes no authority, scope, admission or
enforcement. Otherwise its classifications would silently become permissions.

The ontology keeps a small vocabulary, closed within each revision. Its category contracts state each shared
obligation once per role, so each kind can rely on it.

### 1.1 Closed is not a ceiling

**"Closed" limits the set of *roles*. It leaves the set of systems open.** Within one revision the
categories are settled. So nobody can quietly widen the classification, or escape an obligation by
inventing a category.

A more complex system admits everything it needs as **kinds**, and kinds are open. Examples are signing
authorities, replicated state, revocable delegation and external attestors. A designer classifies each
new kind by naming the role its elements play. GO-12 tests that this stays true.

A genuinely new *role* is possible: a way of taking part in governance that no category describes. An
ontology revision handles it (§9). The closure prevents only a category that arrives by accident.

This document introduces the terms **governance universe**, **semantic category**, **category contract**
and **track**, and refines the Conceptual Model's **provenance**. The Conceptual Model or the Governance
Standard defines every other term it uses.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. What is classified

### 2.1 Element, artifact, kind

People often confuse three things:

| | What it is | Classified by |
|---|---|---|
| **Element** | a semantic object of the governance universe | this ontology |
| **Artifact** | a representation of an element | the Kind Vocabulary |
| **Artifact kind** | the taxonomy of representations | the Kind Vocabulary |

**This document classifies elements.** Artifacts represent elements. Kinds classify the
representations. Category is a property of the *semantic element*. A kind **declares** the primary
semantic category of the elements it represents. A category is not a kind, and a kind is not a
category. Otherwise the role an element plays would depend on how someone happened to write it down.

### 2.2 The governance universe

The <a id="term-governance-universe"></a>**governance universe** is everything that a system's governance covers, uses or produces. It holds
entities, declarations, authorities, behaviors, participants and evidence. It is bounded.

The universe is wider than the set of governing elements. Governed behavior is an element of the
universe, and so is evidence that records what occurred. Neither governs anything. **So
classification does not state that an element governs.** Most elements do not. An element governs
only when the Governance Standard's relation makes it a governing element. Its category does not.

```
governance universe        the bounded subject of governance
        │  classified by
        ▼
semantic categories        the closed set of roles (§3)
        │  represented by
        ▼
governance artifacts       authored, derived, or produced representations
```

### 2.3 Three levels that stay separate

```
artifact kind ......  TAXONOMY   — what type of representation is this?   open, extensible
semantic category ..  ONTOLOGY   — what role does the element play?       closed, stable
category contract ..  OBLIGATION — what does that role entail?            per category
```

Many kinds may share one category. Each kind has exactly one. The vocabulary of kinds is open, so a
system may admit new kinds. The ontology is closed, so admitting them changes nothing about which
roles exist.

### 2.4 Four levels of description

A system describes itself at four levels. Each level says what the level below may hold.

| Level | Holds | Example |
|---|---|---|
| **3. The definition of kinds** | the rules for writing any kind | "each kind names its category" |
| **2. Kinds** | one definition for each kind of declaration | what an atomic workflow declares |
| **1. Artifacts** | the declarations of one system | the workflow that accepts applicants |
| **0. Records and evidence** | what runs produce | one accepted applicant, and the record of that run |

People author levels 1 to 3. Runs produce level 0. A level says what a thing describes. It carries no
authority.

## 3. The primary dimension — semantic category

A <a id="term-semantic-category"></a>**semantic category** is the role that an element plays in a governed system. Every element of a
governance universe has exactly **one primary semantic category**. Architectural prose calls the
categories the *governance strata* of a system. *Stratum* expresses separation, not rank. A
participant is not above or below a behavior.

| Category | Answers | Establishes |
|---|---|---|
| **Definitional** | what things *are* | terms, shape, and identity definitions |
| **Normative** | what must hold, and who may | obligation |
| **Contractual** | what is *exposed* | a typed boundary |
| **Operational** | what the system *does* | behavior |
| **Participatory** | *who* acts | governed identities |
| **Binding** | what a declared name *stands for* in one environment | a tie between a name and a real thing |
| **Evidential** | what *occurred* | the record |

Three rules govern the dimension:

- **Exactly one primary category.** Secondary relationships (§5) may connect an element to other
  categories. They MUST NOT make its primary classification ambiguous. Classification stays
  single-valued. The model does not force a system to split an element because it relates outward.
- **Closed within a revision.** A system admits a new kind, including a domain kind, by naming the
  existing category it occupies. A new kind adds no category. A new category is an ontology
  revision (§9).
- **Category is not status.** The seven are roles, not ranks. The ontology asserts no ordering among them.

### 3.1 Why binding is a category

A binding ties a declared name to one real thing (Conceptual Model, *binding*). It defines nothing,
requires nothing and does nothing. It connects. A realization binding ties a contract to a component. A
grant ties a start to a permission. An identification ties a declared party to someone the platform can
recognize. An evidence obligation ties a claim to the observations that settle it. Each needs a category
of its own, because each must say why anyone should believe the tie, and none may add meaning to the
name.

### 3.2 Tracks: policy, behavior and binding

People author three sorts of declaration (Conceptual Model, *policy*, *behavior* and *binding*). The
<a id="term-track"></a>**track** of a declaration says which sort it is. Each track admits certain categories.

| Track | Says | Admits |
|---|---|---|
| **Policy** | what must hold | Definitional, Normative |
| **Behavior** | what the system does | Contractual, Operational, Participatory |
| **Binding** | who and what makes it real | Binding |

Runs produce evidential elements, so those elements belong to no track.

## 4. Category contracts

A <a id="term-category-contract"></a>**category contract** states the obligations that every kind in one semantic category carries. It
states each obligation once, and the obligation binds every kind in that category. Otherwise each kind
would repeat the obligation, and the copies would drift apart.

A category contract states four things about its category:

- its semantic meaning;
- its relationship to authority;
- the dependencies its members may have;
- its category invariants.

### 4.1 Category invariants

- **Definitional** — MUST be resolvable before a system determines anything that references it. Other
  categories reference it. It depends on none.
- **Normative** — a constitutive authority MUST govern it. A normative element MAY be *informed*
  by evidence, but evidence MUST NOT thereby become a source of its authority.
- **Contractual** — MUST declare a closed interface. It connects operational elements to the normative
  obligations that constrain them.
- **Operational** — a norm MUST govern it, and it MUST satisfy the applicable contractual
  requirements governing its exposed behavior. It MUST NOT be a source of authority. A contract
  governs all exposed operational behavior, but each operational element needs no contract of its
  own.
- **Participatory** — MUST carry declared identity, with identity held separate from authority.
  MUST NOT carry behavior.
- **Binding** — MUST name the declared thing and the real thing it ties together, and MUST state its basis
  (SM-18). MUST stay within what policy permits. MUST NOT add meaning to the name.
- **Evidential** — append-only. MUST NOT serve as authority. Evidence records what occurred.
  What occurred does not thereby become what must hold.

Three points need emphasis. Systems that look well governed violate them:

**Evidence does not govern.** A system that derives a rule from what has happened has made its past
its authority. It can no longer tell what it is required to do from what it happens to have done.

**Identity is not authority.** A participatory element names who acts. A normative element states
what they may do. If the two merge, every identity becomes a permission.

**A binding does not decide.** It takes effect within what policy already permits. A binding that
changed what a name means would amend governance with no determination.

### 4.2 Runtime disposition

Disposition is a property of the category contract, not of the category itself. It says how the
category's elements stand with respect to execution:

| Category | Disposition |
|---|---|
| Definitional | not executable |
| Normative | not executable |
| Contractual | not independently executable |
| Operational | executable |
| Participatory | may participate in execution through an operational element |
| Binding | not executable; execution relies on it |
| Evidential | produced by execution |

Only **Operational** elements enter execution as behavior. So anyone can list everything that can happen.

## 5. Secondary relationships

The primary category answers what an element *is*. Secondary relationships say how it stands to others.
They use the relations of the Conceptual Model (§3.2 there). An element may relate to other categories
while its own category stays the same:

```
a component contract
  primary category:  Contractual
  relationships:
      a constitution governs it        ←  Normative
      a step calls it                  ←  Operational
      a realization binding binds it   ←  Binding
```

Relationships are how categories compose into a system. The primary category is how a system classifies
each element. A system MUST NOT conflate the two. A contract that a step calls is not thereby
operational. A contract that a norm governs is not thereby normative.

## 6. The second dimension — provenance

Provenance is how the element came to exist. It is independent of category, and nobody can derive it
from category.

| Provenance | Definition |
|---|---|
| **authored** | created as a source declaration, independently governed |
| **derived** | synthesized deterministically from one or more declarations |
| **produced** | arising as a consequence of execution or system operation |

*Refining the Conceptual Model's* **provenance**: within the ontology, provenance is the **origin
relation of a semantic element**. It is not a lifecycle state, and it is not a property of any one
representation of the element. It records how the element came into existence, and it is settled at
that moment.

**Later representations do not change it.** One semantic element may have source, constructed,
runtime and evidence representations. An authored element that is later materialized, projected or
indexed remains authored. A computed representation does not make the element derived. The
representation was derived, not the element it carries. This axis exists to prevent one error:
reading provenance off a representation.

Two obligations attach:

- **Derived and produced elements MUST NOT become sources of governance authority** by virtue of
  having been derived or produced. A computed element is not thereby authorized.
- **Derived and produced elements MUST carry provenance sufficient to identify their source or
  producing operation**. They MUST NOT enter a system as independent authoritative source
  declarations.

Provenance is a separate axis because category cannot recover it. Take an element derived from a
norm, and the norm it was derived from. Both occupy the same category. They differ in what a system
may do with them.

## 7. What is not an ontology axis

### 7.1 Rejected axes

Governance *function*, execution *phase*, authority *level* and *lifecycle* are not independent
ontology axes. Each is either the category restated as a verb, or a property of a category contract.
If the ontology modelled any of them, it would multiply the classification without adding a
distinction.

### 7.2 What partitions a universe is not what classifies its elements

Four concepts describe how a governance universe is *organized or related*. They are not roles. They
do not classify elements. They are independent of both dimensions above:

| | Answers | Is not |
|---|---|---|
| **Authority** | who may decide | a category, and not derivable from one |
| **Concern** | what is being decided about | authority — a concern may be organized and governed with no authority constituted over it |
| **Federation** | how distinct authorities join in one composition, delegate, and bound one another | a property of any single authority |
| **Namespace** | how identity is carried and resolved | a claim of authority, concern, or federation |

**Authority ≠ Concern ≠ Federation ≠ Namespace.** A representation might encode more than one of
these in a single identifier. No check could then tell them apart. The distinctions would become
unenforceable, however plainly a document declared them elsewhere.

An element has a category and a provenance. It also falls under some authority and concerns some
subject. None of the four can be recovered from the others. **The semantics of authority, concern and
federation belong to the Governance Standard, to Governance Closure & Authority and to Composition &
Federation.** This document specifies only that they are not ontology axes, and that classification
never supplies them.

**Federation is a relation, so it has no category.** The manifest that records it is a governed subject,
and its category is Normative (Composition & Federation §4).

## 8. Relationship to artifact kind

- Each artifact kind declares the **semantic category** of the elements it represents. Where its
  kind contract constrains provenance, the kind also declares the provenance values permitted for
  it. Category follows from the kind. Provenance does not always follow, because one kind may
  represent elements of different origin. **A system MUST establish each element's provenance
  explicitly.** It MUST NOT infer provenance from an artifact's name, location, or content.
- The ontology is closed and the vocabulary of kinds is open. So a designer classifies a new kind
  only by naming its category. **A new kind requires no ontology change.**
- A kind's category MUST be consistent with what its kind contract requires it to declare. The
  category contract states what is expected *where applicable*. It does not require every kind in a
  category to expose an identical declaration surface.

## 9. Extension

To admit a **kind**, a system names the category it occupies and the provenance it carries. This
document stays unchanged.

A change that adds, removes or merges a **category** is an ontology revision. It MUST be deliberate. It
invalidates every category contract, kind classification and cross-cutting obligation stated in
terms of the affected category. A revision is not an addition.

The test of the design is whether **a genuinely new kind requires a change to the ontology**. When a new
kind fits an existing category, the categories follow roles, as they should. When kind after kind needs
a new category, the categories follow the kinds that happened to exist.

## 10. What this ontology does not specify

This revision leaves three classification questions open:

- **Whether Evidential is a peer category.** *Definitional* through *Participatory* describe the
  semantic role of a declaration. *Evidential* describes a record's relationship to execution. This
  revision treats it as a peer category. Whether it is instead an orthogonal produced-state
  dimension is unresolved.
- **Whether provenance remains an independent axis** or folds into the kind contract. This revision
  keeps it as an axis because it does not reduce to category.
- **Whether Participatory is primary** or a sub-role of normative authority.

Demonstration resolves each question. A candidate answer must
classify real elements without merging any distinction that §7 forbids.

A fourth question is of a different order, and a reader MUST NOT confuse it with these: **whether the
seven-category set is minimal**, or whether one pair could merge without loss. That is a question of
design quality, judged by GO-12. It is not a classification question. An ontology may be non-minimal
and entirely valid. Minimality is not a precondition of conformance and never becomes one.

## 11. Normative invariants

- **GO-1.** Every element MUST have exactly one primary semantic category (§3).
- **GO-2.** Every semantic element MUST have exactly one provenance — authored, derived, or produced
  — describing how that element came into existence. Later representations or materializations
  MUST NOT change it (§6).
- **GO-3.** A kind MUST declare its semantic category and any provenance constraint its kind
  contract imposes. A system MUST establish an element's provenance explicitly, and MUST infer
  neither category nor provenance from an artifact's name, location, or content (§8).
- **GO-4.** A secondary relationship MUST NOT alter, extend, or make ambiguous an element's primary
  category (§5).
- **GO-5.** No element's declarations may violate its category contract (§4).
- **GO-6.** An evidential element MUST NOT be referenced as a source of authority (§4.1).
- **GO-7.** A participatory element MUST NOT carry behavior, and its identity MUST NOT constitute
  authority (§4.1).
- **GO-8.** An operational element MUST NOT be a source of authority (§4.1).
- **GO-9.** Derived and produced elements MUST NOT be sources of governance authority. They MUST
  carry provenance identifying their source or producing operation (§6).
- **GO-10.** A semantic category MUST NOT establish, extend, or limit what an element governs (§1,
  §7.2).
- **GO-11.** Authority, concern, federation, and namespace MUST NOT be encoded in a single
  identifier (§7.2).
- **GO-12.** Admitting a new kind MUST NOT require an ontology revision (§9).
- **GO-13.** A binding element MUST stay within what policy permits, and MUST NOT add to or change the
  meaning of the name it ties (§4.1).
- **GO-14.** An authored element MUST belong to the one track that admits its category (§3.2).

## 12. Conformance

The conformance subject of this document is a **classification**: the assignment of categories to kinds and
provenance to individual elements, together with the applicable category contracts.

A classification conforms when all of the following hold:

- Every kind declares its primary category and any provenance constraints its contract imposes.
  Every element has exactly one primary category and one established provenance (GO-1 to GO-3).
- No artifact's declarations violate the category contract its kind inherits (GO-5).
- The authority-bearing prohibitions hold. Evidential, operational, derived and produced elements
  are not sources of authority, and identity is not authority (GO-6 … GO-9).
- Nobody relies on a category to establish what an element governs (GO-10).
- Each binding stays within policy, and each authored element sits on the track that admits it (GO-13,
  GO-14).
- The four partitioning concepts remain separately expressible (GO-11).

A classification that satisfies all of these may still be a poor ontology. Its categories may be
drawn too finely, or its contracts may carry obligations that belong to a single kind. That is a
question of design quality, judged by GO-12. It is not a conformance question.
