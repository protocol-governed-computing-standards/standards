# Governance Closure & Authority

## 1. Scope

Before a system judges a request, it must know which rules apply and why. That answer is the governance
closure. This document specifies how a system establishes one.

| Question | Where to look |
|---|---|
| Which questions must a system keep apart? | §2, eight concepts |
| Who may decide, and who accepts for them? | §§3–3.9, authority |
| Who may ask? | §3.6, standing; §3.8, roles |
| When does the person concerned have a say? | §3.9, consent |
| How far does a rule reach? | §5, scope |
| How does a rule come to apply to a subject? | §§6–8, admission, inheritance and import |
| What if two authorities work together? | §9, federation |
| How does a system put the answer together? | §10, closure |

**Example (informative).** A reviewer asks to accept an applicant.

> 1. The system finds the elements that apply: the domain's constitution and the platform's.
> 2. It checks the authority behind each one. The domain's owner may decide who becomes a user.
> 3. It checks that each element's scope covers this workflow.
> 4. It finds an element that gives reviewers standing for this request.
> 5. It combines the rules. The closure is now established, and the system can judge the request.
>
> If step 2 found a rule with no authority behind it, the system would refuse and stop there.

The Governance Standard specifies what governance is. The PGC Model specifies the properties of a
closure (§7 there). This document specifies what a system does to establish one.

This document introduces the terms **constituting act**, **jurisdiction**, **delegation**,
**inheritance**, **import**, **principal role**, **role holding** and **consent**. The Conceptual Model
or the Governance Standard defines every other term it uses.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. Eight concepts, none derivable from another

The Conceptual Model defines authority, ownership, scope, standing, admission and closure as distinct
concepts. This document adds inheritance and import. **Nobody can infer any of the eight
from another.** People have confused each pair below in practice, and each time the system looked governed:

| | Answers | Conflated with | What the conflation causes |
|---|---|---|---|
| **Authority** | by what right does this govern? | ownership | whoever wrote it governs it |
| **Ownership** | who is responsible for this? | authority | responsibility is read as jurisdiction |
| **Scope** | how far does this reach? | authority | reaching a subject is read as being entitled to |
| **Concern** | what subject matter is this about? | authority | classifying a topic constitutes jurisdiction over it |
| **Standing** | may this principal ask? | reachability | whoever can reach a surface may use it |
| **Admission** | is this part of the system? | presence | being found is being admitted |
| **Inheritance** | what does this receive from above? | containment | location determines governance |
| **Import** | what has been brought across a boundary? | inheritance | crossing a boundary happens silently |

Each pair merges two questions into one answer. After that, no check can tell them apart. So the system
itself must keep the distinction visible.

## 3. Authority

**Authority** is the capacity of a governing element to bind a subject (Conceptual Model §5). In this
document, **an authority** is the party that capacity comes from. It answers the question *who may decide*.
A constituting act names it (§3.1).

A <a id="term-jurisdiction"></a>**jurisdiction** is what an authority may decide: the subjects it may govern and the governance
decisions it may make about them. The act that constitutes an authority also constitutes its
jurisdiction. An authority never gains jurisdiction by reaching a subject, containing it or
classifying it. Scope, containment and concern are separate questions (§2, §5, CA-6).

### 3.1 Constitution

An authority exists by a <a id="term-constituting-act"></a>**constituting act**: a declared act that brings it into being and states
what it may decide. None of these constitutes an authority:

- **being needed.** A subject that requires governance does not thereby create something entitled
  to supply it.
- **being first.** Precedence in resolution, loading or authoring order is mechanism (AI-2).
- **containing something.** Containment is location (§7).
- **naming something.** An identifier is a label, not a claim.
- **classifying something.** A concern may be organized, indexed and reasoned about with no
  jurisdiction constituted over it (§5).

### 3.2 What an authority must be able to answer

A purported authority MUST be able to answer all five of the following **from declared artifacts
alone**. If it cannot, it has not demonstrated distinct governance authority, and a system MUST NOT
admit it as one:

1. **Who** the authority is.
2. **What constituting act** created it.
3. **What subjects** fall within its jurisdiction.
4. **What governance decision it may make that no other authority may.**
5. **How it relates** to the authorities above it and beside it.

Question 4 does the most work. Suppose another authority could make every decision this one can. Then
this one has no jurisdiction of its own.

These questions establish that an authority **has jurisdiction**. They do not establish the **scope** of
any individual governing element under that authority. A system determines scope separately (§5).
Question 3 asks what subjects fall within the authority's reach. It does not ask the authority to
enumerate the extent of every element it governs through. That reading would merge authority back into
scope.

### 3.3 Independence

An arrangement that passes §3.2 meets a necessary condition, **not a sufficient one**.

**The authority that constitutes and exercises a jurisdiction MUST be distinguishable from the
authority whose subjects that jurisdiction governs.** An authority that governs its own constituting
artifacts is exercising self-governance. That is a concern of the one authority, not a second
authority.

This test separates a genuine division of jurisdiction from a division of subject matter dressed in
jurisdiction's vocabulary. A test of one particular arrangement is a determination about that
system. This document specifies the test, not its outcome anywhere.

### 3.4 Delegation

<a id="term-delegation"></a>**Delegation** is the act by which one authority lets another decide part of what falls in its own
jurisdiction. An authority MAY **delegate** part of its jurisdiction to another. Delegation is itself
a governed act, and three rules bound it:

- **No delegation exceeds its source.** An authority cannot delegate what it does not hold.
- **Delegation is declared and revocable.** An undeclared delegation looks the same as an authority
  that constituted itself.
- **Delegation does not divide responsibility.** The delegating authority stays answerable for what
  it delegated. Delegation moves the decision, not the accountability.

### 3.5 No enumeration of authorities

**This family defines the condition under which an authority may exist. It does not define how many
may exist, and it does not enumerate which.** A ceiling, a whitelist or a fixed roster would be the
same error in a new place. An authority could then be legitimate by appearing on a list rather than
by meeting the condition. And a system could refuse an authority that meets the condition because
the list omits it.

### 3.6 Standing

A governing element gives a principal **standing** to present a class of proposal to a subject
(Conceptual Model). Three rules bound it:

- **Standing comes only from jurisdiction.** A governing element gives standing only over subjects
  within its authority's jurisdiction. A domain gives standing on its own surfaces. It never gives
  standing on the platform's surfaces, or on another domain's.
- **Standing names a stated set of principals.** A governing element names the principals it
  entitles, or the class they belong to. "Whoever can reach this" names no set. An element that
  entitles every principal says so explicitly, as CA-7 requires of scope.
- **Composition never widens standing.** A closure composes standing by dominance, like any other
  governance (§10.2). A later element may narrow a principal's standing. No element widens standing
  that another applicable element refuses.

### 3.7 Who accepts for an authority

An authority is rarely one person. **Each authority names, by declaration, the role that accepts for
it.** A governing element enters the system only when that role accepts it. Construction can then check
that the right party agreed, and not only that somebody did.

Acceptance and delegation differ. The role that accepts acts *for* the authority. A delegate holds part
of the jurisdiction itself (§3.4).

**The owner of a domain can change, and the domain's declarations stay as they are.** The authority
names the role. Which party holds the role is governed state. A new owner takes the role by a declared
act. These parties sign it:

- the new owner;
- the outgoing owner, whenever they are able to;
- the steward of a composition the domain belongs to (Composition & Federation §5). For a domain in no
  composition, the authority that constituted the domain signs instead.

Each signature protects somebody. The outgoing owner's signature keeps others from taking a domain away
from an owner who objects. The steward's signature keeps a new owner from appointing themselves. It gives
the steward no authority over the domain's own subjects.

An owner may have died, left or lost the ability to act. The act then says why their signature is
missing, and the other two parties vouch for that reason with their own signatures. An owner who can
sign and declines keeps the role.

The act leaves evidence of each signature and of when the change took effect.

### 3.8 Roles

A <a id="term-principal-role"></a>**principal role** is a declared class of principals in one domain, such as *reviewer*. A governing
element gives standing to the role. A person or a system then acts in it.

A <a id="term-role-holding"></a>**role holding** says that one principal holds one role in one domain. It begins and ends by a
declared act, and that act leaves evidence: who assigned the role, to whom and when. After the holding
ends, the role gives no standing at the next start. A domain relies on its own holdings, so a role in
one domain gives nothing in another.

**Policy can keep roles apart.** It may say that nobody both requests a payment and approves payments.
The system then refuses the second role to anyone who holds the first.

**Policy can keep acts apart.** Two cases need an answer from policy:

- May someone act on a record about themselves, or about a person they represent?
- Which acts on one record need two different people?

For example, a reviewer who is also an applicant must leave their own application to another reviewer.

### 3.9 Consent

Standing says who may ask. <a id="term-consent"></a>**Consent** is a person's agreement to one particular use of facts about
them.

- **Policy gives consent its force.** Policy names the uses that need it.
- **Consent only narrows.** It starts nothing, and it permits nothing that policy rules out.
- **The person can withdraw it.** A withdrawal reaches every run that has yet to commit. A use that
  already committed stands, and a duty may then require its results to be erased.
- **No answer means no.** Consent that is missing, withdrawn or out of date stops the use.
- **An exception needs a rule.** Policy may name one, such as an emergency. The rule says who may use it
  and who reviews each use afterwards.

Consent is part of the state that a rule reads. So a use that lacks consent fails a rule. It is a rule
refusal, and the closure is sound.

## 4. Ownership

**Ownership** is responsibility for a subject: who maintains it, answers for it, and is expected to
change it.

Ownership is not authority. An owner may hold no jurisdiction over what it owns. An authority may
govern subjects it does not own. The two coincide often, so the conflation is easy, and it has
consequences. If a system reads ownership as authority, whoever happens to maintain an artifact gains
the right to decide what governs it.

## 5. Scope and concern

**Scope** is the extent of subjects over which a governing element applies. Scope answers *how far*.
Authority answers *by what right*. The two are independent:

- an element may hold authority over a subject and have a scope that excludes it;
- an element may have a scope that reaches a subject over which it holds no authority.

The second case is a defect, not a grant.

**Concern** is the semantic subject matter being decided about. A system may organize,
classify, index and govern a concern with no authority constituted over it. **A concern
classification MUST NOT by itself constitute an authority or a jurisdiction.**

### 5.1 Universal scope is not scope

**A scope of "everything" states no boundary.**

An authority holds jurisdiction over a named set of subjects. A rule that claims universal scope names
no set. It looks the same as a rule at the root of governance. When several elements claim universal
scope, nobody can tell their jurisdictions apart.

Rules may still apply broadly. The author *states the set*, however large. A determination can then
check it, and a conflicting claim can be tested against it.

## 6. Admission

**Admission** is the determination by which something becomes part of a governed system (§2). It is
a governed transition, with a closure, a determination, a result and evidence.

- Only a determination admits. Being present, discoverable, referenced or expected admits nothing.
- **Admission determines membership in the governed system. Closure determines which admitted
  governing elements apply to a given subject.** Admission does not place an element in every
  subject's closure, or in any subject's closure. The two determinations are separate. An element
  may be admitted and apply to nothing.
- Admission does not confer authority. An admitted governing element governs what it is declared to
  govern and nothing else.
- A subject admitted without a determinable closure is not admitted (§10.3).

## 7. Inheritance

<a id="term-inheritance"></a>**Inheritance** is the passing of governance from one subject to another by a declared structural
relation between them.

- **A system MUST declare inheritance.** A structural relation that carries governance says so. A relation
  that does not say so carries no governance.
- **Containment is not inheritance.** A subject that sits inside a region, a domain, a namespace or
  a document gains no governance from that alone. Where containment does carry governance, a
  declaration says so. Then the declaration governs, not the containment.
- **Inherited governance is not weakened governance.** An inherited element applies as fully as a
  directly declared one, and composes with it by dominance (§10.2).
- **Inheritance does not enlarge authority or silently enlarge scope.** It carries the declared
  governance relation to the inheriting subject. The governing element's authority stays the same.
  Its declared scope also stays the same, except where the inheritance declaration itself
  establishes the applicable subject relation.
- **Inheritance does not transfer authority.** A subject inherits the governance that applies to it,
  never the right to govern.

## 8. Import

<a id="term-import"></a>**Import** is the deliberate bringing of a governing element across a boundary, so that it applies
to subjects on the far side.

**Inheritance extends applicability through a declared relation between subjects. Import establishes
applicability by a declaration of the receiving closure.** Neither changes the authority of the
inherited or imported element. Governance reaches a subject in two different ways, and the two
mechanisms match them:

- because of what the subject *is related to* (inheritance);
- because a closure *took the element in* (import).

A system with only one of them cannot express either structural governance or deliberate crossing.

Import exists because governance must sometimes cross boundaries, and must never do so by accident.
Four rules bound it:

- **The receiving closure declares the import at the point of entry.** A closure states what it
  takes in. Being reachable imports nothing.
- **Import does not extend the imported element's authority.** An element imported into a closure
  governs there because that closure admitted it. Its own authority does not reach further.
- **Import is not re-authorship.** The imported element stays the same element under the same
  authority. A closure cannot alter what it imports by importing it.
- **What is imported is bounded and enumerable.** A closure that imports "whatever applies" has not
  stated what it imported.

## 9. Federation

**Federation** is the relation among *distinct* authorities: how separate jurisdictions coexist,
delegate to one another, and bound one another.

- Federation is a relation. No single authority "has" one.
- Federation needs §3.2 and §3.3 to hold on both sides. Two named regions of one authority's concerns
  remain that authority's concerns.
- Each authority accepts the federation, and a manifest records it. The manifest is the governed
  subject. The relation is not.

Composition & Federation specifies the manifest, what may pass between members and what they owe one
another.

## 10. Closure

The **governance closure** of a subject is the complete determination of which governing elements
apply to it, by what authority each applies, and how their rules compose.

### 10.1 Establishment

To establish a closure for a subject, a system determines:

1. every governing element **admitted as applicable to it**, by direct declaration (Governance
   Standard §3.2), by declared inheritance (§7), or by declared import (§8). Applicability arises
   only by these three paths. The closure is the result of resolving them, not a prior fact about
   what applies;
2. the authority under which each element applies, and that the authority holds jurisdiction over
   this subject (§3);
3. that each element's scope reaches this subject (§5);
4. how the applicable elements compose (§10.2);
5. for a determination over a proposal, that an applicable element gives the proposal's principal
   standing for it (§3.6).

A closure is either established or not. No determination may proceed against a partially
established closure.

### 10.2 Composition

Applicable elements compose by dominance, as the PGC Model defines it, and independently of
order (Governance Standard §7). Composition adds no element and drops none. Exactly the elements
that §10.1 determined compose.

### 10.3 Boundedness

**Governance enters or leaves a closure only by declaration.**

- **Every element enters by declaration.** An element that applies without §10.1 establishing it is
  governance nobody admitted. Its effect looks the same as a mechanism's behavior.
- **Nothing escapes undeclared.** A subject for which no applicable closure can be established is
  ungoverned. Suppose a subject can become ungoverned in a system without a determination making it
  so. That system has a hole in it, not a gap. A subject outside one closure and inside another is
  still governed. Closure is per subject, and it is not globally unique.
- **The closure is enumerable.** A system can state, finitely, what applies to a subject before any
  determination over that subject begins (PGC Model §7).

### 10.4 Failure

Sometimes a system cannot establish a closure. An element may be unresolvable, an authority undeclared
or undemonstrated, a scope indeterminate, an import unbounded, or the principal without standing. Then
**the determination is `refuse`** (SM-4, AI-6).

This is a closure-failure determination, not the outcome of evaluating rules. The system could not
establish the rule set, so it evaluated no rule. PGC Model §8.4 gives the tests for such a refusal. A
system that reports the two alike misdirects every remedy. A declaration repairs a closure failure. A
changed proposal repairs a rule refusal.

## 11. Normative invariants

- **CA-1.** Authority, ownership, scope, concern, standing, admission, inheritance, and import MUST
  be separately determinable. A system MUST infer none of them from another (§2).
- **CA-2.** An authority MUST exist by a declared constituting act. Need, precedence, containment,
  naming, or classification MUST NOT constitute it (§3.1).
- **CA-3.** A purported authority MUST answer all five questions of §3.2 from declared artifacts
  alone, or a system MUST NOT admit it as an authority.
- **CA-4.** The authority constituting and exercising a jurisdiction MUST be distinguishable from the
  authority whose subjects it governs (§3.3).
- **CA-5.** A delegation MUST be declared, MUST NOT exceed its source, and MUST NOT transfer
  answerability (§3.4).
- **CA-6.** A concern classification MUST NOT constitute an authority or a jurisdiction (§5).
- **CA-7.** A governing element MUST declare its scope as a set of subjects. It MUST NOT represent
  scope by the absence of a boundary, or by an unbounded assertion of everything (§5.1).
- **CA-8.** A system MUST declare inheritance. Containment MUST NOT carry governance of itself (§7).
- **CA-9.** The receiving closure MUST declare each import, and its imports MUST be enumerable. An
  import MUST NOT extend the imported element's authority (§8).
- **CA-10.** A system MUST fully establish a closure before any determination over its subject. The
  closure MUST be enumerable before evaluation begins (§10.1, §10.3).
- **CA-11.** No governing element may apply to a subject without having been established in that
  subject's closure (§10.3).
- **CA-12.** Where a system cannot establish a closure, the determination MUST be `refuse`. That
  determination MUST be distinguishable from a rule refusal (§10.4).
- **CA-13.** A governing element MUST give standing only within its authority's jurisdiction, and
  only to a stated set of principals. A system MUST NOT widen a principal's standing by composition
  (§3.6).
- **CA-14.** An authority MUST name, by declaration, the role that accepts for it. A system MUST refuse
  a governing element that lacks the acceptance of the authority it claims (§3.7).
- **CA-15.** A role holding MUST begin and end by a declared act that leaves evidence. Where policy
  keeps two roles apart, a system MUST refuse to let one principal hold both (§3.8).
- **CA-16.** Policy MUST state whether a principal may act on a record about themselves or a person they
  represent, and which acts on one record need two principals. A system MUST refuse what policy rules
  out (§3.8).
- **CA-17.** Where policy ties a use to consent, a system MUST let the use proceed only while that
  consent holds, or under an exception that policy names. A system MUST treat missing, withdrawn or
  out-of-date consent as no consent (§3.9).
- **CA-18.** A domain's owner MUST change only by a declared act that leaves evidence. The new owner
  MUST sign it, together with the steward of a composition the domain belongs to. For a domain in no
  composition, the authority that constituted the domain MUST sign in the steward's place. An outgoing owner
  who can act MUST sign it too. Where the outgoing owner cannot act, the act MUST state why (§3.7).

## 12. Conformance

The conformance subject of this document is a **closure determination**: the account a system gives,
for a subject, of what governs it and by what right.

A closure determination conforms when all of the following hold:

- Every applicable element was established by declaration, declared inheritance or declared import,
  and none by position (CA-11, AI-2).
- Every authority under which an element applies satisfies §3.2 and §3.3 (CA-3, CA-4).
- Every element's scope is a stated set that reaches the subject (CA-7).
- The closure was enumerable before evaluation and complete at determination (CA-10).
- A closure that could not be established produced a refusal distinguishable from a rule refusal
  (CA-12).
- Every principal admitted held standing from an element within its authority's jurisdiction
  (CA-13, SM-13).
- The right role accepted each element, and roles, acts and consent followed policy (CA-14 to CA-17).
- Each change of a domain's owner carries the signatures of CA-18, or states why the outgoing owner could
  not sign.

This document leaves two things undecided. A conforming system may settle either one either way:

- **Whether any particular arrangement of authorities is legitimate.** §3.2 and §3.3 are the test.
  Whether a given domain, region or boundary passes it is a determination about that system, made
  under its own governance.
- **How authority, concern and scope are represented.** They must remain separately determinable
  (CA-1, GO-11, MB-7). This document does not specify the form.
