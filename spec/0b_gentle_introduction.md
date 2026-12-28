# A Gentle Introduction

*This document tells one story, so that a new reader can picture a governed system before reading the
specification. It is non-normative. It defines no term and states no requirement: Part I defines the
words, and Parts I to VII state what must hold.*

A small online shop sells single units. A customer orders one, and the order waits an hour for payment.
The warehouse picks a paid order, and the shop ships it. An unpaid order expires, and its unit goes back
on the shelf. The story follows this shop from an idea to its first change.

![PGC at a glance: from declared meaning to governed behavior](0b_gentle_introduction.svg)

## 1. The owner decides, and writes it down

In most software, the shop's rules would end up inside its code. Here, people first write them as
**declarations**, which a machine can check and a person can read.

The declarations answer three different questions.

| Question | In the shop | We call it |
|---|---|---|
| What must hold? | A unit has at most one live order | Policy |
| What does the shop do? | Placing an order creates it and holds its unit | Behavior |
| Who and what make it real? | A customer is someone who opened a link sent to their address. A tested component sends the mail | Binding |

The behavior is a set of small decisions. *Place an order* is one. *Cancel* and *expire* are two more.
Both end in "cancelled", but a customer makes one and the clock starts the other. So each is a decision
of its own, with one owner.

The shop's owner cannot invent every rule. The shop runs on a platform, and the platform has rules too.
A chosen **profile** names them. The shop can be stricter than its platform, and never looser. Nor can
the shop write the profile that judges it. Otherwise, it would be marking its own exam.

## 2. A machine judges it, and seals it

Next, **construction** examines the declarations. Does every name lead somewhere? Does every order have
a way out of every waiting state? Does each decision stay within policy? Construction only judges. When
something is missing, it says so, and a person decides. It never fills the gap with a guess.

When everything holds, construction seals the result as a **snapshot**. The snapshot's name comes from
its content, so changing one letter gives a different snapshot. Nobody can quietly edit it.

The seal divides the shop's life in two. Before it, people settle what may happen. After it, a
**runtime** applies what they settled. The runtime knows nothing about shops. It could run a clinic just
as well, from the clinic's snapshot.

A person still has to accept the snapshot. A machine can show that the rules are complete and agree with
one another. Only people can say that they are the right rules.

## 3. A customer places an order

A customer asks for the last blue lamp. The runtime takes the request in order.

1. **Who is asking?** The customer opened a link sent to their address, so the platform knows them.
2. **May they ask?** A declared **grant** lets customers place orders. Knowing who someone is would not
   be enough.
3. **Does every rule hold?** The lamp has no live order.
4. **Is it still true?** Another customer may have ordered the same lamp a moment ago. So the runtime
   checks again as it commits.
5. **Commit everything, or nothing.** The order, the hold on the lamp and the announcement "order
   placed" take effect together.

The announcement is an **event**. The shop does not say who should listen. A separate mail domain chose
to listen, and it sends the customer a notice. That is the mail domain's own decision, under its own
rules.

No program waits for the payment. The order itself waits, in the state "ordered". If an hour passes, the
clock starts *expire*.

## 4. Two ways to hear "no"

A governed system refuses rather than guesses, and it says which of two things happened.

| | What happened | Who can fix it |
|---|---|---|
| **A rule said no** | Someone else already ordered the lamp. The shop checked its rules, and one forbids this order | The customer, by asking for something else |
| **Nobody could tell which rules apply** | The shop could not establish what governs this request, so it checked nothing | Whoever writes the declarations, by supplying what is missing |

Many systems report both as "something went wrong". The difference tells people where to look.

Silence is never a yes. When the declarations give no answer, the answer is no.

## 5. The world misbehaves

**A customer presses the button twice.** The second press repeats the same request, so it finds the
first answer. The shop still holds one order.

**The payment arrives just after the order expired.** The designers had to answer this before the seal:
for each state an order can be in, what happens to a late payment? Construction refuses a design that
leaves one unanswered.

**The mail server goes silent.** Did the notice go out? Nobody can take back a sent mail, and a blind
retry might send it twice. So the mail domain finds out, or repeats only when that is safe. Otherwise it
records "uncertain", and a named person answers for it.

## 6. A stranger checks the shop

Later, an auditor asks why the shop refused an order. The shop kept **evidence** of every decision,
refusals included: what someone asked, which rules applied, and what followed.

The auditor can check the decision without trusting the shop. If the shop established which rules
applied, the auditor works through those rules again. If it could not, the auditor checks what was
missing, why the shop could not establish it and whether the order left the shop's records unchanged.

Two limits keep evidence honest.

- **It records decisions and never makes them.** The shop does not look at old evidence to decide a new
  order.
- **It claims only what it can show.** A receipt shows that the mail server took the notice. It cannot
  show that the customer read it, so nobody claims that.

The auditor sees only what the auditor may see. Asking a question is governed too. **Inspection** reads
the shop and its evidence, and it never starts anything.

## 7. The shop changes its mind

The owner now wants customers to have two hours to pay. In most systems, someone would change a number
in the code.

Here, the owner proposes a change to the declarations. Construction judges the change and seals a second
snapshot, which names the first as its predecessor. The first stays as it was, so the auditor can still
check last month's orders under last month's rules.

The rules for changing the shop are declarations as well. So the shop governs its own change the way it
governs an order: someone with the standing to ask proposes, the rules decide, and evidence remains.

## 8. The shop joins others

The shop, the mail domain and a wallet domain work together, and each keeps its own rules and records.
They form a **federation**. Its manifest names one sealed release of each member and lists what may pass
between them.

Membership gives nobody power over the others. The wallet cannot reach into the shop's orders. It can
ask, and the shop decides. A member owes the others only the duties it accepted.

## 9. The question to keep asking

Readers often ask first which component does something. The specification avoids that question on
purpose, because each realization chooses its own components. Ask this instead:

> **Where does this decision live, when is it made, what declaration authorizes it, and what evidence
> lets someone else check it?**

| To see this part of the story exactly | Read |
|---|---|
| The words themselves | *Conceptual Model & Terminology* |
| The whole model, with its five layers | *PGC Model* |
| §1, who decides, and the profile from outside | *Governance Closure & Authority*, *Normative Platform Profile* |
| §2, judging and sealing | *Governed Construction*, *Snapshot* |
| §3, a request and its commit | *Interaction*, *Records & Transactions* |
| §4, the two refusals | *Enforcement & Refusal* |
| §5, repeats, late arrivals and uncertain effects | *Records & Transactions*, *Interaction* |
| §6, evidence and questions | *Evidence, Attestation & Provenance*, *Governed Inspection* |
| §7, change | *Governed Transformation*, *Supersession* |
| §8, working together | *Composition & Federation* |
