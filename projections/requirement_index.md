# PGC Normative Requirement Index

Derived from the documents of the family by `tools/requirement_index.py`, governed by
`requirement_projection_contract.md`. It is an index of requirement identities, not a
statement of the obligations themselves: it carries each requirement's text and the
references that text states, and never the sections those references reach.

**Authority.** None. Where this projection and the documents disagree, the documents govern
(`0z` §5.2, PJ-7).

472 requirements · 29 documents · 447 bullet · 25 heading

## 1a — Conceptual Model & Terminology

- **CM-1** (§13) A document of this family MUST use the terms defined here with the meanings defined here (§12). — *sections: §12*
- **CM-2** (§13) A document MUST NOT redefine a term defined here. Where it needs more, it MUST refine the inherited concept and state what it is refining (§12). — *sections: §12*
- **CM-3** (§13) A document introducing a term not defined here MUST define it. It MUST NOT define the term so that it overlaps a term defined here (§12). — *sections: §12*
- **CM-4** (§13) Every document that relies on a distinction drawn in §4–§11 as *distinguish from* MUST preserve it (§12). — *sections: §11, §12, §4*
- **CM-5** (§13) A profile MUST NOT alter the meaning of any term defined here (§12). — *sections: §12*
- **CM-6** (§13) A document MUST relate the concepts as §3 relates them. It MUST introduce no relation §3 does not provide, and MUST NOT draw an inference between relations that §3.2 forbids (§3, §14). — *sections: §14, §3, §3.2*
- **CM-7** (§13) A change that adds, removes or alters a definition here MUST be a revision of this document. Whoever makes that revision MUST re-examine every document that used the affected term (§12). — *sections: §12*
- **CM-8** (§13) The document whose subject matter principally establishes a term MUST define it. A document MUST NOT assign ownership of a term by the order in which documents appear (§12). — *sections: §12*

## 1b — PGC Model

- **SM-1** (§16) Every change to governed state MUST be a governed transition (§4). — *sections: §4*
- **SM-2** (§16) A determination MUST complete before the transition it governs occurs.
- **SM-3** (§16) Where a closure is established, a realization MUST reach each determination over the complete rule set the closure supplies. A partial evaluation MUST NOT yield a determination.
- **SM-4** (§16) Where a closure cannot be established, the determination MUST be `refuse` (§7.1). — *sections: §7.1*
- **SM-5** (§16) Consequences MUST compose by dominance, and no rule may admit what another refuses (§6). — *sections: §6*
- **SM-5a** (§16) Where several applicable rules constrain, their constraints MUST compose by conjunction. A proposal satisfies the composed constraint only where it satisfies every constituent constraint (§6). — *sections: §6*
- **SM-6** (§16) A predicate's evaluation MUST NOT alter governed state.
- **SM-7** (§16) A refused proposal MUST NOT partly proceed (§9). — *sections: §9*
- **SM-7a** (§16) An admitted transition MUST NOT come to rest having applied part of what its determination permits. Where a realization can apply a transition partly, it MUST determine what state results (§8.2). — *sections: §8.2*
- **SM-7b** (§16) A realization MUST establish the closure for the state the transition applies to (§8.1). — *sections: §8.1*
- **SM-8** (§16) Every determination MUST produce evidence adequate by §13. — *sections: §13*
- **SM-9** (§16) Transformation of the declarations MUST itself be a governed transition (§10). — *sections: §10*
- **SM-10** (§16) The same `(S, π, C)` MUST yield the same determination. The same determination applied to the same governed state MUST permit the same resulting state (§12). — *sections: §12*
- **SM-11** (§16) A realization MUST determine a genesis transition reflexively, against the closure its proposal declares. It MUST also satisfy the profile it claims, and it MUST NOT be exempt from §8 (§11). — *sections: §11, §8*
- **SM-12** (§16) A conformance check MUST re-evaluate the closure and rules recorded in evidence. For a closure failure, it MUST re-examine the recorded basis of that failure instead. It MUST NOT rediscover a closure from a live system or current environment (§14). — *sections: §14*
- **SM-13** (§16) Every proposal MUST name its principal. A realization MUST admit a proposal only where its closure gives that principal standing. Otherwise the determination MUST be `refuse` (§6, §7.1). — *sections: §6, §7.1*
- **SM-14** (§16) A specification MUST satisfy every rule that applies to it from this family, from its profile and from its domain. A later source MUST NOT permit what an earlier one rules out (§2.2). — *sections: §2.2*
- **SM-15** (§16) A domain MUST leave each declaration of its platform as the platform declared it (§2.2). — *sections: §2.2*
- **SM-16** (§16) A check of a specification MUST end, and MUST depend only on the specification and on fixed, declared inputs (§2.3). — *sections: §2.3*
- **SM-17** (§16) For each rule about runs, a specification MUST declare how the system enforces the rule. It MUST also declare what that enforcement rests on (§2.3). — *sections: §2.3*
- **SM-18** (§16) Each binding MUST state which name it ties, which real thing it ties the name to, and its basis. A realization MUST take each fact from the binding that supplies it (§2.5). — *sections: §2.5*
- **SM-19** (§16) Within a domain, each specified business capability MUST belong to exactly one atomic workflow, and each atomic workflow MUST carry exactly one (§2.9). — *sections: §2.9*
- **SM-20** (§16) A specification MUST include every capability its policy requires, and only capabilities its policy permits. The policy of an inner part MUST permit only what the policy of the part around it permits (§2.8). A check of any of these MUST compare capabilities by their declared identity, and MUST NOT compare their descriptions (§2.9). — *sections: §2.8, §2.9*
- **SM-21** (§16) Each atomic workflow and each record type MUST belong to exactly one subdomain. Only an atomic workflow may decide a business change. An interaction MUST belong to the workflow that receives it, and MUST NOT choose a change (§2.7). — *sections: §2.7*

## 1c — Architectural Invariants

- **AI-1** (§4) Behavior originates in declaration
- **AI-2** (§4) No ambient authority
- **AI-3** (§4) The activities do not trade places
- **AI-18** (§4) Standing is declared, never reached
- **AI-19** (§4) Policy encloses behavior
- **AI-20** (§4) Authority only narrows on the way down
- **AI-21** (§4) Each binding supplies its own fact
- **AI-4** (§5) Determination precedes effect
- **AI-5** (§5) Resolution completes before what depends on it
- **AI-6** (§5) Absence is not permission
- **AI-7** (§5) Refusal dominates
- **AI-8** (§5) Refusal leaves no residue
- **AI-25** (§5) An admitted change lands whole, on the state the system judged
- **AI-9** (§5) Identity is derived, sealing is real
- **AI-22** (§5) Every decision has one owner
- **AI-23** (§5) Only an atomic workflow decides a business change
- **AI-10** (§6) Execution consumes a verified sealed representation
- **AI-11** (§6) Structure is complete before execution
- **AI-24** (§6) Every rule about runs has a declared enforcement
- **AI-12** (§6) Nothing enters by discovery
- **AI-13** (§6) Effects occur only through declared surfaces
- **AI-14** (§7) Every determination is evidenced
- **AI-15** (§7) Evidence is output only
- **AI-16** (§7) Evidence is checkable without its producer
- **AI-17** (§8) Change occurs only by governed transformation

## 2a — Governance Standard

- **GS-1** (§9) A governance arrangement MUST declare the governing relation. It MUST NOT establish the relation by containment, ordering, naming, defaulting, or proximity (§3.1). — *sections: §3.1*
- **GS-2** (§9) A conforming governance arrangement MUST establish the governing relation from both the governing-element and governed-subject perspectives. It MUST refuse where the two assertions disagree (§3.2). — *sections: §3.2*
- **GS-3** (§9) Governance MUST be positive. A governed system MUST NOT admit what nothing authorizes. It MUST NOT need a prohibition to make an unauthorized thing unavailable (§4.1). — *sections: §4.1*
- **GS-4** (§9) A governance arrangement MUST NOT collapse authorization and prohibition into one. Authorization governs existence. Prohibition governs occurrence (§4.2). — *sections: §4.2*
- **GS-5** (§9) A governing element MUST be an artifact that a system admits, identifies and supersedes as it does any other artifact (§5). — *sections: §5*
- **GS-6** (§9) Every governing element MUST itself be a governed subject. No element may be exempt from the governance it participates in (§6). — *sections: §6*
- **GS-7** (§9) Change to a governing element MUST be a governed transition (§6, SM-9). — *requirements: SM-9; sections: §6*
- **GS-8** (§9) A system MUST compose the applicable elements by dominance, and the composition MUST be order-independent (§7). — *sections: §7*
- **GS-9** (§9) An element's semantic category MUST NOT establish, extend, or limit what it governs (§8). — *sections: §8*

## 2b — Governance Semantic Ontology

- **GO-1** (§11) Every element MUST have exactly one primary semantic category (§3). — *sections: §3*
- **GO-2** (§11) Every semantic element MUST have exactly one provenance — authored, derived, or produced — describing how that element came into existence. Later representations or materializations MUST NOT change it (§6). — *sections: §6*
- **GO-3** (§11) A kind MUST declare its semantic category and any provenance constraint its kind contract imposes. A system MUST establish an element's provenance explicitly, and MUST infer neither category nor provenance from an artifact's name, location, or content (§8). — *sections: §8*
- **GO-4** (§11) A secondary relationship MUST NOT alter, extend, or make ambiguous an element's primary category (§5). — *sections: §5*
- **GO-5** (§11) No element's declarations may violate its category contract (§4). — *sections: §4*
- **GO-6** (§11) An evidential element MUST NOT be referenced as a source of authority (§4.1). — *sections: §4.1*
- **GO-7** (§11) A participatory element MUST NOT carry behavior, and its identity MUST NOT constitute authority (§4.1). — *sections: §4.1*
- **GO-8** (§11) An operational element MUST NOT be a source of authority (§4.1). — *sections: §4.1*
- **GO-9** (§11) Derived and produced elements MUST NOT be sources of governance authority. They MUST carry provenance identifying their source or producing operation (§6). — *sections: §6*
- **GO-10** (§11) A semantic category MUST NOT establish, extend, or limit what an element governs (§1, §7.2). — *sections: §1, §7.2*
- **GO-11** (§11) Authority, concern, federation, and namespace MUST NOT be encoded in a single identifier (§7.2). — *sections: §7.2*
- **GO-12** (§11) Admitting a new kind MUST NOT require an ontology revision (§9). — *sections: §9*
- **GO-13** (§11) A binding element MUST stay within what policy permits, and MUST NOT add to or change the meaning of the name it ties (§4.1). — *sections: §4.1*
- **GO-14** (§11) An authored element MUST belong to the one track that admits its category (§3.2). — *sections: §3.2*

## 2c — Machine Block

- **MB-1** (§15) An artifact MUST have exactly one bounded declaration surface. A realization MUST take everything the artifact declares from that surface, and MUST NOT take any of it from elsewhere (§2). — *sections: §2*
- **MB-2** (§15) A machine block's meaning MUST NOT depend on its location, its surroundings, or its serialized form (§2, §3). — *sections: §2, §3*
- **MB-3** (§15) A realization MUST define equality and identity over the semantic object. It MUST compute integrity over a canonical form of the semantic object (§3). — *sections: §3*
- **MB-4** (§15) Every declaration element MUST have exactly one semantic owner (§5). — *sections: §5*
- **MB-5** (§15) The universal envelope MUST be closed, and a kind MUST NOT redefine or extend it (§6). — *sections: §6*
- **MB-6** (§15) Identity MUST be declared and MUST be authoritative over position. A realization MUST NOT derive identity from a name or location (§6.1). — *sections: §6.1*
- **MB-7** (§15) Identity, authority, and concern MUST remain separately expressible at the declaration surface. Their representation MUST NOT collapse these distinctions (§6.1, GO-11). — *requirements: GO-11; sections: §6.1*
- **MB-8** (§15) Every block MUST declare exactly one artifact kind, and a realization MUST NOT infer the kind (§7). — *sections: §7*
- **MB-9** (§15) A realization MUST refuse an unregistered kind (§7). — *sections: §7*
- **MB-10** (§15) A kind MUST declare whether its ordinary use requires a governance assertion. A realization MUST permit omission only where the applicable semantic model authorizes it. Omission MUST NOT constitute exemption from governance (§8). — *sections: §8*
- **MB-11** (§15) Every surface MUST be closed. No surface may admit undeclared elements (§11). — *sections: §11*
- **MB-12** (§15) Every normative declaration element MUST carry a semantic role and a construction disposition (§12). — *sections: §12*
- **MB-13** (§15) Every semantic element of a sealed representation MUST have a declared provenance to at least one of: a declared machine block, a governing artifact, a declared construction transformation, or a required integrity mechanism (§13). — *sections: §13*
- **MB-14** (§15) Admitting a kind MUST NOT require amending this document (§14). — *sections: §14*
- **MB-15** (§15) An element MUST carry a kind if and only if it is admitted as an artifact in its own right. A declaration element of an artifact MUST NOT carry one (§7.1). — *sections: §7.1*
- **MB-16** (§15) A kind contract MUST declare the type of each value and the target kind of each reference. A realization MUST refuse a value or a reference of another type (§12.1). — *sections: §12.1*
- **MB-17** (§15) A kind contract MUST declare how many targets each relation takes, and its inverse where the far end must know of it. A realization MUST refuse a relation that breaks its declared shape (§12.1). — *sections: §12.1*
- **MB-18** (§15) Where several kinds make up one whole, the language MUST declare the whole's members and the count of each. A realization MUST refuse a whole that differs (§12.1). — *sections: §12.1*
- **MB-19** (§15) A term that a domain declares MUST have one meaning within its subdomain (§12.1). — *sections: §12.1*

## 2d — Kind Vocabulary

- **KV-1** (§10) A governed system MUST operate under a declared kind vocabulary, and MUST name it (§9). — *sections: §9*
- **KV-2** (§10) A kind vocabulary MUST be closed within its revision. A realization MUST refuse an unrecognized kind (§5). — *sections: §5*
- **KV-3** (§10) A kind's vocabulary MUST admit it. A registry, a contract, or a mechanism MUST NOT constitute a kind (§3). — *sections: §3*
- **KV-4** (§10) A machine block MUST carry exactly one authoritative discriminator, whose value is the self-describing canonical kind name (§4). — *sections: §4*
- **KV-5** (§10) A kind MUST NOT be derived from a prefix, a naming convention, a location, or any other positional signal (§4). — *sections: §4*
- **KV-6** (§10) A vocabulary revision MUST be a governed transition, and MUST NOT require amending this document, the Machine Block Standard, or the Governance Semantic Ontology (§6). — *sections: §6*
- **KV-7** (§10) A system MUST normalize an accepted alias to the canonical kind before it treats the artifact as conformant. It MUST NOT carry or emit the alias as the authoritative classification (§7). — *sections: §7*
- **KV-8** (§10) A realization MUST determine whether an artifact's semantics changed by comparing its canonical forms in the two snapshots. A representation change leaves the canonical form, and so the semantics, unchanged (§8, MB-3). — *requirements: MB-3; sections: §8*
- **KV-9** (§10) This family MUST require no particular kind of a governed system (§9). — *sections: §9*
- **KV-10** (§10) A declared vocabulary MUST state, for each kind it admits, whether that kind's ordinary admission requires a governance assertion (§5.1, MB-10). — *requirements: MB-10; sections: §5.1*
- **KV-11** (§10) A declared vocabulary MUST state, for each kind it admits, its level, its road and its category, and its track where people author its artifacts (§3.1). — *sections: §3.1*

## 2e — Governance Closure & Authority

- **CA-1** (§11) Authority, ownership, scope, concern, standing, admission, inheritance, and import MUST be separately determinable. A system MUST infer none of them from another (§2). — *sections: §2*
- **CA-2** (§11) An authority MUST exist by a declared constituting act. Need, precedence, containment, naming, or classification MUST NOT constitute it (§3.1). — *sections: §3.1*
- **CA-3** (§11) A purported authority MUST answer all five questions of §3.2 from declared artifacts alone, or a system MUST NOT admit it as an authority. — *sections: §3.2*
- **CA-4** (§11) The authority constituting and exercising a jurisdiction MUST be distinguishable from the authority whose subjects it governs (§3.3). — *sections: §3.3*
- **CA-5** (§11) A delegation MUST be declared, MUST NOT exceed its source, and MUST NOT transfer answerability (§3.4). — *sections: §3.4*
- **CA-6** (§11) A concern classification MUST NOT constitute an authority or a jurisdiction (§5). — *sections: §5*
- **CA-7** (§11) A governing element MUST declare its scope as a set of subjects. It MUST NOT represent scope by the absence of a boundary, or by an unbounded assertion of everything (§5.1). — *sections: §5.1*
- **CA-8** (§11) A system MUST declare inheritance. Containment MUST NOT carry governance of itself (§7). — *sections: §7*
- **CA-9** (§11) The receiving closure MUST declare each import, and its imports MUST be enumerable. An import MUST NOT extend the imported element's authority (§8). — *sections: §8*
- **CA-10** (§11) A system MUST fully establish a closure before any determination over its subject. The closure MUST be enumerable before evaluation begins (§10.1, §10.3). — *sections: §10.1, §10.3*
- **CA-11** (§11) No governing element may apply to a subject without having been established in that subject's closure (§10.3). — *sections: §10.3*
- **CA-12** (§11) Where a system cannot establish a closure, the determination MUST be `refuse`. That determination MUST be distinguishable from a rule refusal (§10.4). — *sections: §10.4*
- **CA-13** (§11) A governing element MUST give standing only within its authority's jurisdiction, and only to a stated set of principals. A system MUST NOT widen a principal's standing by composition (§3.6). — *sections: §3.6*
- **CA-14** (§11) An authority MUST name, by declaration, the role that accepts for it. A system MUST refuse a governing element that lacks the acceptance of the authority it claims (§3.7). — *sections: §3.7*
- **CA-15** (§11) A role holding MUST begin and end by a declared act that leaves evidence. Where policy keeps two roles apart, a system MUST refuse to let one principal hold both (§3.8). — *sections: §3.8*
- **CA-16** (§11) Policy MUST state whether a principal may act on a record about themselves or a person they represent, and which acts on one record need two principals. A system MUST refuse what policy rules out (§3.8). — *sections: §3.8*
- **CA-17** (§11) Where policy ties a use to consent, a system MUST let the use proceed only while that consent holds, or under an exception that policy names. A system MUST treat missing, withdrawn or out-of-date consent as no consent (§3.9). — *sections: §3.9*
- **CA-18** (§11) A domain's owner MUST change only by a declared act that leaves evidence. The new owner MUST sign it, together with the steward of a composition the domain belongs to. For a domain in no composition, the authority that constituted the domain MUST sign in the steward's place. An outgoing owner who can act MUST sign it too. Where the outgoing owner cannot act, the act MUST state why (§3.7). — *sections: §3.7*

## 2f — Enforcement & Refusal

- **EN-1** (§10) A system MUST render each obligation as at least one assertion that can refuse its violation. An obligation without such coverage MUST be a finding (§4.1). — *sections: §4.1*
- **EN-2** (§10) An assertion MUST identify the obligation it enforces (§3.1). — *sections: §3.1*
- **EN-3** (§10) An assertion MUST NOT impose a normative consequence beyond its obligation, and MUST NOT be a source of authority (§3.1). — *sections: §3.1*
- **EN-4** (§10) Where an assertion and its obligation differ, the obligation MUST govern (§3.2). — *sections: §3.2*
- **EN-5** (§10) An assertion whose predicate has no admissible input yielding `refuse` MUST be a finding (§4.2). — *sections: §4.2*
- **EN-6** (§10) An obligation MUST be evaluated at every determination whose closure supplies it (§5). — *sections: §5*
- **EN-7** (§10) Enforcement MUST complete before the effect it governs (§5, AI-4). — *requirements: AI-4; sections: §5*
- **EN-8** (§10) A refusal MUST establish what was proposed, what refused it, under what closure and authority, and that nothing proceeded. For a closure failure, it MUST establish the missing prerequisite and the basis for finding it missing, in place of the obligation and the closure (§6.1). — *sections: §6.1*
- **EN-9** (§10) Rule refusal and closure failure MUST be distinguishable in the determination and in its evidence (§6.2, CA-12). — *requirements: CA-12; sections: §6.2*
- **EN-10** (§10) A refused proposal MUST NOT partly proceed. A realization MUST NOT provide a mechanism for setting aside a refusal (§6.3). — *sections: §6.3*
- **EN-11** (§10) An obligation whose violation produces only a report MUST NOT be declared as governance (§6.3). — *sections: §6.3*
- **EN-12** (§10) Refusals MUST be evidenced as fully as admissions (§8). — *sections: §8*
- **EN-13** (§10) Evidence MUST NOT be an input to a determination (§8, AI-15). — *requirements: AI-15; sections: §8*
- **EN-14** (§10) A determination MUST NOT be reported as a refusal unless it establishes what §6.1 requires. A system MUST NOT deliver a refusal as a value that it then acts on (§6.1). — *sections: §6.1*
- **EN-15** (§10) The evaluation of an assertion MUST end within a declared bound, and MUST read only the governed state, the proposal and fixed, declared inputs. A system MUST refuse where an evaluation reaches its bound (§3.3). — *sections: §3.3*
- **EN-16** (§10) Each obligation MUST have one accountable source. A system MUST record each check of the obligation, the activity that runs it, what the check assumes and any part that no check covers (§4.3). — *sections: §4.3*
- **EN-17** (§10) Where a workflow declares a step that checks rules, the closure MUST supply at least one rule for that step (§4.1). — *sections: §4.1*

## 2g — Composition & Federation

- **CO-1** (§12) A system MUST join domains only through a manifest that it admits and seals (§4, §5). — *sections: §4, §5*
- **CO-2** (§12) Each manifest version MUST pin exactly one sealed release of each member, by identity (§5). — *sections: §5*
- **CO-3** (§12) Each manifest version after the first MUST name the version it replaces. The first version MUST name the baseline that construction judges it against (§5). — *sections: §5*
- **CO-4** (§12) Construction MUST refuse a manifest that lists a member whose own sealed profile lacks acceptance of the composition (§6). — *sections: §6*
- **CO-5** (§12) A system MUST treat a composition as a federation only where its members answer to two or more distinct authorities, and each of those authorities accepts it (§4). — *sections: §4*
- **CO-6** (§12) A manifest MUST NOT change a member's declarations, and MUST NOT hold authority over a member's own subjects (§5). — *sections: §5*
- **CO-7** (§12) A member MUST reach another only by a published event, a service request or a reply that the manifest lists (§7). A listed service request covers its reply. — *sections: §7*
- **CO-8** (§12) The receiving member's own governance MUST authorize whatever a crossing starts. The manifest's permission MUST NOT stand in for it (§7.1). — *sections: §7.1*
- **CO-9** (§12) A domain MUST declare each event that other members may depend on as published, with the values it carries. For an event crossing, a receiver MUST depend only on the published event and the values it declares (§7.2). — *sections: §7.2*
- **CO-10** (§12) An event MUST NOT carry a value that a declared change can erase. A member that receives such a value in a reply MUST use it only within the run that asked, and MUST NOT keep it (§7.4). — *sections: §7.4*
- **CO-11** (§12) A local copy MUST name its source and state its limit of age. A decision MUST NOT rest on a copy past that limit (§7.5). — *sections: §7.5*
- **CO-12** (§12) A duty MUST state its subject, action, bound members, start, time, exceptions and answerable party. It MUST state a recipient where its action tells someone something (§8.1). — *sections: §8.1*
- **CO-13** (§12) Construction MUST refuse a manifest whose duties conflict, and a member's release whose own rules and accepted duties conflict. Where a check cannot tell, a person with the authority MUST decide, and the system MUST record the decision and its reason (§8.2). — *sections: §8.2*
- **CO-14** (§12) Each bound member MUST report the outcome it owes in time. A duty without that report MUST stay open, and its answerable party MUST answer for it (§8.3). — *sections: §8.3*
- **CO-15** (§12) Construction MUST refuse a manifest version that closes a member's place while any of the five questions of §9 lacks an answer. — *sections: §9*

## 3a — Execution Model

- **EX-1** (§15) Execution MUST NOT originate behavior. Every step MUST realize behavior the sealed representation already determined (§3). — *sections: §3*
- **EX-2** (§15) Traversal MUST advance only on declared outcomes, according to routing resolvable from the sealed representation alone (§3.2, §4.1). — *sections: §3.2, §4.1*
- **EX-3** (§15) An executing agent MUST NOT compute routing from payload, environment, accumulated state, or caller identity (§3.2). — *sections: §3.2*
- **EX-4** (§15) An executing agent MUST NOT add to, remove from, or reroute the structure it traverses during a run (§3.2). — *sections: §3.2*
- **EX-5** (§15) An executing agent MUST NOT route on a result that a contract does not declare as an outcome, admit it into the governed transition, or record it as an outcome. Such a result MUST produce refusal. An outcome for which no routing is declared MUST produce refusal (§4.1, §4.3). — *sections: §4.1, §4.3*
- **EX-6** (§15) Failure paths MUST be declared outcomes with declared routing. A realization MUST NOT provide an undeclared recovery, retry, fallback or degraded path (§4.2). — *sections: §4.2*
- **EX-7** (§15) An executing agent MUST resolve a step's inputs from declared references. It MUST NOT search for or infer them (§5). — *sections: §5*
- **EX-8** (§15) Every change to governed state MUST be a transition the declarations determined, including its target and its permitting conditions (§6.1). — *sections: §6.1*
- **EX-9** (§15) A system MUST write a governed store only through its owner's declarations (§6.2). — *sections: §6.2*
- **EX-10** (§15) The set of effects a system can produce MUST be closed and declared. A realization MUST NOT provide an implicit effect path (§7). — *sections: §7*
- **EX-11** (§15) An event MUST NOT by itself trigger execution. A run MAY begin on an event only along a start path its receiver declares, under a grant the receiver's governance admits. The determination to start MUST rest on that path, that grant and the current governed state (§8). — *sections: §8*
- **EX-12** (§15) A step's result MUST conform to its governing contract's declared surface (§9). — *sections: §9*
- **EX-13** (§15) Traversal MUST NOT observe how an interaction arrived (§10). — *sections: §10*
- **EX-14** (§15) Where the declarations do not answer, execution MUST refuse, and MUST NOT default, improvise, or degrade (§11). — *sections: §11*
- **EX-15** (§15) An execution MUST produce enough evidence for the path taken to be independently checked against the sealed representation (§12). — *sections: §12*
- **EX-16** (§15) A system MUST NOT treat an outcome as a governance refusal, whatever its name. It MUST NOT report a refusal as a routable outcome (§4.4, EN-8). — *requirements: EN-8; sections: §4.4*
- **EX-17** (§15) A captured input, and the outcome of the non-deterministic component that produced it, MUST NOT select a route. They MAY influence routing only through the declared outcome of a deterministic step that evaluates the captured input (§4.5). — *sections: §4.5*
- **EX-18** (§15) At every level of a declared composition, an outcome for which no continuation is declared MUST produce refusal. Execution MUST NOT proceed past it, and MUST NOT treat a missing continuation as a default (§4.3, §9). — *sections: §4.3, §9*
- **EX-19** (§15) A governed store MUST declare each kind of entity it holds, with a closed set of typed fields and the fields that identify an entity. Every transition MUST leave those identifying fields unchanged (§6.3). — *sections: §6.3*
- **EX-20** (§15) Each relation between stored entities MUST name the two declared kinds of entity it joins and state its cardinality (§6.3). — *sections: §6.3*
- **EX-21** (§15) Where a store declares a lifecycle, every declared state MUST be reachable from an initial state, and every state that is not final MUST have a declared transition out of it (§6.3). — *sections: §6.3*
- **EX-22** (§15) Each step MUST resolve to exactly one operation, in a form of call that the profile admits (§3.3). — *sections: §3.3*
- **EX-23** (§15) A workflow MUST take only inputs that serve its decision, its changes or its computations. An optional input MUST state its value when empty (§3.4). — *sections: §3.4*
- **EX-24** (§15) A workflow that changes an existing record MUST name that record in an input (§3.4). — *sections: §3.4*

## 3b — Snapshot

- **SN-1** (§14) A snapshot MUST be immutable from the moment of sealing. Any change MUST produce a different snapshot (§3). — *sections: §3*
- **SN-2** (§14) A realization MUST derive a snapshot's identity from its content. The identity MUST cover every constituent, and the realization MUST NOT assign it (§4). — *sections: §4*
- **SN-3** (§14) Two snapshots bearing the same identity MUST have identical content (§4). — *sections: §4*
- **SN-4** (§14) A snapshot MUST have execution closure: it MUST hold all the governed behavior and every declared dependency its execution needs. A run's declared inputs and the physical substrate lie outside this requirement (§5). — *sections: §5*
- **SN-5** (§14) A snapshot MUST carry a self-description enumerating its constituents, their integrity, its provenance, and the profile it claims (§6). — *sections: §6*
- **SN-6** (§14) The self-description MUST be a constituent and MUST be covered by the snapshot's identity (§6). — *sections: §6*
- **SN-7** (§14) The claimed profile MUST NOT be authored by the snapshot that claims it (§6, §11). — *sections: §11, §6*
- **SN-8** (§14) A snapshot MUST be verified for integrity, identity, totality, and claimed profile before anything executes against it (§7). — *sections: §7*
- **SN-9** (§14) A snapshot that fails any acceptance check MUST be refused whole. Partial acceptance MUST NOT occur (§7). — *sections: §7*
- **SN-10** (§14) Execution MUST NOT acquire behavior from outside the accepted snapshot (§8). — *sections: §8*
- **SN-11** (§14) The same snapshot, inputs, and initial state MUST produce the same governed consequences on any conforming agent (§9). — *sections: §9*
- **SN-12** (§14) A snapshot MUST NOT be modified in place. Change MUST proceed by constructing a successor (§10). — *sections: §10*
- **SN-13** (§14) A first snapshot MUST satisfy every requirement above. Genesis MUST NOT relieve it of any (§11). — *sections: §11*
- **SN-14** (§14) A snapshot MUST declare what its whole-integrity value covers, and that covered set MUST NOT contain the value itself (§6). — *sections: §6*
- **SN-15** (§14) Where a realization seals a snapshot in parts, each part MUST name the parts it rests on. A party MUST refuse a snapshot with a part missing (§7). — *sections: §7*
- **SN-16** (§14) A snapshot MUST let a party perform every check of §7 without its producer (§7). — *sections: §7*

## 3c — Runtime

- **RT-1** (§13) A runtime MUST originate no governed behavior, hold no domain meaning, decide no question of admissibility, and add nothing to the representation it executes (§2). — *sections: §2*
- **RT-2** (§13) A runtime MUST consume only an accepted snapshot, an interaction, and declared governed state (§3). — *sections: §3*
- **RT-3** (§13) A runtime MUST establish every acceptance condition before executing against a snapshot, and MUST refuse the snapshot whole on any failure (§3.1). — *sections: §3.1*
- **RT-4** (§13) A runtime MUST NOT modify, extend, annotate, or repair an accepted snapshot (§3.1). — *sections: §3.1*
- **RT-5** (§13) A runtime MAY take a decision only where varying it cannot vary a governed consequence (§4). — *sections: §4*
- **RT-6** (§13) A runtime MUST NOT supply a default, select among ambiguous candidates, interpret an unexpected value, or retry an unrouted outcome (§5). — *sections: §5*
- **RT-7** (§13) A runtime MUST produce the governed consequences the snapshot determines and nothing beyond them (§6). — *sections: §6*
- **RT-8** (§13) A runtime MUST evidence every determination it makes, including every refusal (§6, §7). — *sections: §6, §7*
- **RT-9** (§13) A runtime MUST refuse wherever the declarations do not answer, and MUST NOT improvise, default, degrade, or continue (§7). — *sections: §7*
- **RT-10** (§13) A runtime MUST NOT carry behavioral state between executions or across snapshots. It MUST NOT consult prior evidence in a present determination (§9). — *sections: §9*
- **RT-11** (§13) A runtime MUST NOT expose an extension point through which domain behavior enters execution (§11). — *sections: §11*
- **RT-12** (§13) Replacing a conforming runtime with another MUST NOT change any governed consequence (§10). — *sections: §10*
- **RT-13** (§13) A runtime MUST NOT establish what governs a subject. It MUST evaluate obligations already determined and sealed, and MUST refuse rather than resolve what they leave open (§7.1). — *sections: §7.1*
- **RT-14** (§13) A runtime MUST refuse every interaction until its governed state, its bindings and its means of evidence and recovery are as the snapshot declares (§3.2). — *sections: §3.2*
- **RT-15** (§13) An operator's stop MUST only narrow what a system does, and MUST leave evidence (§7.2). — *sections: §7.2*
- **RT-16** (§13) A runtime MUST report to a caller only what survives a restart (§7.3). — *sections: §7.3*

## 3d — Component

- **CP-1** (§12) A component MUST be reachable only through its declared contract (§3.1). — *sections: §3.1*
- **CP-2** (§12) A contract MUST declare closed sets of inputs, outputs, and outcomes, and MUST declare its effect disposition (§3). — *sections: §3*
- **CP-3** (§12) Execution MUST NOT depend on anything beneath a contract (§3.1). — *sections: §3.1*
- **CP-4** (§12) A result that is not a declared outcome MUST NOT be routed on (§3.2). — *sections: §3.2*
- **CP-5** (§12) A component MUST NOT acquire inputs other than through declared references (§4). — *sections: §4*
- **CP-6** (§12) A component MUST NOT communicate with execution other than through its declared outcome and outputs (§4). — *sections: §4*
- **CP-7** (§12) A non-effecting component MUST produce no effect and MUST NOT invoke an effecting component, directly or transitively (§5.1). — *sections: §5.1*
- **CP-8** (§12) Every effect a system produces MUST pass through a declared effecting component (§5.2). — *sections: §5.2*
- **CP-9** (§12) A system MUST declare each binding, and the binding MUST resolve before dispatch. It MUST NOT alter what the contract declares (§6). — *sections: §6*
- **CP-10** (§12) A component MUST replace another only where it meets the contract and every obligation of the binding. The replacement MUST NOT change a governed consequence, and MUST NOT require any declaration but the binding to change (§8). — *sections: §8*
- **CP-11** (§12) A component MUST NOT be a source of authority, and its reachability MUST NOT constitute permission to reach it (§9). — *sections: §9*
- **CP-12** (§12) A contract MUST declare whether its component is non-deterministic. The system MUST record each result a non-deterministic component produces as a captured input, before anything consumes it (§5.3). — *sections: §5.3*
- **CP-13** (§12) A composed step MUST declare a continuation for every outcome its dispatched contract declares. The set it answers for MUST be the dispatched contract's declared outcome set, not a subset declared beside it (§3.2). — *sections: §3.2*
- **CP-14** (§12) Each call MUST have exactly one component in effect. Where a profile allows several, the choice MUST rest on declared facts about the place, and MUST NOT rest on the content of the request (§6.2). — *sections: §6.2*
- **CP-15** (§12) A realization binding MUST state the component's cost and its basis of fitness for each obligation. The basis MUST show what the binding claims (§6.1). — *sections: §6.1*

## 3e — Evidence, Attestation & Provenance

- **EV-1** (§16) Every determination MUST produce evidence sufficient to establish every point that §3.1 requires for its case. Every execution MUST also establish its path (§3.1). — *sections: §3.1*
- **EV-2** (§16) A system MUST produce evidence as it makes the determination, and MUST NOT reconstruct it afterwards (§4). — *sections: §4*
- **EV-3** (§16) A system MUST evidence refusals as fully as admissions (§3.3). — *sections: §3.3*
- **EV-4** (§16) Evidence MUST NOT be an input to any determination (§3.2). — *sections: §3.2*
- **EV-5** (§16) Evidence MUST distinguish its determinative content from its observational content. The system MUST declare the distinction rather than infer it (§5.1). — *sections: §5.1*
- **EV-6** (§16) Determinative content MUST be identical across determinations over the same state, proposal, and closure (§5.1). — *sections: §5.1*
- **EV-7** (§16) Observational content MUST NOT participate in any determination (§5.1). — *sections: §5.1*
- **EV-8** (§16) An attestation MUST identify its attesting party, its subject, and the property asserted (§6). — *sections: §6*
- **EV-9** (§16) An attestation MUST NOT be treated as establishing the truth of what it asserts (§6.1). — *sections: §6.1*
- **EV-10** (§16) An attestation chain MUST terminate in a nameable trust root (§6.2). — *sections: §6.2*
- **EV-11** (§16) An attestation MUST NOT confer authority or admissibility on what it attests (§6.3). — *sections: §6.3*
- **EV-12** (§16) Every derived or produced element MUST carry provenance identifying its source and derivation (§7). — *sections: §7*
- **EV-13** (§16) Provenance MUST NOT confer authority, and MUST NOT be read as establishing correctness (§7.1). — *sections: §7.1*
- **EV-14** (§16) Evidence, attestation, and provenance MUST NOT be sources of governance authority (§8). — *sections: §8*
- **EV-15** (§16) Snapshot, evidence, attestation, and principal identities MUST be separately determinable (§9). — *sections: §9*
- **EV-16** (§16) Records MUST be checkable without access to, or trust in, the system that produced them (§10). — *sections: §10*
- **EV-17** (§16) Evidence MUST identify the sealed representation it was produced under and the subject of the determination it records (§3.1). — *sections: §3.1*
- **EV-18** (§16) Evidence MUST identify every captured input a determination consumed. A system MUST hold each captured input in a record separate from evidence, and replay MUST read that record, not the evidence (§5.3). — *sections: §5.3*
- **EV-19** (§16) Evidence MUST record the outcome of every step at every level of a declared composition, and the continuation that outcome selected (§4). — *sections: §4*
- **EV-20** (§16) An evidence obligation MUST state its claim, its verifier, the observations that settle the claim and how long they stay available, what follows when proof is missing, and its basis (§12.1). — *sections: §12.1*
- **EV-21** (§16) What a verifier may see MUST tell apart the cases of each claim that names that verifier (§12.2). — *sections: §12.2*
- **EV-22** (§16) A protected value, and anything worked out from it, MUST reach a party only through a disclosure that policy permits (§13). — *sections: §13*
- **EV-23** (§16) A change to a protected input alone MUST change nothing that a verifier sees, apart from permitted disclosures (§13). — *sections: §13*
- **EV-24** (§16) A review that serves as a basis MUST come from a role that policy names, and from someone other than the author. It MUST end when a declaration it covers changes (§14). — *sections: §14*

## 3f — Records & Transactions

- **RC-1** (§12) A system MUST read and change stored records only through the platform's declared state operations. A workflow or a component MUST NOT reach a record another way (§4). — *sections: §4*
- **RC-2** (§12) Each transition MUST belong to exactly one atomic workflow, in the subdomain that owns the record type. A state operation MUST refuse a transition to a workflow that does not own it (§4). — *sections: §4*
- **RC-3** (§12) A workflow MUST declare each record type it reads and each one it changes. The system MUST refuse any other access (§3). — *sections: §3*
- **RC-4** (§12) A run's changes, its outcome and its event MUST commit together or not at all, and MUST stay inside one subdomain. A committed change MUST survive a restart (§5). — *sections: §5*
- **RC-5** (§12) The committed runs of one subdomain MUST give the result of some order in which they ran one at a time. This covers every fact a run relied on, including what it found absent (§6). — *sections: §6*
- **RC-6** (§12) Each declared uniqueness rule and each declared condition over records MUST hold after every commit (§5). — *sections: §5*
- **RC-7** (§12) A system MUST refuse a known request identity that arrives with other inputs, and one that is past its declared limit. For any other repeat after a commit, it MUST return the first committed outcome and MUST change nothing more. Where nothing has committed, it MUST judge the request again (§7). — *sections: §7*
- **RC-8** (§12) When an outside change may have happened, a system MUST find out, repeat it safely or end in a declared uncertain outcome (§8). — *sections: §8*
- **RC-9** (§12) Each outside change MUST reach a committed outcome that names it, or MUST stay open with a named party who answers for it (§8). — *sections: §8*
- **RC-10** (§12) A workflow MUST erase only fields that the record type lets it erase, and MUST declare them. A record MUST stay valid without them (§9). — *sections: §9*
- **RC-11** (§12) A system MUST report an erasure only for the places where it has evidence of it (§9). — *sections: §9*
- **RC-12** (§12) A system MUST change a stored record type only for a later release of the same domain. Construction MUST refuse a change that leaves a stored record outside the new declaration (§10). — *sections: §10*

## 3g — Interaction

- **IA-1** (§11) Each start path MUST pair with exactly one grant for the same trigger. A run MUST start only along a declared path, under its grant (§4). — *sections: §4*
- **IA-2** (§11) A grant MUST stay within its domain's policy. A system MUST have proved each fact about the principal that the grant needs before the run starts (§4). — *sections: §4*
- **IA-3** (§11) A start path MUST fill each required input from a value its trigger carries or from a fixed value the path states (§4). — *sections: §4*
- **IA-4** (§11) A trigger, a path, a grant or a guard MUST NOT choose a business change (§3, §4). — *sections: §3, §4*
- **IA-5** (§11) A system MUST prove the facts about a principal before it runs any check whose answer could reveal a role, a record or a value to the caller (§5). — *sections: §5*
- **IA-6** (§11) A run that changes records MUST announce exactly one event. A run that does not commit MUST announce none (§6). — *sections: §6*
- **IA-7** (§11) An event MUST name its subject where it carries a record. It MUST carry only declared fields of records its run changed (§6). — *sections: §6*
- **IA-8** (§11) Each event MUST reach every start path that takes it, and MUST take effect there at most once. A system MUST handle each delivery or, after a declared number of failures, MUST park it with a named party who answers for it (§7, §9). — *sections: §7, §9*
- **IA-9** (§11) Events about one record MUST reach each start path in the order they committed (§7). — *sections: §7*
- **IA-10** (§11) A join or a deadline MUST name a state that the record can reach and leave. A deadline MUST state its time (§8.1, §8.3). — *sections: §8.1, §8.3*
- **IA-11** (§11) For each state in which a trigger can find its record, a design MUST say what happens to the trigger. Construction MUST refuse a design that leaves one unanswered (§8.2). — *sections: §8.2*
- **IA-12** (§11) Every circle of automatic starts MUST pass through a deadline or a person (§8.4). — *sections: §8.4*
- **IA-13** (§11) A system MUST make at least one attempt for each trigger, at each start path that takes it. It MUST refuse a command or a service request that no path takes. Each attempt MUST reach exactly one ending of §9, and that ending MUST leave evidence (§9). — *sections: §9*

## 4a — Governed Construction

- **GC-1** (§14) Construction MUST determine admissibility, and MUST NOT determine adequacy (§4.1). — *sections: §4.1*
- **GC-2** (§14) Admissibility MUST be determinable from declarations and governance alone. Construction MUST NOT execute a component to determine it (§4.2). — *sections: §4.2*
- **GC-3** (§14) Construction MUST discharge every obligation of §5. It MUST discharge none on the basis of something a later obligation was to establish (§5). — *sections: §5*
- **GC-4** (§14) Construction MUST consider only items admitted to the candidate set. It MUST NOT enlarge that set by discovery (§5.1). — *sections: §5.1*
- **GC-5** (§14) Construction MUST NOT rely on a candidate's legality before it determines that legality. Whatever follows a determination MUST NOT revisit it (§6). — *sections: §6*
- **GC-6** (§14) A refused construction MUST produce no usable output (§6.1). — *sections: §6.1*
- **GC-7** (§14) Construction MUST refuse rather than repair, complete, substitute, or default (§7). — *sections: §7*
- **GC-8** (§14) Construction MUST NOT originate meaning, and a derived element MUST NOT thereby become a source of authority (§8). — *sections: §8*
- **GC-9** (§14) The same declarations under the same closure MUST produce the same authorized representation and the same identity (§9). — *sections: §9*
- **GC-10** (§14) Construction MUST NOT depend on any undeclared input (§9). — *sections: §9*
- **GC-11** (§14) Composition obligations MUST be determined over the whole composition, against the governance that composition carries (§10). — *sections: §10*
- **GC-12** (§14) Copies of one identity within a composition MUST agree, or the composition MUST be refused (§10). — *sections: §10*
- **GC-13** (§14) What was materialized MUST be verified against what was determined, and a mismatch MUST be a refusal (§11). — *sections: §11*
- **GC-14** (§14) Attestation MUST NOT confer admissibility (§12). — *sections: §12*
- **GC-15** (§14) Construction MUST refuse a candidate in which a step that execution can reach has a declared outcome with no declared routing, ending or continuation (§7.1). — *sections: §7.1*

## 4b — Projection

- **PJ-1** (§13) A projection MUST have a defined source and a declared derivation (§2, §3). — *sections: §2, §3*
- **PJ-2** (§13) A derivation MUST be deterministic and MUST consult nothing but its source (§3). — *sections: §3*
- **PJ-3** (§13) A projection contract MUST govern every projection and state the source, selection, and derivation (§3.1). — *sections: §3.1*
- **PJ-4** (§13) A projection MUST claim only what its source entails (§4). — *sections: §4*
- **PJ-5** (§13) A projection MUST NOT supply a default, resolve an ambiguity, infer, or silently turn an unresolved condition into a resolved one. When the source does not determine what the projection would carry, the derivation MUST refuse (§4.2). — *sections: §4.2*
- **PJ-6** (§13) A projection MUST NOT omit anything that its contract declares it carries (§4.1). — *sections: §4.1*
- **PJ-7** (§13) When a projection and its source disagree, the source MUST govern (§5). — *sections: §5*
- **PJ-8** (§13) A party MUST author nothing into a projection and MUST NOT edit one (§5). — *sections: §5*
- **PJ-9** (§13) A projection MUST be regenerable from its source (§6). — *sections: §6*
- **PJ-10** (§13) A projection MUST carry provenance that identifies its source and derivation (§7). — *sections: §7*
- **PJ-11** (§13) Derivation MUST NOT confer authority on a projection (§7). — *sections: §7*
- **PJ-12** (§13) Projections of one source MUST NOT entail contradictory claims (§8). — *sections: §8*

## 4c — Identity & Addressing

- **ID-1** (§9) Each artifact MUST declare its identity, and that identity MUST be authoritative over filename, path, containment, position, convention, and manner of discovery (§2.1). — *sections: §2.1*
- **ID-2** (§9) A thing MUST acquire identity only by declaring it, never by being found (§2.1). — *sections: §2.1*
- **ID-3** (§9) Identity MUST be defined over the semantic object, and a representation change preserving meaning MUST NOT change identity (§2.2). — *sections: §2.2*
- **ID-4** (§9) A realization MUST refuse two admitted things that bear one identity (§2.3). — *sections: §2.3*
- **ID-5** (§9) A change of declared semantics MUST arrive in a new snapshot, and that snapshot MUST name the snapshot it replaces (§2.4, SU-13). — *requirements: SU-13; sections: §2.4*
- **ID-6** (§9) Identity MUST NOT carry ordering. Supersession MUST be a declared relation (§2.4). — *sections: §2.4*
- **ID-7** (§9) A realization MUST NOT treat an address as an assertion of identity (§3.1). — *sections: §3.1*
- **ID-8** (§9) A change of address MUST NOT change identity (§3.2, §4.1). — *sections: §3.2, §4.1*
- **ID-9** (§9) A realization MUST NOT derive identity from an address (§4.1). — *sections: §4.1*
- **ID-10** (§9) A resolution mechanism MUST NOT assign, alter, normalize, or complete an identity (§4.2). — *sections: §4.2*
- **ID-11** (§9) Where a resolved thing's declared identity differs from what was expected, a realization MUST refuse the difference (§4.2). — *sections: §4.2*
- **ID-12** (§9) A namespace MUST NOT establish authority, concern, or federation, and MUST NOT encode them alongside identity (§5). — *sections: §5*
- **ID-13** (§9) A reference MUST name its target by declared identity. Resolution MUST complete before anything that depends on it proceeds (§6). — *sections: §6*
- **ID-14** (§9) Resolution MUST NOT search, select among candidates, or fall back. A realization MUST refuse an ambiguous or unresolvable reference (§6). — *sections: §6*
- **ID-15** (§9) A realization MUST derive a composite identity from the identities and canonical content of the constituents as composed. The composite identity MUST change when a constituent's identity or canonical content changes (§7). — *sections: §7*
- **ID-16** (§9) A reference from outside a snapshot to an artifact MUST name the snapshot that holds it, together with the artifact's identity (§6). — *sections: §6*

## 4d — Governed Transformation

- **TR-1** (§17) A transformation MUST be a governed transition, and its dossier MUST NOT be a member of the governed system (§2, §4). — *sections: §2, §4*
- **TR-2** (§17) Governed content MUST live in registers. A phase document's prose MUST NOT carry it (§5). — *sections: §5*
- **TR-3** (§17) A transformation MUST declare its rules as data. The set of check kinds MUST be closed, and an unknown check kind MUST fail hard. A checker MUST evaluate every declared rule (§5). — *sections: §5*
- **TR-3a** (§17) A transformation MUST demonstrate that every declared rule can refuse. A rule set alone is not evidence that its rules can fail (§5.1). — *sections: §5.1*
- **TR-4** (§17) A verdict MUST name the rule and the location of each finding. A location identifies the register, the entry and the field concerned (§5). — *sections: §5*
- **TR-5** (§17) A register MUST declare a constrained field's admissible values in its own declaration, and MUST declare its emptiness rather than leave it inferred (§6). — *sections: §6*
- **TR-5a** (§17) A register MUST make each of its entries individually addressable. This document leaves the addressing mechanism open (§6). — *sections: §6*
- **TR-6** (§17) Each register MUST declare its rung. A business rung MUST NOT name a constructed identity. Grounding evidence MUST occupy a field declared for it (§7). — *sections: §7*
- **TR-7** (§17) Where a realization names an artifact before it identifies it, the realization MUST reconcile the provisional name and the bound identity in both directions (§7). — *sections: §7*
- **TR-8** (§17) The rule set alone MUST decide admissibility. A quality score MUST NOT gate, and MUST NOT score a value that admission refuses (§8). — *sections: §8*
- **TR-9** (§17) A worker MUST record an unanswered question as unanswered, and MUST NOT fill it in or hedge it. A blocking question MUST make its document inadmissible (§9.1). — *sections: §9.1*
- **TR-10** (§17) Human semantic content MUST enter once. Later phases MUST preserve, reference, or declare supersession of it (§9.2). — *sections: §9.2*
- **TR-11** (§17) A checker MUST check preservation in both directions: nothing dropped, nothing invented (§9.2). — *sections: §9.2*
- **TR-12** (§17) A transformation MUST declare its gates, and MUST NOT infer acceptance from admissibility (§9.3). — *sections: §9.3*
- **TR-13** (§17) Given the same human answers — the same declared field values (§9) — any worker MUST yield the same admissible registers (§9.4). — *sections: §9, §9.4*
- **TR-14** (§17) A machine MUST project a phase that its prior determines, and that phase MUST refuse an inadmissible prior. A reader MUST NOT treat its verdict as evidence about the change (§10). — *sections: §10*
- **TR-15** (§17) Except at genesis (TR-15a), validation MUST judge a transformation against a named frozen baseline that excludes the transformation's own output (§11). — *requirements: TR-15a; sections: §11*
- **TR-15a** (§17) Only the first transformation of a system MAY proceed without a baseline. It MUST name a profile it did not author, MUST declare its grounding registers empty rather than omitting them, and MUST satisfy every other requirement of this document. A later transformation MUST NOT claim genesis (§12). — *sections: §12*
- **TR-16** (§17) A transformation MUST ground each claim about the existing system. It MUST keep truth, belief and question in separate registers. Grounding MUST be able to answer about a named artifact (§11.1, §11.2). — *sections: §11.1, §11.2*
- **TR-17** (§17) A transformation MUST determine sufficiency before generation, and generation MUST refuse a design that leaves unfixed any fact it needs. This document leaves open how a transformation determines sufficiency (§13). — *sections: §13*
- **TR-18** (§17) A generated artifact MUST be a function of the design alone (§13). — *sections: §13*
- **TR-19** (§17) An amendment MUST be a whole redeclaration and MUST NOT narrow what it replaces (§13). — *sections: §13*
- **TR-20** (§17) The generation order MUST be gapless over what it schedules and dependency-respecting. This document leaves open whether independent artifacts are ordered relative to one another (§13). — *sections: §13*
- **TR-21** (§17) Generation MUST cover both authored and amended artifacts. A checker MUST check it in both directions against what the transformation asked for (§13). — *sections: §13*
- **TR-22** (§17) Completion MUST require execution against real state, with criteria asserting state rather than returned status (§14). — *sections: §14*
- **TR-23** (§17) The design MUST discharge each refusal the business declares, and MUST state the discharge. A checker MUST check the discharge against what it does, not only for being stated (§14). — *sections: §14*
- **TR-24** (§17) Where a rule set has two readers, they MUST derive from one declaration, and divergence MUST be detectable (§15.1). — *sections: §15.1*
- **TR-25** (§17) A worker MUST record a human answer as declared register content, addressed by field (§9). — *sections: §9*
- **TR-26** (§17) For each decision a phase adds, the phase MUST record the decision, the need or the rule behind it, and any question that remains (§4). — *sections: §4*

## 4e — Supersession

- **SU-1** (§11) Supersession MUST be a declared relation between two exact identities, and MUST NOT cause any reference to resolve to a different identity (§2). — *sections: §2*
- **SU-2** (§11) A realization MUST treat a thing as superseded only through a declared relation, never through deletion, renaming, deprecation in prose, or disuse (§2). — *sections: §2*
- **SU-3** (§11) The successor MUST declare the relation, once. A realization MUST establish both sides from that declaration (§3). — *sections: §3*
- **SU-4** (§11) A realization MUST refuse a predecessor recorded as superseded by nothing (§3). — *sections: §3*
- **SU-5** (§11) Where `X` supersedes `Y`, the governed system MUST NOT reference `Y` except in the supersession declaration SU-3 requires. Construction MUST determine that closure (§4). — *requirements: SU-3; sections: §4*
- **SU-6** (§11) A realization MUST determine referential closure over the whole composition (§4). — *sections: §4*
- **SU-7** (§11) Every projection that execution consumes MUST exclude a superseded thing. The canonical record MUST keep it, reachable by inspection, while any retention condition of §6.1 holds (§5, §6.1). — *sections: §5, §6.1*
- **SU-8** (§11) A mechanism MUST NOT delete a superseded thing (§6). — *sections: §6*
- **SU-9** (§11) A supersession MUST determine its blast radius over the composition rather than leave it for someone to discover. A reader MUST NOT treat it as determining the state of parties the composition does not carry (§8). — *sections: §8*
- **SU-10** (§11) A superseded profile or family revision MUST NOT retroactively alter claims discharged against it (§8, §9). — *sections: §8, §9*
- **SU-11** (§11) An amendment MUST NOT change an artifact's declared semantics within one snapshot. Such a change MUST arrive in a new snapshot (§7, ID-5). — *requirements: ID-5; sections: §7*
- **SU-12** (§11) A superseded thing MAY be deleted only by a deliberate human act, decided when no retention condition of §6.1 holds. The deletion MUST be a governed transformation, and its record MUST name the deleted identity, the deciding party, and the determination that no retention condition held (§6.2). — *sections: §6.1, §6.2*
- **SU-13** (§11) A snapshot that replaces another MUST name it, and the successor MUST declare the relation. A realization MUST work out from the two snapshots which artifacts' canonical forms differ, and never take that list from a declaration by hand (§3, §9). — *sections: §3, §9*
- **SU-14** (§11) A change MUST keep everything its dependents use, move them in the same release, or take a new identity. Construction MUST refuse any other change that a dependent in the composition relies on (§7.1). — *sections: §7.1*

## 5a — Governed Interaction Boundary

- **IB-1** (§15) A boundary contract MUST NOT depend on any external protocol (§2). — *sections: §2*
- **IB-2** (§15) An operation identity MUST be uniquely resolvable and MUST NOT be the identity of an executable target (§5). — *sections: §5*
- **IB-3** (§15) The boundary MUST bind to a governed executable target without requiring it to carry any particular vocabulary classification (§6). — *sections: §6*
- **IB-4** (§15) Ingress and egress MUST be contracts at the edge, and a system MUST NOT model them as execution stages (§3). — *sections: §3*
- **IB-5** (§15) A realization MUST determine operation-to-target resolution, input-contract existence and closure establishment before interaction time. Execution MUST enforce the constructed boundary (§6, §12). — *sections: §12, §6*
- **IB-6** (§15) Ingress and egress MUST declare explicit normalization to and from the canonical form. Raw passthrough of an inbound payload or a governed result MUST NOT occur (§8). — *sections: §8*
- **IB-7** (§15) An adapter MUST determine no governed or domain semantics (§10). — *sections: §10*
- **IB-8** (§15) A result class MUST carry no external representation semantics (§9). — *sections: §9*
- **IB-9** (§15) The mapping from result class to external representation MUST be adapter-owned and MUST NOT appear in an egress contract (§9). — *sections: §9*
- **IB-10** (§15) A boundary contract or adapter MUST NOT introduce domain state-transition, resource, or result semantics. Domain meaning MUST enter only through governed execution artifacts (§2, §10). — *sections: §10, §2*
- **IB-11** (§15) A realization MUST determine which boundary contracts apply within an applicable governance scope, and MUST NOT combine contracts from incompatible scopes (§11). — *sections: §11*
- **IB-12** (§15) Within one governance scope, an operation identity MUST resolve to exactly one governed invocation contract (§5, §11). — *sections: §11, §5*
- **IB-13** (§15) A realization MUST refuse an interaction with no applicable ingress contract (§6). — *sections: §6*
- **IB-14** (§15) A system MUST declare the evidence that leaves its boundary. That evidence is never incidental (§7). — *sections: §7*
- **IB-15** (§15) A realization MUST NOT constitute a system through that system's own interaction boundary (§13). — *sections: §13*
- **IB-16** (§15) Where an interaction names a record of governed state, its context requirements MUST cover authority over that record, and execution MUST refuse a principal who lacks it (§6). — *sections: §6*
- **IB-17** (§15) Each identification that a grant relies on MUST be one that the platform's boundary supports. Construction MUST refuse any other (§6.2). — *sections: §6.2*
- **IB-18** (§15) An egress contract MUST map each outcome that its target can reach to exactly one result class. Where an interaction ends without an outcome, a realization MUST still answer with a declared result class (§7). — *sections: §7*

## 5b — Governed Inspection

- **IN-1** (§15) Inspection MUST NOT change governed state, produce an effect, or modify what it reads (§3.1). — *sections: §3.1*
- **IN-2** (§15) Answering a read operation MUST NOT invoke a governed executable target or otherwise introduce execution (§3.2). — *sections: §3.2*
- **IN-3** (§15) Every question that may be asked MUST be a declared read operation with a declared identity, admitted and sealed like any other artifact (§4). — *sections: §4*
- **IN-4** (§15) A read operation MUST declare whether it reads or queries, and a read MUST NOT compute a relationship (§5). — *sections: §5*
- **IN-5** (§15) A query MUST derive its answer from declared structure only (§5). — *sections: §5*
- **IN-6** (§15) The read surface MUST be able to answer about a named artifact, not only to enumerate (§6). — *sections: §6*
- **IN-7** (§15) Inspection MUST read the governed system and its projections, and MUST NOT read construction internals or mechanism state (§7). — *sections: §7*
- **IN-8** (§15) A read operation MUST return the answer asked for, and MUST NOT delegate its derivation to the caller (§8). — *sections: §8*
- **IN-9** (§15) Malformed or unreadable material MUST produce a refusal, and a realization MUST refuse an unanswerable question rather than answer it emptily (§9). — *sections: §9*
- **IN-10** (§15) A read operation MUST NOT fall back to another source, a partial source, or a default (§9). — *sections: §9*
- **IN-11** (§15) A governed system MUST be able to answer what it contains, what governs what, what it determined, and what it is (§10). — *sections: §10*
- **IN-12** (§15) The governance applicable to a read MUST determine whether the read may proceed. Reachability MUST NOT constitute permission (§11). — *sections: §11*
- **IN-13** (§15) Every read path MUST be a declared read operation (§2, §12). — *sections: §12, §2*
- **IN-14** (§15) Inspection MUST NOT run against an unsealed representation (§13). — *sections: §13*
- **IN-15** (§15) Inspection MUST be reachable independently of the interaction boundary, and that boundary MUST NOT admit a read operation as an interaction (§2.1). — *sections: §2.1*
- **IN-16** (§15) An open read-surface policy MUST NOT dispense with the determination IN-12 requires (§11). — *requirements: IN-12; sections: §11*
- **IN-17** (§15) Standing to read declarations or evidence MUST NOT count as standing to read business records. A realization MUST settle standing for each record type on its own (§11). — *sections: §11*

## 6a — Normative Platform Profile

- **NP-1** (§12) A profile MUST NOT permit what the family forbids, and MUST NOT require less than the family requires (§3.1). — *sections: §3.1*
- **NP-2** (§12) A conforming system under any profile MUST be a conforming system under the family (§3.1). — *sections: §3.1*
- **NP-3** (§12) A profile MUST NOT redefine the semantics of a core facility or give a normative term an incompatible meaning (§4). — *sections: §4*
- **NP-4** (§12) A profile MUST NOT weaken, exempt from, or relax any invariant of this family (§4). — *sections: §4*
- **NP-5** (§12) A profile MUST NOT introduce a facility the family has no home for (§4). — *sections: §4*
- **NP-6** (§12) A profile's additional obligations MUST be enforceable, and a profile MUST NOT declare an unenforceable one as an obligation (§5). — *sections: §5*
- **NP-7** (§12) A system that claims a profile MUST NOT author it (§6). — *sections: §6*
- **NP-8** (§12) A profile MUST decide every deferred item bearing on a conformance claim it supports (§7). — *sections: §7*
- **NP-9** (§12) A profile MUST have an identity. A claim MUST name the profile together with the snapshot that holds it, so a change to the profile's obligations is a new claim target (§9). — *sections: §9*
- **NP-10** (§12) A derived profile MUST name its base by identity and MUST NOT widen it (§10). — *sections: §10*
- **NP-11** (§12) A profile MUST NOT use selection, parameterization, or an additional requirement to make a behavior the family prohibits appear permitted (§13). — *sections: §13*
- **NP-12** (§12) A profile MUST NOT decide a deferred item by deferring it to the system that claims the profile (§7). — *sections: §7*

## 6b — Execution Environment Profiles

- **EE-1** (§11) Governed consequences MUST NOT vary with the environment (§2). — *sections: §2*
- **EE-2** (§11) An environment profile MUST NOT introduce a governance kind, semantic category, authority, or determination point (§4). — *sections: §4*
- **EE-3** (§11) An environment profile MUST NOT exempt a system from any invariant of this family (§4). — *sections: §4*
- **EE-4** (§11) A governed consequence MUST NOT follow from an environmental property no declaration established (§6). — *sections: §6*
- **EE-5** (§11) An environment profile MUST NOT convert an ambient environmental property into a governed input. Only the system may declare one (§6). — *sections: §6*
- **EE-6** (§11) Two conforming environments executing the same snapshot, inputs, and initial state MUST produce the same governed consequences (§7). — *sections: §7*
- **EE-7** (§11) Inability to establish governed state or an applicable closure MUST produce refusal, whatever the environmental cause (§8.1). — *sections: §8.1*
- **EE-8** (§11) A distributed environment MUST NOT relieve a system of any invariant a single-node system carries (§8.3). — *sections: §8.3*

## 6c — Domain Profiles

- **DP-1** (§12) A domain MUST NOT weaken, exempt itself from, or reinterpret governance applicable to it (§3.1). — *sections: §3.1*
- **DP-2** (§12) A domain's declarations MUST compose with applicable governance by dominance. A domain MUST NOT declare an obligation that contradicts one already applicable (§3.1). — *sections: §3.1*
- **DP-3** (§12) A realization MUST NOT treat a domain that fails the authority test as an authority, and a domain MUST NOT acquire jurisdiction by being named, bounded, deployed separately, or separately owned (§4). — *sections: §4*
- **DP-4** (§12) A domain profile MUST state whether the domain claims to be an authority or is a concern (§5). — *sections: §5*
- **DP-5** (§12) A domain MUST have no private admission path. Construction admits its declarations as it admits any others (§6). — *sections: §6*
- **DP-6** (§12) A domain MUST change only through governed transformation against a baseline (§6, §10). — *sections: §10, §6*
- **DP-7** (§12) The governance applicable to the store written MUST authorize a write across a domain boundary. Reach MUST NOT authorize it (§7). — *sections: §7*
- **DP-8** (§12) A domain MUST NOT depend on another domain's internals. Dependence MUST be on what the other declares (§7). — *sections: §7*
- **DP-9** (§12) Admitting a domain kind MUST NOT require an ontology revision, and a domain MUST NOT hold a private vocabulary (§8). — *sections: §8*
- **DP-10** (§12) A domain whose subject matter is governance MUST NOT thereby acquire authority over the platform (§9). — *sections: §9*
- **DP-11** (§12) A domain MUST NOT claim genesis (§10). — *sections: §10*
- **DP-12** (§12) A domain's policy MUST state the business capabilities it requires and the ones it permits (§5.1). — *sections: §5.1*
- **DP-13** (§12) A domain MUST declare each of its subdomains and its purpose. Each atomic workflow and each record type MUST name a declared subdomain of its own domain (§5.2). — *sections: §5.2*
- **DP-14** (§12) A declared relation between records MUST join record types of one subdomain. A record MUST name a record of another subdomain only by reference (§5.3). — *sections: §5.3*
- **DP-15** (§12) A snapshot MUST NOT claim a domain profile in place of the profile that SN-7 requires (§1.1). — *requirements: SN-7; sections: §1.1*

## 7a — Conformance Model

- **CF-1** (§13) A conformance claim MUST name its subject, its profile, its revision, and its claimant (§2). — *sections: §2*
- **CF-2** (§13) An evaluator MUST NOT discharge a claim with evidence about a different subject (§3.2). — *sections: §3.2*
- **CF-3** (§13) An evaluator MUST discharge a system instance claim by discharging every constituent class (§3.1). — *sections: §3.1*
- **CF-4** (§13) Discharge MUST NOT require the evaluator to trust the claimant. Reliance on an assertion MUST be visible as an attestation (§4). — *sections: §4*
- **CF-5** (§13) An evaluator MUST establish conformance over semantic guarantees, and MUST NOT establish it by resemblance to any realization (§5). — *sections: §5*
- **CF-6** (§13) An evaluation MUST derive from a stated obligation, and MUST NOT add to or relax one (§6). — *sections: §6*
- **CF-7** (§13) An obligation with no derivable evaluation MUST be a finding against the document stating it (§6). — *sections: §6*
- **CF-8** (§13) An evaluation MUST use a discharge class capable of establishing the obligation (§7.5). — *sections: §7.5*
- **CF-9** (§13) An evaluator MUST NOT discharge a negative property observationally (§7.2, §8). — *sections: §7.2, §8*
- **CF-10** (§13) An evaluator MUST discharge an obligation about what must not vary by substitution. It MUST NOT treat a subject exercised in one configuration as having discharged it (§7.3). — *sections: §7.3*
- **CF-11** (§13) A document or profile MUST define no conformance level that denotes partial satisfaction of an obligation (§9). — *sections: §9*
- **CF-12** (§13) Two conforming systems under one profile and revision producing different governed consequences from the same inputs MUST be a finding against at least one (§10). — *sections: §10*
- **CF-13** (§13) A conformance claim MUST identify, for each discharge, whether it is observational, structural, comparative, or derivational (§7). — *sections: §7*
- **CF-14** (§13) An evaluator MUST determine the subject classes applicable to a system-instance claim from the accepted snapshot's self-description and its claimed profile. The claimant MUST NOT enumerate them (§3.1). — *sections: §3.1*
- **CF-15** (§13) A claim that rests on a checked proof MUST state what the proof shows, its model, its premises, its checker and what it leaves open (§7.6). — *sections: §7.6*
- **CF-16** (§13) An evaluator MUST discharge each premise of a checked proof for the subject of the claim. Where one premise fails or stays unestablished, the evaluator MUST NOT accept the proof as support. Construction MUST check each premise about declarations in every release that relies on the proof (§7.6). — *sections: §7.6*
- **CF-17** (§13) Where a bounded search or a review stands in for a proof, a claim MUST say so. It MUST state how far the search reached or what the review left open (§7.6). — *sections: §7.6*

## 7b — Conformance Test Specification

- **CD-1** (§12) A demonstration MUST state the obligation it discharges, its subject, its discharge class, what must be shown, and what constitutes failure (§2). — *sections: §2*
- **CD-2** (§12) A demonstration stating no obligation MUST NOT form part of a conformance claim (§2). — *sections: §2*
- **CD-3** (§12) Every obligation whose consequence is refusal MUST have a demonstration exhibiting the refusal, its grounds, its cause, and that nothing partly proceeded (§3.1). — *sections: §3.1*
- **CD-4** (§12) Every demonstration MUST be shown capable of failing (§4). — *sections: §4*
- **CD-5** (§12) A demonstration MUST refuse where its subject is malformed, absent, or unreadable, and MUST NOT report success (§4). — *sections: §4*
- **CD-6** (§12) A structural demonstration MUST state what path was sought and over what its search was total, and MUST follow transitive reach where the obligation is transitive (§5.2). — *sections: §5.2*
- **CD-7** (§12) A comparative demonstration MUST use genuinely independent variants, and MUST state what was varied and held constant (§5.3). — *sections: §5.3*
- **CD-8** (§12) A derivational demonstration MUST re-derive from supplied material and MUST NOT consult the producing system (§5.4). — *sections: §5.4*
- **CD-9** (§12) The claimant MUST declare, identify and supply each fixture with the claim (§6). — *sections: §6*
- **CD-10** (§12) A negative demonstration MUST use a fixture that violates the obligation (§6). — *sections: §6*
- **CD-11** (§12) A claimant or evaluator MUST NOT adjust a fixture to make a demonstration pass (§6). — *sections: §6*
- **CD-12** (§12) Every obligation binding a claimed subject MUST have a demonstration, and the claim MUST report any obligation without one (§7). — *sections: §7*
- **CD-13** (§12) A system instance claim MUST include demonstrations of composition obligations. The claim MUST NOT assemble them from part-level results (§8). — *sections: §8*
- **CD-14** (§12) A genesis claim MUST demonstrate that the claimed profile was not authored by what claims it (§9). — *sections: §9*
- **CD-15** (§12) An evaluator MUST report a failing demonstration as a finding, and MUST NOT discharge it by repetition (§10). — *sections: §10*
- **CD-16** (§12) A report MUST NOT present a demonstration as establishing anything broader than its stated subject, obligation, fixtures, and discharge class (§10). — *sections: §10*
- **CD-17** (§12) An evaluator MUST discharge an obligation that forbids a structural possibility by an absence demonstration over a stated and totally searched space. It MUST NOT discharge it by a refusal or by observation (§3.2). — *sections: §3.2*
- **CD-18** (§12) A genesis claim MUST demonstrate that the first baseline refuses a principal without standing, at each kind of operation it declares (§9). — *sections: §9*
- **CD-19** (§12) A demonstration that rests on a checked proof MUST show that the checker accepts the proof, and that each premise holds for the subject (§5.5). — *sections: §5.5*
