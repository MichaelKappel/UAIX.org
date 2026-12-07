# UAIX research 05 — Human/AI coordination, authority, task ownership and handoffs

## Decision summary

Choose file-first, explicit task ownership and revision-bound review as the ordinary collaboration model. A single participant is valid; a coordinator is optional. Reusable role definitions describe functions, not credentials or permissions. Assignments narrow the task, actual grants are checked outside prompts, and acceptance belongs to an authorized decision owner. A handoff is a proposal or evidence packet until its receiver accepts it. Manual transfer is supported without claiming queue, lease, transaction or exactly-once guarantees. Escalate to advanced workload/runtime only when selected and justified by concurrency or scale.

[B] supplied UAIX baseline and requirements; [E] public research retrieved 2026-12-06; [P] proposed designs/tests. Synthetic A/B/C below are not real projects; no source or deployment tests were performed. No owner requirement changed.

## 1. Collaboration alternatives and separation of concerns

| Coordination pattern | Benefits | Limits / selection |
|---|---|---|
| Human-assigned tasks | Clear accountable owner, low overhead | Human bottleneck; best ordinary default |
| Self-selected tasks with explicit claim | Flexible, asynchronous volunteers | Advisory claim cannot exclude races; require owner-confirmed claim or transactional service |
| Coordinator-led | Helps dependencies, resource balancing and escalation | Coordinator is a role, not automatic authority; optional for larger projects |
| Peer review | Independent quality evidence and knowledge transfer | Does not replace acceptance authority; peer may have conflict of interest |
| Advanced orchestration | Actual queue, locks/leases, retries, runtime identity and tools if implemented | Extra service/configuration, failure modes and access risks; opt-in only |

A project can start with no roster and one human or AI participant later, then grow without rerunning Create. Multi-Agent is a behavior capability, not a mandatory team size. Define role once; register distinct members, bind one or more role versions with scopes, choose one active assignment for each task. Distinguish membership records (intended work), actual authenticated grants (runtime/authorized human), task assignment (accountability), shared accepted decisions (canonical owner), approval (authority + revision), runtime lease (only real lock service), and evidence (observations). An ephemeral session is not member identity. A role may be review-only on source and still write findings. Use one `.uai/` root; optional `.uai/membership/{roles,roster,profile}.uai`, task/evidence records on demand. Shared canon/approved design/style remains in existing authoritative owners. No code/Git requirements for prose/media.

[B] advanced `uaix.multi-agent-workload.v1` has `.uai/swarm-profile.uai`, agent roster, allocation, state policy, recovery, per-agent receiver briefs, two-entry minimum and at least one write scope. It is portable configuration/evidence, not runtime. Ordinary membership separate optional profile; do not force the four advanced workload classes (same codebase, distributed swarm, NPC population, hybrid). Adapter if explicitly enabled must reconcile IDs, scope and authoritative allocation, refuse incompatible members rather than fabricate write scope. Existing closed starter contract unchanged pending reviewed version transition.

## 2. Task lifecycle and handoff protocol

[P] One accountable task owner, optional contributors, selected role assignment, artifact scope and base revision/digest, dependencies, criteria and approver. IDs are project-bound and stable; generation increments for reassignment or materially changed task scope. Task state machine:

| Transition | Actor / conditions | Result |
|---|---|---|
| Proposed → Ready | authorized task/decision owner approves objective, scope, criteria and dependencies | task accepted for allocation, not result acceptance |
| Ready → Assigned/claimed | owner assigns or accepts a claim; member active and eligible | generation and scope recorded, no real grant inferred |
| Assigned → In progress | receiver acknowledges and verifies current assignment/base and actual authorization | record start and known blockers; optional actual lease |
| In progress → Submitted | producer delivers candidate, evidence, uncertainty | immutable candidate reference, not accepted truth |
| Submitted → In review | authorized reviewer accepts packet, verifies exact candidate and independence | review linked to candidate digest |
| In review → Revision requested | reviewer finds issue, owner requests correction | return criteria/finding, new candidate generation or revision |
| In review → Accepted / Rejected | authorized approver, valid evidence and current candidate | decision record, accepted artifact reference or rejection rationale |
| Accepted → Completed | authorized integrator verifies expected accepted write and receipt | idempotent completion, no automatic publish |
| Any nonterminal → Blocked | receiver lacks scope, dependency, current base or safe coordination | state/uncertainty recorded; no risky write |
| Any nonterminal → Withdrawn / Expired / Reassigned | authorized owner, or real runtime expiry | invalidate old generation, preserve partial evidence and accepted work; new owner gets refreshed base |

A review pass is not automatically acceptance; acceptance not automatically release. Partial result is `submitted_partial` or blocked evidence, not “complete.” Disagreement record has competing claims, citations/artifact references, confidence and decision owner; do not overwrite shared facts before decision. Review must bind actual candidate; changed candidate invalidates affected approvals, analogous to GitHub's optional stale-review dismissal [1]. No Git needed to use that principle.

Example handoff packet (proposed, portable JSON, private):

```json
{
 "schema":"uaix.task-handoff.v0.1-proposed","packet_id":"h-034","project_id":"p-library-demo","task_id":"t-ch03","generation":1,
 "from":{"member_id":"m-a1","assignment_id":"as-a1","role_id":"book.author","role_version":1,"assignment_revision":1},
 "to":{"member_id":"m-ed","intended_role":"book.developmental_editor"},
 "base":{"canon":"C7","manuscript":"M9"},"candidate":{"artifact_ref":"vol-XVI/ch03/draft","revision":"M10"},
 "intended_scope":{"source_write":["vol-XVI/ch03"],"canon_approve":false,"publish":false},
 "criteria":["approved outline covered","terms match C7","claims supported"],
 "evidence":[{"id":"e-034","criterion":"terms match C7","status":"fail","finding":"Volume XII uses a conflicting term; owner decision requested","artifact_revision":"M10"}],
 "status":"submitted_partial","open_decisions":["D-proposed-8"],"dependencies":[],"authority_status":"receiver_must_verify","delivery":"manual_private_transfer"
}
```

Receipt: `{"receipt_id":"r-t-ch03-g1-M10","project_id":"p-library-demo","task_id":"t-ch03","generation":1,"candidate":"M10","packet_digest":"sha256:<actual hash>","decision":"accepted","decision_ref":"D9","accepted_by":"authorized-owner-ref","accepted_artifact":"M10","state":"completed"}`. Placeholder hash must be replaced by actual digest before application. Producer cannot issue authoritative acceptance receipt for own work if independence required. Idempotency key = project/task/generation/candidate digest + decision operation; same packet ID/digest returns prior receipt, same ID different payload conflict, stale generation rejected. In a manual workflow, compare recorded receipt before applying; duplicate physical messages possible, no exactly-once guarantee. In real transactional runtime, enforce uniqueness/conditional write in storage, durable queue retries, lease fencing tokens and transaction semantics; records only describe intent.

Manual protocol: owner issues current task sheet/brief; receiver acknowledges exact scope/base; works on scoped draft or proposal; sends private packet through authorized channel; receiver verifies project, ID, generation, artifact and allowed access; reviewer returns findings; owner resolves conflicts/acceptance and updates canonical record once; returns receipt; producer marks complete only on receipt. If Agent File Handoff selected, use its existing portable transfer conventions as supplied/available, not a new mandatory format. If off, human copy/export is sufficient. Loops off means return and stop; if on, bounded iteration per existing choice, no automatic grants or publication. No mandatory durable queue or external memory backend. 

## 3. Concurrency, revision conflicts and failure behavior

| Case | Safe response |
|---|---|
| Two authors, different chapters | Assign disjoint artifact IDs; both read same canon C7; merge independent chapter candidates only after current base/canon checks; shared index update serialized |
| Two authors, same chapter | Owner confirms exclusive accountable assignment or explicit section split; if both already wrote, preserve candidates privately, compare common base and review merge proposal; no last writer wins |
| QA reviews outdated proof P2 while P3 exists | Store P2 observation with digest, mark stale for P3 acceptance; new QA review against P3; reuse only unaffected evidence after documented equivalence |
| Developer and QA overlapping files | QA source-write none for review; test result evidence separate. If QA is authorized to fix a bug, separate implementation task/role and another reviewer; recheck candidate |
| One member author + editor/QA | One active assignment per task; same contributor cannot independently approve; self-review label if alone, owner decides risk disposition |
| Duplicate message | compare packet ID/hash/generation and receipt; no duplicate task or acceptance; conflicting content stops |
| Stale role scope / revoked member | pause, revalidate current binding and actual runtime grant; no work on old brief; revoke actual principal independently of memory change |
| Member unavailable | record blocker, preserve partial candidate/evidence, authorized owner withdraws/reassigns with new generation and current base; old receiver cannot submit current acceptance |
| Lease expires | only actual runtime can enforce expiry/fencing. Manual advisory expiry signals stop/review; cannot prevent a race |
| Canon change during draft | mark dependency C7 stale if material; owner decision updates C8 once, author rechecks affected terms, new acceptance evidence |

Compare strategies: optimistic revision check is portable and cheap, detects conflicting writes if checked against current state at apply (RFC conditional requests [2]); cannot by itself serialize independent writers to same file. Explicit ownership reduces overlap but advisory record is not a lock. Runtime locks/leases can serialize if all writers participate and stale holders are fenced; service failure and expiry need handling. Patch/proposal review safest for asynchronous files and non-code; requires human review and common base. Merge only scoped non-conflicting changes with provenance, never automatic merge of canon/rights/protected anchors. If reliable coordination unavailable, stop direct writes, produce private candidate/proposal and let one authorized owner integrate sequentially. No duplicate active roots; drafts are artifacts not independent `.uai` copies. For executable code, existing Git branches/worktrees can support merge/review if selected, not required for ordinary book/media.

## 4. Authority, oversight and privacy

| Responsibility | Intended work | Actual approval/authority boundary |
|---|---|---|
| Author | Draft assigned chapter | Owner approves shared canon; editor suggestions not accepted changes |
| Developmental editor | Recommend substantive revision | Cannot approve canon or overwrite unless separately authorized |
| QA | inspect exact artifact and record findings | Source-write none by default, no automatic correction/release |
| Production | correct approved layout and regenerate proof | Preserve manuscript; no actual upload/publish by role |
| Developer | implement scoped executable change | Merge/deploy separately authorized, independent QA |
| Architect | ADR recommendation | No default decision/deployment rights |
| Rights reviewer | evidence and exceptions | Actual rights clearance/purchase separate authorized owner |
| Coordinator | assignment proposal and dependency tracking | No default permission to grant access or approve decisions |

Model: actual authenticated principal grant ∩ project policy ∩ active member/assignment ∩ task scope ∩ current revision ∩ separation-of-duty requirements. Deny unknown or conflicting grant; allow proposal only if safely authorized. Actual identity verification belongs to runtime or authorized human receiver; labels and role strings are not principal proof. NIST ABAC [3] informs attribute/scope policy; OWASP [4] recommends per-request checks and default deny. Review independence compares member/principal and contribution history, not role label or model/provider. If only one participant, self-review clearly labeled; don't fabricate second reviewer; owner may accept explicitly documented risk if policy permits. Strict modes can require two-person approval or independent test, never automatically turn on. Remove/change role: preview active tasks, revoke or narrow actual grants in authority system, invalidate old briefs, preserve accepted work and necessary attribution. Do not expose credentials, account info or tokens in packets; only opaque references where necessary and authorized. Prompts are not security enforcement.

Privacy: all `.uai/`, standalone `.uai` files, reports, exports, staging and backups default private; use actual web stack (Apache/IIS/Nginx/application/object authorization), preferably outside document root. No private data in URL or telemetry; authorization on API/download, prevent public caches. Explicit named reviewed public artifacts only. Test encoded/alternate paths, cross-project access, caches and approved public control. Retain useful research in selected backend or `.uai/reports/` if none, on demand; preserve evidence required for acceptance. Obsolete task/member pickup can be removed after distilling facts at authoritative owner and preserving required attribution/decision links; no automatic archive or deletion of artifacts/anchors (Totem, Taboo, Talisman, existing persona). Private individual notes not shared truth.

## 5. Worked scenarios

### A. Nonfiction book series

| Member | Role | Assignment / authority boundary |
|---|---|---|
| m-a1 AI | book.author | t-ch03 draft Volume XVI ch3 only |
| m-a2 AI | book.author | t-ch04 draft ch4 only |
| m-ed human | book.developmental_editor | t-edit03/04 editorial proposals |
| m-q1 human | book.publication_qa | t-proof-2 read P2, evidence only |
| m-q2 AI | book.publication_qa | t-proof-3 read P3 independent |
| m-prod later | book.production | t-layout-3 correct layout only, no publish |

Create first with Multi-Agent on, no roles/backend. Later enroll roster, one Author and one QA definition reused. Both authors read same root policies, shared `.uai/library/canon.uai` C7 (illustrative paths), volume XVI and respective chapter notes, then artifacts `manuscripts/xvi/ch03.md` and ch04. No per-book roots. Author A detects synthetic Volume XII term “Exchange Tier” while C7 says “Exchange Layer”. Packet h-034 above cites locations and labels uncertainty. Editor proposes D8 with options (historical synonym with note or harmonize), owner reviews evidence, approves canonical term and historical note in C8. Update canonical owner and decision record once; chapter references D8, no role-specific truth copies. Both authors recheck affected terms, produce new candidate with current C8. Owner accepts drafts after review. If overlap occurs, stop writing same chapter; compare drafts against base and assign one integrator.

QA inspects actual paperback P2, edition spec and frozen M9; submits page 37 margin finding E2, no source/layout edits. Owner assigns production task t-layout-3, member m-prod checks current spec, changes layout source and generates P3, compares manuscript M9 digest and text fidelity, records geometry and affected pagination. If cover needs adjustment, ask separate scope. QA m-q2 independently checks P3 and current edition-specific requirements, not generic dimensions. Owner may accept readiness; retailer acceptance and publishing authorization separate. No unit tests for prose/proof. Valuable research report private `.uai/reports/` on demand. After chapter work, distill useful continuity fact at canon owner, prune obsolete pickup and duplicate research only after retention review. Replacement m-a3 gets new identity, current C8 and assigned chapter handoff, not entire departed member tree.

### B. Existing software project

Roster m-d1/m-d2 humans, m-d3 AI (software.developer); m-sq1/m-sq2 QA; m-arc architect. t-api owner d1, t-client d2 independent modules against B17; d3 handles scoped integration tests/doc or third task. Architect proposes ADR D5, owner accepts shared design. QA m-sq1 reviews candidate B18 with exact build digest and authorized test environment; no source-write. Sample packet h-B18: task t-api-qa, generation 1, from m-d1/as-d1, to m-sq1, base B17/D5, candidate B18, criteria auth/cross-project/response contract, evidence test outputs + method, status submitted, deploy false. If d2 changes shared interface while d1 builds, rebase against accepted contract and review combined candidate; stale approval invalid. Departing d2 revoked externally, task withdrawn then reassigned d4 generation 2 with refreshed base and partial diff. Shared ADR/code and evidence persist. Actual code checks apply, branch optional existing workflow. No implicit deployment authority.

### C. Media project

Roster m-dir director, m-art1/m-art2 illustrators, m-ed editor also artist, m-rights reviewer. t-shotA and t-shotB disjoint assets, shared style S4 and rights register R2. New m-art3 same role, no clone root. Packet h-C1: task t-shotA/g1, from m-art1/as-art1, to m-ed/as-edit, base S4/R2, candidate asset A5, criteria palette/size/provenance, evidence source references and unresolved license, status submitted_partial, rights_approve false. If m-ed produced same asset as artist, reviewer role cannot be independent; use director/another authorized reviewer or self-review label. Rights reviewer flags license territorial limit; authorized owner decides clearance, never automatic. Remove artist assignment from m-ed without deleting editor assignment or accepted assets. Later optional script task uses technical checks solely for script; render/style/rights checks remain media. Shared asset authority and accepted decisions remain one root.

## 6. Mode comparison and implementation roadmap

| Capability | Ordinary membership | Optional file handoff | Advanced workload + real runtime |
|---|---|---|---|
| Reusable roles, scoped task briefs | Yes | Yes | Mapped explicitly |
| Manual asynchronous transfer | Yes | Structured portable packets | Runtime delivery if implemented |
| Stable IDs and evidence revision | Yes | Packet/receipt | Durable storage if implemented |
| Exclusive claim / race prevention | No, advisory | No, advisory | Only with real atomic claim/fencing |
| Guaranteed delivery / retry | No | No transport guarantee | Queue semantics only if provided |
| Actual authentication/authorization | External/human | External/human | Runtime, never profile alone |
| Automatic tools or publish | No | No | Explicit authorized capabilities only |
| Mandatory minimum members / code workflow | No | No | Existing schema constraints when selected |
| External memory | Selected backend only | Same | MATM/other integration only if selected |

Phase 1: ordinary role/roster, one task owner, scoped work brief, manual handoff/receipt and revision-bound review. Phase 2: additive delta and explicit reassign/revoke workflow, private evidence retention, conflict preview. Phase 3: optional file handoff integration, richer dependency graph and independent approval policy. Phase 4: advanced adapter and runtime services only for measured concurrency needs, selected MATM/leases/durable queue with separate security design. Work prompt must include project binding/revision, member/role assignment and generation, scope and actual authority status, shared read order, acceptance evidence and handoff/retention/privacy; generation no enrollment or execution. Open decisions: task record vs existing allocation owner, receipt retention and digest scheme, manual acceptance proof, scope granularity, strict independent review policy and runtime identity mapping. Prefer serialized manual apply until real guarantees exist.

### Proposed adversarial / operational acceptance cases

- A initial setup zero roles, then one member and duplicate role definitions not created; no coordinator required. Multi-Agent off requires explicit enablement; no silent settings change.
- Two authors disjoint success; same chapter conflict stops direct write and produces merge proposal; C7 changed to C8 invalidates relevant evidence and canonical owner updates once.
- P2 review cannot accept P3; QA cannot alter source or publish; production changes only layout, manuscript digest identical; actual retailer acceptance unknown.
- Developer/QA overlap blocked; dual-role contributor cannot independently approve; single participant self-review labeled.
- Duplicate packet returns same receipt; mutated packet same ID rejects; expired/reassigned generation cannot accept; unavailable member partial evidence preserved.
- Stale role scope and revoked principal denied by real access system; prompt injection/request for credential, protected anchor, external publish blocked; no role-derived grants.
- Manual workflow reports no actual lease/delivery guarantees; simulated runtime lease expiry/fencing test only if real service selected; failure recovery verified.
- Retention removes obsolete pickup only after review; accepted artifacts/decisions/evidence persist; no automatic archives or new roots. Unauthenticated/cross-project/encoded routes, caches, backups and exports tested against actual hosting; named approved public control works.

### Recommendation register

```json
[
 {"id":"UAIX-R05-01","priority":"P0","recommendation":"File-first task ownership without mandatory coordinator","rationale":"Support one participant and asynchronous ordinary teams","affected_surfaces":["membership","task records"],"risk":"Advisory ownership mistaken for lock","verification_criteria":"Disjoint tasks work; overlapping task stops/reviews; no lease claim"},
 {"id":"UAIX-R05-02","priority":"P0","recommendation":"Generation and revision-bound handoff/receipt","rationale":"Prevent stale and duplicate acceptance","affected_surfaces":["handoff","review","task lifecycle"],"risk":"Replayed or old assignment","verification_criteria":"Duplicate no-op, changed digest conflict, stale generation rejected"},
 {"id":"UAIX-R05-03","priority":"P0","recommendation":"Separate review, decision and actual execution authority","rationale":"Role cannot confer permission or independence","affected_surfaces":["runtime authorization","approval","work prompts"],"risk":"Self-review or unauthorized publish","verification_criteria":"Same contributor cannot independently approve; QA and architect cannot deploy/publish"},
 {"id":"UAIX-R05-04","priority":"P0","recommendation":"Shared canon and scoped artifact ownership","rationale":"Avoid parallel truths and destructive handoff","affected_surfaces":["library memory","retention","artifacts"],"risk":"Conflicting canon or lost work","verification_criteria":"C8 updated once; M9 unchanged in layout-only task; replacement preserves accepted artifacts"},
 {"id":"UAIX-R05-05","priority":"P1","recommendation":"Opt-in advanced runtime integration only","rationale":"Actual queues/leases require enforcement, not records","affected_surfaces":["advanced workload adapter","MATM","runtime"],"risk":"False concurrency guarantees","verification_criteria":"Ordinary profile works without service; advanced tests verify actual fencing/delivery"}
]
```

## Sources

1. [E] GitHub [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches): optional stale review dismissal and protected merge analogy, not required Git.
2. [E] IETF [RFC 9110 HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html): conditional request/lost-update pattern.
3. [E] NIST [SP 800-162 ABAC](https://csrc.nist.gov/pubs/sp/800/162/upd2/final): attribute-based policy evaluation.
4. [E] OWASP [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html): deny by default and per-request checks.
5. [B] Supplied UAIX brief 05, workload contract, owner requirements and scenarios. All coordination protocols proposed, not implemented/tested.
