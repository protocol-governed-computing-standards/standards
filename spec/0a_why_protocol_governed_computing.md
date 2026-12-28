# Why Protocol-Governed Computing

*This document explains the problem that Protocol-Governed Computing (PGC) exists to solve, why the
problem lasts, and what any solution has to change. It is non-normative. Parts I to VII state the
requirements for governed systems, and the Document Set states the rules for these documents.*

## 1. Keeping software costs more than building it

Organizations spend most of their software budget on keeping systems running. Common estimates put
maintenance at 60–80% of the total. The industry treats that share as normal.

It is a warning. When a system costs more to keep than to create, look at how it was built.

Software solves two kinds of problem, and their costs lie in different places.

| | Bounded by | Main cost |
|---|---|---|
| **Computational software**: an algorithm, a transform, a kernel | Its specification | Getting it right once |
| **Business software**: rules, workflows, permissions, exceptions, obligations | Its history | Keeping its meaning intact for decades |

Business software holds policies, controls, obligations and the meaning of data. Most of that exists in
no form a machine can check. So a rewrite reproduces the computation and loses the rules. The team then
rediscovers them in production, one exception at a time.

## 2. The debt nobody can see

Real rules constrain every mature system. They live in code paths, review habits, wiki pages and the
memories of long-serving engineers. We call the cost of this **structural governance debt**. It differs
from technical debt in three ways.

- **Code measures miss it.** Test coverage, complexity metrics and static analysis look at code. The
  missing thing is a statement of what the code must uphold.
- **It grows faster than the system.** Each new component adds hidden relationships with the others.
- **Refactoring leaves it in place.** A team can rewrite every function cleanly, and the rules still
  exist nowhere as statements.

The debt shows itself as **fear of change**, and the fear is rational. Nobody can calculate the risk of
a change whose dependencies are hidden. So organizations add review boards, advisory boards and
coordination meetings. **People do the governing that the architecture should do.**

## 3. The cause is where authority sits

Skill, discipline and tools do not explain the debt. The cause is **where behavioral authority sits**:
which part of a system has the right to decide what the system does. Conventional software puts it in
two places where nobody can examine it.

**At run time, the engine holds it.** The engine evaluates conditions, chooses branches and resolves
dispatch. Sometimes it even builds the structure it is about to run.

| Difficulty | Because |
|---|---|
| Behavior stays hidden | To learn what a system does, someone must run it and watch |
| A second run may differ | Decisions depended on surroundings that no artifact records |
| Behavior cannot move | It is tangled up with the engine that produced it |

**When the system changes, nothing holds it.** Requirements go in, and a running system comes out.
Nobody systematically compares the two.

| Difficulty | Because |
|---|---|
| Design leaks into requirements | Nothing keeps the two apart |
| Reasons are lost | Documents record what people decided, and rarely why |
| Governance stays outside | It wraps the engineering, and the system itself knows nothing of it |
| Each change begins as archaeology | Nobody can see inside the thing they are changing |

This way of building was no mistake. It worked while systems were small and change moved at human speed.
**It made software possible. It did not make software governable.**

## 4. Existing remedies govern one layer each

| Remedy | Governs | Leaves open |
|---|---|---|
| CI/CD | Build and deployment | What the behavior means |
| Microservices | Boundaries and interface schemas | Behavior behind the interfaces, and rules that span services |
| Infrastructure as code | Topology and provisioning | Business rules |
| Feature flags | Which features are active | What activating them means |

Some fields, such as aviation, do govern the structure of their software. They do it from outside the
system, through formal specification, certification and sustained human discipline. Most software cannot
afford that. The open question is whether a system can carry its own governance.

## 5. AI removes the last brake

The speed of human coding used to limit how fast this debt could grow. Machines now write code faster
than people can decide what it should uphold. We call this widening gap the **generation–governance
impedance mismatch**.

This is no argument against generated software. **When code becomes cheap, knowing what the system means
becomes the scarce resource.**

## 6. The move

If the difficulties come from where authority sits, the remedy is to move it. PGC makes one move, and
the rest of this family follows from it:

> **Behavioral authority leaves the code and the engine. It moves into explicit declarations that a
> machine checks before anything runs. A governed process then controls how those declarations change.**

An organization that completes the move can:

1. state its business intent and its rules in a form a machine can check;
2. build a system from those statements, and show that it matches them;
3. run the system with no behavior from anywhere undeclared;
4. ask the system what it contains and what it decided;
5. show someone who was not there that the system kept to its rules; and
6. replace the implementation and keep the meaning.

The last item is the purpose of the others. This document makes no claim that any system has achieved
them all. It claims that the problem is real, expensive and structural.

## 7. Where it fits

PGC suits software that is large, long-lived and full of rules, where mistakes carry regulatory or
operational consequences. Financial, clinical, industrial, governmental and supply-chain systems are
examples.

**It does not target** numerical algorithms, scientific computing, signal processing, utility libraries
or performance-critical inner loops. Those are bounded problems. Governance around them adds cost and
returns nothing.

## 8. Where the argument is made in full

- **The prevailing model and structural governance debt**: *Protocol-Governed Systems*, Chapter 1, "Why
  Software Breaks at Scale."
- **Authority held by the engine**: Ganti, B. *Protocol-Governed Computing: An Architecture for
  Deterministic Declarative Execution.* <https://doi.org/10.5281/zenodo.21879516>
- **Authority lost at the specification**: Ganti, B. *Protocol-Governed Computing: An Architecture for
  Closed-Loop Governed Transformation.* <https://doi.org/10.5281/zenodo.21879948>
- **What a functioning platform requires**: Ganti, B. *Protocol-Governed Computing: Realizing the
  Normative Platform and Its Governed Transformation.* <https://doi.org/10.5281/zenodo.21880155>

*A Gentle Introduction* comes next. It shows the move at work in one small shop.
