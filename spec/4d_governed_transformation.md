# Governed Transformation

## 1. Scope

People want a system to do something new. **Governed transformation** is how that need becomes
declarations of the system. People make the decisions, machines check them, and nothing gets lost or
invented on the way. This document specifies the rules.

| Question | Where to look |
|---|---|
| What is a transformation, in terms of the PGC Model? | §§2–3 |
| In which order does the work go? | §4, phases and the dossier |
| How do we write decisions so that a machine can check them? | §§5–7, registers and rules |
| Does a good document always pass? | §8 |
| Who decides, and what happens to open questions? | §§9–10 |
| How do we know what the system already does? | §11, the baseline |
| What about the very first change? | §12 |
| When is a design ready to generate from? | §13, sufficiency |
| When is the change done? | §14, proof |

This document closes Part IV. Governed Construction determines whether candidate declarations may exist.
This document specifies where those candidates come from. **Transformation is itself a governed
subject** (SM-9). This document leaves the number and names of phases, the tools and the document
formats open.

### 1.1 One change, from start to finish

This example is informative.

> 1. A manager says: "Reviewers must be able to ask an applicant for more information."
> 2. A worker writes the need down in named fields, and asks what the fields leave open. How long may the
>    applicant take? The worker does not guess. The question waits for the manager by name.
> 3. The manager answers "14 days". The answer goes into its field.
> 4. The worker believes that an "application closed" event exists. A look at the current snapshot confirms
>    it.
> 5. The checker runs every rule over the documents. One finding names a field: no outcome covers an
>    applicant who never answers. The manager decides, and the checker finds nothing more.
> 6. The manager accepts the design. A machine generates the declarations from it.
> 7. Construction admits them. The system runs, and a check shows that a late applicant ends as the manager
>    decided.

### 1.2 The words this document uses

| Term | In the example |
|---|---|
| **phase** | one stage of the work, such as step 2 |
| **dossier** | everything the phases wrote, with the record of each check |
| **register** | one named list with declared fields, such as "open questions" |
| **check kind** | one mechanism, such as "is this field empty?" |
| **verdict** | the result of all rules for one document |
| **gate** | the point where a person accepts, as in step 6 |
| **worker** | whoever drafts: a person or a program |
| **rung** | how close a register is to the final declarations: business words first, artifact names later |
| **grounding** | the look at the current snapshot in step 4 |
| **sufficiency** | the design states every fact that generation needs |
| **generation** | the act that turns a sufficient design into candidate declarations |

Four of these words need an exact meaning. A <a id="term-check-kind"></a>**check kind** is one reusable form of test that a rule
applies to a phase document. A <a id="term-verdict"></a>**verdict** is the determination that all the rules of a phase give
for its document. A <a id="term-rung"></a>**rung** is a register's level of detail, between business words and the names
and fields of the final declarations. <a id="term-generation"></a>**Generation** is the act that turns a sufficient design into
candidate declarations. Construction then judges those candidates.

This document introduces the terms **dossier**, **phase**, **register**, **check kind**, **verdict**,
**gate**, **worker**, **rung**, **grounding**, **sufficiency**, and **generation**. The Conceptual
Model, the PGC Model or Parts II–IV defines every other term it uses.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. Transformation as a governed transition

Transformation is the PGC Model's transition schema applied to one subject:

| | In transformation |
|---|---|
| `S` | the baseline — what the system currently is |
| `π` | a stated need, together with the human answers it requires |
| `C` | the governance applicable to changing this system |
| `S′` | the next baseline |
| `ε` | the dossier and the record of what was determined at each phase |

**If the baseline did not change, the system did not change.** Transformation takes an existing
baseline as input and produces the next one. It is not authoring beside a system (Conceptual Model,
*transformation*).

## 3. Five separations

This model exists to keep apart five things that people often blend:

```
what is decided  ≠  who decides it  ≠  what makes a design sufficient  ≠  what proves it works
                      and, orthogonal to all four:   may it proceed  ≠  how good it is
```

- **Decisions** are recorded in registers and judged by declared rules.
- **Deciders** are human where judgement is irreducible. A worker may draft, but it never decides.
- <a id="term-sufficiency"></a>**Sufficiency** is the property that a design states every fact generation requires. It is
  measured, never assumed.
- **Proof** is execution against real state. Document admissibility is not proof.

**A realization that merges any two of these is non-conforming.** Each merger has a signature:

- merging the first two produces a pipeline that invents business content;
- merging the second two produces a pipeline that reports success over a system that does nothing;
- merging the last pair produces a quality score that has quietly become a second gate.

## 4. The sequence

A transformation is a set of phases, ordered by what each depends on. A <a id="term-phase"></a>**phase** is one stage of a
transformation. It reads what precedes it, emits the document it declares, and is judged. The
<a id="term-dossier"></a>**dossier** is the documents that the phases emit, together with the record of what was determined at
each.

The order is a dependency order, not necessarily a line. Two phases that do not read each other may
be produced in either order, or at once. The diagram below shows the common case, not the required
shape.

```
need → P₀ → P₁ → … → Pₙ → sufficiency → generation → execution
       └─ rule set per phase ─┘   └ measured ┘        └ proves ┘
```

- **A dossier is evidence, never a member of the governed system.** It records how a change was
  reached. It is not admitted, not executed, and not part of any baseline.
- **Phases hand off explicitly.** A phase declares what it emits and what the phases that depend on
  it consume. An unchecked handoff looks the same as a preserved one. So **a phase MUST report an
  absence, and never pass it silently**.
- **Phases differ in kind.** Some decide. Some only restate. A phase that decides nothing is a
  projection (§10), and a person MUST NOT author it by hand.
- Validation judges the sequence against a baseline (§11), never against "the current system".

**Each step rests on a decision.** A phase starts from what the phases before it settled. It then adds
one or more decisions or applies a declared rule. For each addition it records the decision, the need or
the rule behind it, and any question that remains. Write `M` for what the design says so far, `x` for a
decision and `f` for the rule that applies it:

```text
M_next = f(M, x)
```

The same start, the same decisions and the same rules give the same design. When several designs would
meet the need, a person chooses one, and the choice is a decision like any other.

## 5. Registers and rules

A phase document consists of registers, not prose. A <a id="term-register"></a>**register** is a named collection of entries
with a declared field set. This document does not specify whether a register is realized as a table,
as typed records or in some other form. It requires that the register's fields are declared and that
content is addressed by them.

- Governed content MUST live in registers. Prose in a phase document is commentary and MUST NOT carry
  governed content.
- **A transformation MUST declare each rule as data**, and MUST NOT express it as procedure. The
  declaration states the rule's identity, the register it governs, the **check kind** that evaluates
  it, and its parameters. Adding a governed rule MUST NOT require a new mechanism, and a new
  mechanism MUST NOT carry a rule's intent.
- A **check kind** is a mechanism, such as *is this field empty* or *does this identity exist in the
  baseline*. It carries no policy and knows nothing of why it matters.
- **The set of check kinds MUST be closed**, and an unknown check kind MUST fail hard. A checker that
  silently skips a rule reports green over an unevaluated subject.
- **A checker MUST evaluate every declared rule.** There MUST be no short-circuiting on the first
  failure.
- **A transformation MUST demonstrate that every declared rule can refuse.** A rule set is not
  evidence that its rules can fail (EN-5).
- A **verdict** is the determination reached by applying a phase's rule set to its document. For each
  finding, a verdict MUST name the rule and the location. A **location** identifies the register, the
  entry and the field the finding concerns. A count is not a verdict.

A realization SHOULD derive structural rules from the phase's own document declaration instead of
restating them. A document's shape then has one declaration, not two that can disagree.

**Registers, rules and check kinds are declaration elements, not artifacts** (Machine Block §7.1). They
are governed because the phase document that carries them is governed. They are closed because its
surface is closed. **They need no artifact kind of their own.** A profile decides the sufficiency
criterion (§13).

A **check kind** is a mechanism. It is unrelated to the artifact kinds that the Kind Vocabulary admits.

### 5.1 A rule set is not evidence that its rules can fail

A rule may be unable to refuse anything. **Register rules fail this way in forms that no reading of
the rule reveals:**

- a rule whose parameters name a field the register does not declare **reads every value as empty and
  reports clean**;
- a check that resolves a field name by prefix is satisfied by a longer sibling, so **a register can
  lose a field and report clean**.

Both failures are silent. Both leave a rule set reporting green over an unevaluated subject. Neither
can be found by inspecting the rule. So a realization must **demonstrate refusal, not declare
intent**. For each declared rule, it must exhibit a document the rule refuses.

This is the vacuity rule (Enforcement & Refusal §4.2) applied to registers.

## 6. Declared fields

- A field constrained to a set of values MUST declare that set **as part of the register's own
  declaration**. A vocabulary held apart from the declaration it constrains is a second declaration,
  and it can disagree with the first.
- **A register's entries MUST be individually addressable.** A determination about one entry MUST be
  able to name that entry and no other. This document does not specify how an entry is addressed, by
  declared key, by position or otherwise. Addressability is what makes a finding reportable rather
  than merely counted.
- **A register MUST declare its emptiness, never leave it inferred.** A register with nothing in it MUST
  say so. Otherwise a register nobody filled in looks the same as a register whose author considered it
  and found nothing. Only the second is an answer.
- A register MAY be optional. **Optional means *may be empty*. It does not mean *may be absent*, and
  it never means *may be unconsidered*.**

## 7. The purity ladder

A transformation moves from business language to bound identity. The transformation MUST keep the
**rungs** apart.

- Each register MUST declare its rung.
- **A register at a business rung MUST NOT name a constructed artifact identity.** Naming one is design
  leaking into a phase that has not reached design.
- Where a rung cites evidence from the baseline, the citation MUST occupy a field declared for it,
  never the content field itself. The business meaning and the identity that grounds it are two
  facts. Merging them makes the first uncheckable.
- A realization MAY name an artifact before it identifies it. Where it does this, it MUST reconcile
  the provisional name and the identity later bound to it **in both directions** (§9).

This is the separation of behavior from implementation, applied *within* the transformation as well
as to its output. A realization that lets a business register name an implementation has no rung
left to protect.

## 8. Admissibility is not quality

Where a realization scores documents:

- **Only the rule set MUST decide whether a document may proceed.**
- **A quality score MUST NOT gate.** An admissible document MAY score poorly. Declared open questions
  are the ordinary reason. An inadmissible document MAY score well.
- A realization MUST declare what it scores, and declare it where the governance lives, not inside a
  tool.
- **A score MUST NOT also count a value that admission refuses.** Admission has already refused the
  document. A second score of the value counts one defect twice. A reader comparing two documents would
  then see a gap that measures how many ways one fact was counted. So when a rule starts refusing a
  value, the same change removes the scoring term for that value.

## 9. Human engagement

This model engages human judgement exactly where it is irreducible. It makes that boundary explicit,
not cultural.

### 9.1 Questions are asked, never guessed

- A phase that cannot determine a value MUST record it as an **open question against a named
  owner**. It MUST NOT fill the value in. It MUST NOT hedge it with a placeholder. A field stating
  that the question is unanswered reads as decided to every later phase.
- **An unresolved blocking question MUST make its document inadmissible.** Otherwise the next phase
  answers it by invention.
- **The checker reports, and the responsible person answers.** The checker names each gap, conflict and
  ambiguity. It never proposes a default as the answer. A guess could change what the business wants, or
  give someone an authority that nobody intended.

### 9.2 Preservation is bidirectional

- Human semantic content enters **exactly once**. A later phase MUST preserve it, reference it, or
  supersede it while declaring that it has done so. A checker MUST refuse a silent replacement. This
  applies to narrative content that no register can derive, as much as to rows.
- A phase MUST NOT drop what its prior committed to, **and MUST NOT state what its prior does not.**
  Usually only the first is checked. **A fabricated fact walks through a pipeline that checks only
  for loss.**

### 9.3 Gates

A <a id="term-gate"></a>**gate** is a point at which a person accepts a phase's document. **A gate is not a verdict.** A
document may be admissible and still not accepted.

- A transformation MUST declare its gates, and a phase MUST NOT pass one implicitly.
- A document SHOULD carry the lifecycle state it has reached, from a declared vocabulary. Then nobody
  reads *admissible* and *accepted* as one claim.

### 9.4 A worker may draft; it MUST NOT decide

A <a id="term-worker"></a>**worker** is whatever produces a phase document: a person, an interactive assistant, or a
programmatic model.

- The rule set answers whether a document is admissible. The human answers whether a business
  question is answered.
- **A worker MUST record a human answer as declared register content**, addressed by the field of
  the register where the question opened (§5, §9.1). An answer given in conversation and never
  recorded in a register has not been given. It is not addressable, not preserved and not comparable.
- **Given the same human answers, any worker MUST yield the same admissible registers**, and so the
  same artifacts. Prose wording may differ. Nothing governed may.

**"The same human answers" means the same declared field values, and nothing looser.** Over free
prose, nobody could check the obligation. Two answers that mean the same thing in different words
would look the same as two different answers. An obligation nothing can refuse is not in force
(EN-1). Over declared fields, comparison decides the obligation. The demonstration TR-13 requires is
to run two workers against one recorded answer set and compare their registers.

This is the same line §5 draws for everything else the transformation governs. Governed content lives
in registers, and prose is commentary. **A human answer is governed content.**

This makes workers interchangeable. It is the transformation-side form of the family's standing
rule: a realization may derive knowledge and may not assign significance (GC-8).

## 10. Projected phases

After everything above, a phase's content may be **uniquely determined by its prior**. A machine
MUST produce such a phase, and a person MUST NOT author it by hand.

Such a phase is a projection in the Projection Standard's sense: a deterministic derivation from a
defined source. Everything that document requires of a projection holds of it, including
faithfulness and regenerability.

- A realization that declares a projected phase MUST declare **where a question discovered while
  producing it goes**. It goes back to the phase that owns it, which is then projected again. It
  MUST NOT enter at the projected phase.
- **A projection MUST refuse to run against an inadmissible prior.** Otherwise it launders an open
  question into a document that reads as settled.
- **A projected phase's rules govern amendment, not authorship.** A projection cannot fail the rules
  that check what it was built from. So a realization MUST NOT read a projected document's verdict as
  evidence about the change.

## 11. Baseline and grounding

- Validation MUST judge every transformation against a **named, frozen baseline**. The baseline is
  identified by content, not by location (SN-2). If validation used "whatever is current", a
  regression would look the same as a rebuild.
- **Validation MUST NOT judge a transformation against a baseline that already contains its own
  output.** Every identity it assigns would collide with itself.
- Re-baselining MUST be a deliberate, recorded act.

### 11.1 Grounding

<a id="term-grounding"></a>**Grounding** establishes, from a named baseline, the existing facts on which a transformation
depends. A transformation MUST **ground** each claim about what the system already provides. It reads
the claim from the baseline through a declared inspection interface. It MUST NOT rest the claim on
assertion.

A transformation MUST keep three things in separate registers. Two of the three failures are silent:

| | Authoritative | Resolved by |
|---|---|---|
| a business truth | the human | taken as given |
| a belief about what exists | nobody yet | grounding against the baseline |
| an open question | nobody | asking the named owner |

**A belief recorded as a truth is never verified. A question recorded as a truth is answered by
invention.**

### 11.2 Grounding must answer about a named thing

**The inspection interface MUST be able to answer about a named artifact, not only enumerate.**

Some rules must compare a design against what one existing artifact currently declares. If grounding
produces only inventories, nobody can write such a rule at all. A realization with enumeration-only
grounding will find whole classes of rule inexpressible at design time. Those rules will migrate to
later, weaker checks. **That is a limitation of the interface, not of the rule.**

### 11.3 Evolution is never greenfield

A transformation's distinguishing logic, such as reuse against authoring, placement and preservation,
has meaning only against a baseline. **A realization that validates only greenfield runs leaves all
of that logic unexercised while reporting success.**

Exactly one transformation legitimately has no baseline: the first (§12). Every later transformation
has one. A validation that treats any of them as the first exercises none of the logic that makes
transformation *transformation*.

## 12. The first transformation

Every requirement above presumes a baseline. **The first transformation of a system has none.** It
proceeds from the empty governed state to the first baseline (PGC Model §11).

This is not an exemption, and a realization MUST NOT treat it as one. Exactly what a baseline would
have supplied differs, and nothing else.

### 12.1 What differs

| | Ordinarily | At genesis |
|---|---|---|
| the input `S` | the baseline | the empty governed state |
| grounding reads from | the baseline | nothing — there is nothing to read |
| the closure judging it | the governance already in force | the proposal's own declared governance composed with the profile it claims |

### 12.2 What does not differ

Everything else holds unchanged:

- declared rules judge the phases;
- questions are asked, not guessed;
- human content enters once and is preserved in both directions;
- gates are declared;
- sufficiency is measured before generation;
- execution against real state proves the result.

**A first transformation is judged more, not less.** A later transformation can ground a claim
against a baseline. This one cannot. So it carries the full burden of every claim it makes about what
exists. And no prior state exists whose survival would signal a mistake.

### 12.3 Emptiness is declared, not skipped

A genesis transformation keeps its grounding registers. **It declares them empty** (§6). Otherwise a
register nobody filled looks the same as a register whose author established there was nothing to find.
At genesis every grounding register is legitimately the second kind. That is exactly when the first kind
is easiest to mistake for it.

### 12.4 The claimed profile stands in for the baseline

A genesis transformation MUST name the profile it claims, and the transformation MUST NOT author that
profile itself (SN-7).

This keeps the first transformation from certifying itself. Ordinarily a transformation is judged
against governance already in force, and against a baseline it did not write. At genesis both are
absent. The claimed profile is the only thing left that the transformation did not author. **Without
it, a first transformation would declare its own rules, satisfy them, and be, by its own account,
perfectly governed.**

### 12.5 Once

**Only the first transformation of a system may proceed without a baseline.** Every later one has a
baseline, and validation MUST judge it against that baseline (TR-15).

A later transformation MUST NOT claim genesis. That holds for a new domain, a new region, a subsystem
introduced whole, and a baseline that is inconvenient to obtain. After genesis, nothing constitutes
itself (AI-17). A transformation that claims otherwise proposes to introduce governance that nothing
in force admitted.

## 13. Sufficiency and generation

Two different things can go wrong before generation, and a realization MUST keep them apart:

| Failure | Statement | Repaired by |
|---|---|---|
| **design** | the register is incomplete or contradictory | re-authoring a register |
| **sufficiency** | the design is valid and does not fix an artifact | amending the design language |

- **A transformation MUST determine sufficiency before generation, and generation MUST refuse a
  design that leaves unfixed any fact it needs.** **A generator that supplies a fact
  the design omits is a second, ungoverned design authority.** This document leaves open how
  sufficiency is determined. Two approaches discharge it equally: a proportion of required facts
  against a declared threshold, and a per-artifact test that refuses on the first artifact the
  design does not fix. The determination must complete before anything is written.
- **A generated artifact MUST be a function of the design alone.** It MUST NOT be a function of the
  design and the current baseline. Otherwise the same dossier would generate different artifacts against
  two baselines.
- **Amending an existing artifact is a whole redeclaration, not a delta.** So a design may state less
  than the artifact already holds. A realization MUST therefore compare an amendment against what it
  replaces, and **MUST refuse one that narrows it**.
- **The generation order MUST be a schedule, not a list.** It MUST cover everything it schedules
  without gaps. It MUST place everything an artifact depends on before that artifact. A gap is a
  dropped artifact that reads as an ordering choice. This document does not specify whether mutually
  independent artifacts are ordered relative to one another.
- **Scheduling and amendment are different acts, and a realization MUST perform both.** An artifact
  that already exists cannot be scheduled for authoring. A realization that generates only scheduled
  artifacts silently skips every amendment.
- Every generated artifact MUST trace to something the transformation asked for, **and generation MUST
  produce everything asked for.** A checker MUST check both directions.

### 13.1 Is the specification complete?

A design aims at a complete specification (PGC Model §2.3): every decision has a declared basis, every
reference resolves and every structural rule holds. A checker can put these questions to the
declarations before anything runs. Each document owns its own questions.

| Subject | Question | Specified in |
|---|---|---|
| **Shape** | Does every value, link and whole match its declared shape? | Machine Block §12.1 |
| **Narrowing** | Does each source of rules only narrow what the one before it allows? | PGC Model §2.2 |
| **Policy** | Does the behavior cover what policy requires and stay within what it permits? | PGC Model §2.8 |
| **Ownership** | Does each capability, record type, transition and interaction have one owner? | PGC Model §§2.7–2.9, Records & Transactions §4 |
| **Steps** | Does each step resolve to one operation, and does each outcome have an answer? | Execution Model §3.3, Governed Construction §7.1 |
| **Starts** | Does each start path have its grant, and does each arrival have an answer? | Interaction §4, §8.2 |
| **Bindings** | Does each binding state its basis and stay within policy? | Component Standard §6.1, Governance Semantic Ontology §4.1 |
| **Claims** | Can the named verifier settle each claim? | Evidence, Attestation & Provenance §12 |
| **Rules about runs** | Does each one declare how the system enforces it? | PGC Model §2.3 |
| **Composition** | Do the crossings resolve, and do the duties hold together? | Composition & Federation §10 |

A missing or contradictory answer is a finding. It names the declarations involved, and the responsible
person resolves it. The table shows what the specification says. Only proof (§14) shows what the system
does.

## 14. Proof

Three results are **jointly insufficient** to establish that anything works: document admissibility,
determined sufficiency, and generation with zero differences.

**A transformation MUST NOT count as complete until its system has run against real state and a
checker has observed that the stated acceptance criteria hold.**

- An acceptance criterion MUST assert **the state it claims**, never the status a call returned. A
  success code over an operation that did the wrong thing does not satisfy the criterion.
- A checker MUST settle a criterion about **data** by operating on such data. An example is the
  claim that records written before a change remain usable. A sealed representation cannot resolve
  such a criterion, because it declares stores and never their contents.
- **A rule that passes because a value is absent has not passed.**
- **The design MUST discharge each refusal the business declared, and a checker MUST check the
  discharge against what it does.** A design that states it has handled a refusal has stated something.
  Whether the artifacts it fixes actually refuse is a different question. Only the second question is
  the discharge. This is the fabrication check of §9.2 applied to refusals. A pipeline that checks
  only that a discharge was declared admits a design that declares it and does nothing.

## 15. What a host must provide

A transformation needs three things from whatever hosts it. A realization MAY provide them any way it
chooses:

- **An addressable system**: artifacts with stable identities that a baseline can name and a design
  can cite (ID-1).
- **An inspection interface**: a way to read facts about a baseline without reaching into the
  machinery that produced it (§11.2). A transformation that grounds through construction
  internals couples itself to a build mechanism. That is non-conforming in substance, if not in form.
- **A sealing mechanism**: where a rule set is judged inside the governed system as well as outside
  it, some way for the rule set to exist there. A realization that judges documents only outside the
  system needs none.

### 15.1 One rule set, two readers

A realization may judge documents both outside the governed system and inside it. Then **the rule
set MUST have a single declaration**, and the copy the system holds MUST derive from it. A check
MUST be able to detect divergence. When two readers disagree about admissibility, nobody can
tell which one is correct.

## 16. What this document does not specify

- **The phases**: how many, what they are called, and what each decides.
- **The register shapes**, column names or document format.
- **The check kinds** available, beyond that the set is closed.
- **The sufficiency criterion**: what counts as fixing every fact that generation needs, and how that
  is determined. The applicable profile declares it (Normative Platform Profile §7).
- **Who the owners are**, or how questions reach them.
- **The mechanism of generation.** Once candidates exist, Governed Construction takes over.

## 17. Normative invariants

- **TR-1.** A transformation MUST be a governed transition, and its dossier MUST NOT be a member of
  the governed system (§2, §4).
- **TR-2.** Governed content MUST live in registers. A phase document's prose MUST NOT carry it (§5).
- **TR-3.** A transformation MUST declare its rules as data. The set of check kinds MUST be closed,
  and an unknown check kind MUST fail hard. A checker MUST evaluate every declared rule (§5).
- **TR-3a.** A transformation MUST demonstrate that every declared rule can refuse. A rule set alone
  is not evidence that its rules can fail (§5.1).
- **TR-4.** A verdict MUST name the rule and the location of each finding. A location identifies the
  register, the entry and the field concerned (§5).
- **TR-5.** A register MUST declare a constrained field's admissible values in its own declaration,
  and MUST declare its emptiness rather than leave it inferred (§6).
- **TR-5a.** A register MUST make each of its entries individually addressable. This document leaves
  the addressing mechanism open (§6).
- **TR-6.** Each register MUST declare its rung. A business rung MUST NOT name a constructed
  identity. Grounding evidence MUST occupy a field declared for it (§7).
- **TR-7.** Where a realization names an artifact before it identifies it, the realization MUST
  reconcile the provisional name and the bound identity in both directions (§7).
- **TR-8.** The rule set alone MUST decide admissibility. A quality score MUST NOT gate, and
  MUST NOT score a value that admission refuses (§8).
- **TR-9.** A worker MUST record an unanswered question as unanswered, and MUST NOT fill it in or
  hedge it. A blocking question MUST make its document inadmissible (§9.1).
- **TR-10.** Human semantic content MUST enter once. Later phases MUST preserve, reference, or
  declare supersession of it (§9.2).
- **TR-11.** A checker MUST check preservation in both directions: nothing dropped, nothing invented
  (§9.2).
- **TR-12.** A transformation MUST declare its gates, and MUST NOT infer acceptance from
  admissibility (§9.3).
- **TR-13.** Given the same human answers — the same declared field values (§9) — any worker MUST
  yield the same admissible registers (§9.4).
- **TR-14.** A machine MUST project a phase that its prior determines, and that phase MUST refuse an
  inadmissible prior. A reader MUST NOT treat its verdict as evidence about the change (§10).
- **TR-15.** Except at genesis (TR-15a), validation MUST judge a transformation against a named
  frozen baseline that excludes the transformation's own output (§11).
- **TR-15a.** Only the first transformation of a system MAY proceed without a baseline. It MUST name a
  profile it did not author, MUST declare its grounding registers empty rather than omitting them,
  and MUST satisfy every other requirement of this document. A later transformation MUST NOT
  claim genesis (§12).
- **TR-16.** A transformation MUST ground each claim about the existing system. It MUST keep truth,
  belief and question in separate registers. Grounding MUST be able to answer about a named artifact
  (§11.1, §11.2).
- **TR-17.** A transformation MUST determine sufficiency before generation, and generation MUST
  refuse a design that leaves unfixed any fact it needs. This document leaves open how a
  transformation determines sufficiency (§13).
- **TR-18.** A generated artifact MUST be a function of the design alone (§13).
- **TR-19.** An amendment MUST be a whole redeclaration and MUST NOT narrow what it replaces (§13).
- **TR-20.** The generation order MUST be gapless over what it schedules and dependency-respecting.
  This document leaves open whether independent artifacts are ordered relative to one another (§13).
- **TR-21.** Generation MUST cover both authored and amended artifacts. A checker MUST check it in
  both directions against what the transformation asked for (§13).
- **TR-22.** Completion MUST require execution against real state, with criteria asserting state
  rather than returned status (§14).
- **TR-23.** The design MUST discharge each refusal the business declares, and MUST state the
  discharge. A checker MUST check the discharge against what it does, not only for being stated
  (§14).
- **TR-24.** Where a rule set has two readers, they MUST derive from one declaration, and divergence
  MUST be detectable (§15.1).
- **TR-25.** A worker MUST record a human answer as declared register content, addressed by field
  (§9).
- **TR-26.** For each decision a phase adds, the phase MUST record the decision, the need or the rule
  behind it, and any question that remains (§4).

## 18. Conformance

The conformance subject of this document is a **transformation**: a dossier, the verdicts reached at
each phase, the artifacts it generated, and the proof that the result works.

A transformation conforms when all of the following hold:

- declared rules judged its phases;
- its human content entered once and survived in both directions;
- its open questions were asked, not guessed;
- its claims about the existing system were grounded, not asserted;
- its design was measured sufficient before generation;
- its result was executed against real state.

**Two demonstrations tell a conforming transformation apart from one that merely completed:**

- **A run against a baseline that already contains related artifacts.** Greenfield exercises none of
  the logic that makes transformation *transformation* (§11.3).
- **A fabrication check.** A phase states something its prior does not, and passes a pipeline that
  checks only for loss (§9.2).

Both failures report success.

The Conformance Test Specification sets out how to test these.
