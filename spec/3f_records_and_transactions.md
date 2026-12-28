# Records & Transactions

## 1. Scope

A governed system remembers business facts, such as who applied and who was accepted. This document
specifies how it stores those facts and how one run changes them safely, even when many runs work at once.

| Question | Where to look |
|---|---|
| What does a run change, from start to finish? | §2, an example |
| What is a record, and who may change it? | §§3–4 |
| What does a run change together? | §5, one run and one transaction |
| What if two runs change the same facts at once? | §6 |
| What if an answer is lost and somebody asks again? | §7 |
| What if the run also changes something outside? | §8 |
| How does a system remove or erase a fact? | §9 |
| How does the shape of a record change? | §10 |

The Execution Model specifies how a run moves through its steps and what a store declares (§6 there).
Interaction specifies how a run starts. This document specifies what the run does to records.

This document introduces the terms **state operation**, **transaction**, **request identity**, **uncertain
outcome** and **erasure**. The Conceptual Model, the PGC Model, Part II or an earlier document of Part III
defines every other term it uses.

The keywords MUST, SHOULD and MAY follow RFC 2119.

## 2. One run, from start to finish

This example is informative.

> A person applies to join. The registration run needs three records: the applicant, a reservation of
> the email address, and a link between them.
>
> 1. The run asks the platform to create each record. Nobody else sees any of them yet.
> 2. The platform checks every rule. No other applicant holds the address.
> 3. The platform commits the three records, the outcome and the event "applicant registered" together.
> 4. The answer gets lost on its way back. The person presses the button again. The platform finds the first
>    outcome and returns it. It creates nothing new.
>
> If the third record had failed, the first two would be gone as well. Otherwise the address would stay
> reserved for nobody.

## 3. Records

A record type declares the fields of its records, what makes a record the same record, its relations and
the states it passes through (Execution Model §6.3). One subdomain owns each record type.

- **A record keeps its identity.** The identity stays the same in every state, after every change and
  wherever the system stores the record.
- **An identity locates a record. It gives no access.** A run reads a record only through a read it
  declares.
- **A record type marks its protected fields** (Evidence, Attestation & Provenance §13).

A workflow declares the record types it reads and the ones it changes. It may read across the subdomains
of its own domain. It changes records only in its own subdomain. Facts of another domain reach it as
Composition & Federation §7 says.

## 4. Who changes a record

Three parties share each change, and each one answers a different question.

| Party | Question | In the applicant example |
|---|---|---|
| **The subdomain** | What may a record hold, and which moves may it make? | A pending applicant may become accepted or rejected |
| **The atomic workflow** | Should this record make this move now? | The acceptance workflow decides to accept |
| **The platform** | Is this move allowed for this workflow, on this record? | It checks, and then stores the change |

A <a id="term-state-operation"></a>**state operation** is an operation of the platform that reads a record or changes one. **Only state
operations touch stored records.** Workflows ask for a change. Components receive values and return
values. Neither can reach the store another way.

**One atomic workflow owns each transition.** Two workflows may move a record between the same two
states, and each move is then a transition of its own, with its own owner. The state operation refuses a
transition to every workflow but its owner.

The platform chooses its set of state operations. This document names none.

## 5. One run, one transaction

A <a id="term-transaction"></a>**transaction** is a set of changes that take effect together or not at all.

**Everything one run changes is one transaction.** It holds the run's changes to records, its outcome
and its event. It stays inside one subdomain. Facts that must change together therefore belong in one
subdomain.

- Until the run commits, other runs see none of its changes.
- When a run fails or refuses, none of its changes remain. Its evidence remains.
- When a run commits, its changes survive a crash and a restart.

A process that spans two subdomains takes two runs. A failure of the second leaves the first in place.
Where the business then needs a reversal, the design declares a new action that reverses it, with an
owner and a grant.

**Declared conditions hold after every commit.** A record type may say that a value is unique. A
subdomain may state a condition over several records, such as "a wallet's balance is never negative".
The platform checks each one as part of the commit.

## 6. Many runs at once

**Committed runs in one subdomain behave as if they had taken turns.** Some order exists in which the
same runs, one after another, would have read the same facts and made the same changes.

Two reviewers open one pending application. One accepts and the other rejects. The acceptance commits
first. The rejection relied on "pending", and that is no longer true. So the system judges the rejection
again, against the accepted applicant. It refuses.

What a run relied on includes what it found missing. Two people may register one address at the same
moment, and both runs find it free. Only one may commit.

Two runs that rely on separate facts may run at once. This document leaves the method open: locks,
checks at commit or a single line of work can each give the guarantee.

## 7. Asking twice

A caller that hears nothing cannot tell whether the run committed. So a caller must be able to ask again
safely.

A <a id="term-request-identity"></a>**request identity** is the identifier of one request, by which the system recognizes a repeat. The
system ties it to the principal, the operation and the inputs. So a person may ask again from another
device, with the same request identity, and still get the first outcome.

| The caller sends | The system |
|---|---|
| the same identity and the same inputs, after a commit | returns the first outcome and changes nothing more |
| the same identity and the same inputs, when nothing has committed | judges the request again |
| the same identity with other inputs | refuses |
| an identity that is past its declared limit | refuses |

The last row matters. After the limit, the system may have forgotten the first outcome. A repeat could
then act twice.

## 8. Changes outside the system

A transaction cannot take back a sent letter or a payment. So an outside change needs rules of its own.

- **One run decides, and a later run acts.** The first run commits the decision. Its event starts the
  run that causes the outside change. A run that fails to commit has then caused nothing outside.
- **Every attempt carries the same identity.** The outside system can then recognize a repeat.
- **The system notes what it asked for before it asks.** After a crash, it can find out what happened.

Sometimes nobody can tell whether the outside change happened. The system then has three choices:

1. ask the outside system what happened;
2. try again, when a repeat is harmless;
3. end in an uncertain outcome.

An <a id="term-uncertain-outcome"></a>**uncertain outcome** is a declared outcome that says an outside change may have happened, when
the system cannot establish whether it did. It commits like any other. The record moves to a state
that says so, and a person or a later run takes it from there. The system never reports such a change
as done or as failed.

**Every outside change stays accounted for.** It reaches a committed outcome that names it, or it stays
open with a named party who answers for it.

## 9. Removing and erasing

People use one word, "delete", for four different wishes.

| Wish | What happens | Can it be undone? |
|---|---|---|
| **Remove from use** | The record leaves active use | as its lifecycle says |
| **Archive** | The record stays, with restricted access | yes, by a declared move |
| **Restore** | An archived record returns to use | yes |
| **Erase** | The system drops named fields for good | no |

Each is a declared transition, with an owner.

<a id="term-erasure"></a>**Erasure** removes the values of named fields and keeps the record's identity. A late event about that
person still finds the record, and learns that the person was forgotten. For this to work:

- the record type says which fields a workflow may erase;
- a record stays valid after it loses them;
- the workflow declares the fields it erases.

Copies may remain in indexes, backups and other systems. The run that erases a field speaks only for its
own store. The system reports erasure elsewhere only when it has evidence of it. Composition &
Federation §7.4 keeps erasable values out of events, and its §8 covers the duty to forget a person in
several domains.

## 10. When a record type changes

A record type is a declaration, so it changes only by a governed change that a new snapshot seals. The
stored records then have to fit.

- **Only a later release of the same domain changes the store's record types.** No run does, and no
  older release does.
- **Every stored record meets the new declaration, or the change is refused.** A new optional field is
  safe. A removed field, a new type for a field or a dropped state may leave stored records behind.
  Construction refuses such a change unless the release declares how each stored record moves to the new
  shape.

## 11. What this document leaves open

- **The set of state operations,** their names and how a step calls one.
- **The store:** its product, its layout and its distribution.
- **The method** that makes runs behave as if they took turns.
- **How long** a request identity lasts. A profile states the limit.
- **How long** a system keeps records. A domain's policy states that.

## 12. Normative invariants

### Who changes records

- **RC-1.** A system MUST read and change stored records only through the platform's declared state
  operations. A workflow or a component MUST NOT reach a record another way (§4).
- **RC-2.** Each transition MUST belong to exactly one atomic workflow, in the subdomain that owns the
  record type. A state operation MUST refuse a transition to a workflow that does not own it (§4).
- **RC-3.** A workflow MUST declare each record type it reads and each one it changes. The system MUST
  refuse any other access (§3).

### One transaction

- **RC-4.** A run's changes, its outcome and its event MUST commit together or not at all, and MUST stay
  inside one subdomain. A committed change MUST survive a restart (§5).
- **RC-5.** The committed runs of one subdomain MUST give the result of some order in which they ran one
  at a time. This covers every fact a run relied on, including what it found absent (§6).
- **RC-6.** Each declared uniqueness rule and each declared condition over records MUST hold after every
  commit (§5).

### Repeats and outside changes

- **RC-7.** A system MUST refuse a known request identity that arrives with other inputs, and one that is past
  its declared limit. For any other repeat after a commit, it MUST return the first committed outcome and MUST
  change nothing more. Where nothing has committed, it MUST judge the request again (§7).
- **RC-8.** When an outside change may have happened, a system MUST find out, repeat it safely or end in
  a declared uncertain outcome (§8).
- **RC-9.** Each outside change MUST reach a committed outcome that names it, or MUST stay open with a
  named party who answers for it (§8).

### Erasure and new shapes

- **RC-10.** A workflow MUST erase only fields that the record type lets it erase, and MUST declare
  them. A record MUST stay valid without them (§9).
- **RC-11.** A system MUST report an erasure only for the places where it has evidence of it (§9).
- **RC-12.** A system MUST change a stored record type only for a later release of the same domain.
  Construction MUST refuse a change that leaves a stored record outside the new declaration (§10).

## 13. Conformance

The conformance subject of this document is a **store with the runs that use it**.

It conforms when all of these hold:

- every change came through a state operation, for the workflow that owns the transition (RC-1 to RC-3);
- every run committed whole or left nothing, and its result fits some order of single runs (RC-4 to RC-6);
- a repeat changed nothing, and every outside change has an account (RC-7 to RC-9);
- erasures and new record types followed their declarations (RC-10 to RC-12).

**Quiet runs prove little.** Tests must make trouble: two runs on one record, two claims to one address,
a crash between commit and answer, and an outside system that stays silent. A system that has met none
of these has not shown the guarantee.

The Conformance Model and the Conformance Test Specification specify how a party claims and demonstrates
this.
