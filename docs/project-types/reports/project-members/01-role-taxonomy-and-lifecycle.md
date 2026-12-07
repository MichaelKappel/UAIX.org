# UAIX research 01 — Role taxonomy, member identity and onboarding lifecycle

## Decision summary

**Recommendation:** introduce a lightweight, optional project-membership profile, separate from the advanced workload profile. Create remains role-neutral, including when Multi-Agent is enabled. On an existing project, distinguish defining a reusable role, registering a human or AI participant, and binding a role to that participant. A work prompt is a read-only composition operation, not an enrollment or grant. Use many-to-many versioned assignments, explicit active task roles and externally enforced authorization. Book-first discovery is recommended, but not a mandatory book team.

**Evidence convention:** [B] is the supplied assignment baseline; [E] is public evidence retrieved December 6, 2026; [P] is a proposed design or test. Examples are synthetic. No source code, runtime behavior or deployment was inspected or tested. The owner requirements are preserved. All new paths and identifiers below are provisional, not UAI-1 v1.0 requirements.

## 1. Alternatives and entity model

| Approach | Benefits | Costs / conclusion |
|---|---|---|
| One role per agent record | Simple form | Duplicate definitions, excludes multi-role humans, conflates identity; reject |
| Global catalog only | Easy translations and discovery | Cannot represent project-specific functions; use as seed library, not authority |
| Versioned project role templates + bindings | Reuse, scoped custom roles, auditability | Requires reference validation and migration; preferred |
| Extend advanced roster directly | Reuses existing vocabulary | [B] minimum two entries, required write scope and runtime-oriented fields conflict with single/read-only members; keep separate |

[P] Entities and cardinalities:

| Entity | Stable identity and relationships | Lifecycle / invariants |
|---|---|---|
| Project | `project_id`, 1 → 0..N roles, members, tasks | Bound to one authoritative `.uai/` root; copy/import cannot silently mint identity |
| Role definition | `role_id`, 1 → 1..N versions | Stable semantic function, not a grant; draft/active/retired |
| Role version | `(role_id, version)` | Immutable approved guidance; label localization independent; versions can coexist |
| Member | `member_id`, kind human/ai | Registered/active/suspended/retired; duplicate display names allowed; never recycle ID |
| Assignment | `assignment_id`, one member + one role version | Many-to-many overall; scope, status, revision; unique active member-role binding unless explicit disjoint-scope policy |
| Session/instance | `session_id` ephemeral, 0..N per member | Optional runtime correlation and expiry; not another member |
| Credential principal | Opaque external reference, optional 0..N per member | Resolved only by actual identity system; no secrets in memory or exports; no identity proof by label |
| Task | `task_id`, 0..1 current accountable member + selected assignment; 0..N collaborators | Immutable assignment generation per claim; artifact revision and criteria; reassignment increments generation |
| Approval | `approval_id`, task/decision + subject revision + approver identity | Independent where required, expires on relevant revision/scope change; never inferred from role |
| Evidence | `evidence_id`, task + artifact digest + producing member | Observation, method, status, location; retained according to evidence policy, not automatically canon |

IDs should be opaque, project-bound, generated once (UUID or equivalent); semantic role IDs use a lowercase namespaced slug such as `book.author`. A custom definition can use `custom.<stable-id>` and derive from a catalog template without globally registering a new role. Localized names can change without changing IDs. A person is not necessarily a login: a manually registered participant can receive an advisory brief without verified runtime identity. A runtime must authenticate and map the actual principal separately. AI agents may share a provider or model without becoming the same member. A shared service account must not be treated as proof of independent review.

[E] NISO CRediT allows multiple contributor roles per person and multiple people per role [1]. It is an attribution taxonomy rather than authorization; adopt its relationship pattern, not its research-only categories. NIST ABAC [2] supports subject/object/action/environment policy evaluation; this motivates bounded task grants, not a claim that UAIX implements ABAC.

## 2. Role catalog (36 reusable templates)

[P] IDs below are seeds. `R → W` describes intended reads and candidate outputs, not permissions. All roles may read only relevant authorized shared policies; all writes require actual authorization, never include protected anchors, and are limited to assigned artifacts or proposals/evidence. `Evidence` includes revision, method, findings and outstanding issues. “Review only” permits findings in a separate evidence location, not source edits. Domain compatibility is a discovery hint, not a rigid gate.

| Stable ID / label | Responsibilities; inputs → outputs | Normal R → W scope | Verification / boundary | Compatible types |
|---|---|---|---|---|
| `common.coordinator` / Coordinator | Align dependencies; backlog → allocation proposal | Task index → task proposals | Check ownership/dependencies; not supervisor by default | All |
| `common.architect` / Architect | Design alternatives; constraints → decision proposal | Shared constraints → design proposal | Tradeoffs, feasibility; no automatic approval/deploy | All complex projects |
| `common.qa` / Quality reviewer | Evaluate acceptance; artifact + criteria → findings | Assigned artifact → evidence | Independent revision-bound checks; no source changes | All |
| `common.researcher` / Researcher | Investigate question; brief + sources → cited report | Sources → report/evidence | Provenance and uncertainty; no automatic truth promotion | All |
| `common.steward` / Knowledge steward | Consolidate approved facts; decisions → memory update proposal | Shared memory → scoped correction proposal | Deduplicate and trace authority; no unilateral protected edits | All |
| `common.accessibility` / Accessibility reviewer | Evaluate access; artifact + audience → issues | Artifact → evidence | Relevant accessibility checks, manual review; no certification claims | Web, books, media, education |
| `book.author` / Author | Draft assigned text; canon + outline → chapter draft | Library + volume/chapter → assigned manuscript | Verify terms, references, argument; propose canon changes only | Books, fiction, nonfiction |
| `book.researcher` / Book researcher | Collect source material; chapter question → cited notes | Canon + sources → report | Check source reliability, rights; don't alter manuscript | Books, publishing |
| `book.developmental_editor` / Developmental editor | Improve structure and reasoning; draft → editorial memo | Volume outline + chapter → comments/proposal | Check audience/structure; no cross-volume canon authority | Books |
| `book.continuity` / Canon and continuity reviewer | Reconcile across volumes; canon + texts → discrepancy proposal | Library + relevant volumes → findings | Cite conflicting passages; owner approves canon | Series, fiction, nonfiction |
| `book.copyeditor` / Copyeditor | Improve language/style; draft + guide → tracked edits | Assigned text → proposed copy edits | Compare meaning and terminology; no substantive rewrite by default | Books, articles |
| `book.proofreader` / Proofreader | Detect final errors; frozen text/proof → correction list | Edition proof → findings | Page references and source comparison; no redesign | Publishing |
| `book.translator` / Translator | Translate scoped text; source + glossary → target draft | Source chapter + canon → target-language artifact | Fidelity, terminology, locale; source remains authoritative | Translation, books |
| `book.librarian` / Series librarian | Maintain index, links, edition relationships; approved decisions → index proposal | Library + metadata → index/approved updates | Check unique IDs, links; not canon approver by default | Series, publishing |
| `book.illustrator` / Book illustrator | Produce interior/cover art; brief + style → assets | Style/rights + assigned spread → asset candidates | Dimensions, rights, visual continuity; no upload or text rewrite | Books, illustration |
| `book.production` / Publishing production specialist | Format editions; frozen text + spec → layout/proof | Manuscript + edition spec → layout/derived files | Check current retailer spec, text fidelity; no publish by role | Publishing |
| `book.publication_qa` / Publication QA | Inspect actual edition files; proof + spec → defect report | Proof/source/spec → evidence | Page geometry, content, render; not layout correction or retailer approval | Publishing |
| `software.developer` / Developer | Implement issue; design + repo → scoped patch | Relevant code → authorized code/test files | Build/test relevant scope; no deployment by role | Software, executable engineering |
| `software.architect` / Software architect | Design system boundaries; requirements → ADR proposal | Relevant architecture → proposals | Security, alternatives, interfaces; no implicit merge | Software |
| `software.qa` / Software QA | Independently test candidate; criteria + build → evidence | Candidate/test environment → review evidence | Reproducible tests with commit/build; no implementation edit | Software |
| `software.security` / Security reviewer | Threat model; design/code → findings | Approved scope → evidence | Reproduce safely; no credential disclosure or unsolicited exploit | Software, executable systems |
| `software.release` / Release preparer | Assemble candidate; changelog + build → release bundle | Candidate → staging bundle | Provenance, hashes, rollback plan; no deploy authority | Software |
| `engineering.designer` / Engineering designer | Design physical/system solution; constraints → drawings/specs | Requirements → design artifacts | Relevant standards and tolerances; no safety sign-off by role | Engineering |
| `media.director` / Director | Define creative direction; story + style → briefs | Shared creative direction → proposed shot briefs | Continuity, budget constraints; not rights clearance | Film, art, video |
| `media.artist` / Artist or illustrator | Create visual assets; brief → source assets | Style + shot scope → assigned assets | Style, resolution, source provenance; no rights approval | Art, media |
| `media.editor` / Media editor | Assemble sequence; footage → edit | Assigned clips → timeline/export | Audio/visual sync, continuity; preserve originals | Video, audio |
| `media.audio` / Audio specialist | Record/mix; script + stems → audio | Assigned tracks → stems/mix | Levels per delivery spec, intelligibility, rights | Music, film |
| `media.rights` / Rights reviewer | Check licenses/releases; asset register → exceptions | Rights evidence → review report | Territory, media, term, provenance; no license purchase/clearance by role | Media, publishing |
| `research.investigator` / Investigator | Collect/analyze; question + protocol → results | Approved data → analysis artifacts | Trace methods, uncertainty; no fabricated data | Research |
| `research.methodologist` / Methodologist | Design method; hypothesis → protocol proposal | Literature + design → method proposal | Bias, validity, ethics; no approval by role | Research, evaluation |
| `research.evidence_reviewer` / Evidence reviewer | Evaluate claims; sources + findings → appraisal | Data/report → evidence | Claim-source mapping, quality; no data mutation | Research, policy |
| `research.replication` / Replication reviewer | Reproduce results; method + data → independent results | Authorized data → replication report | Record deviations/environment; no false independent label | Research |
| `education.curriculum` / Curriculum designer | Design learning sequence; goals → lessons | Standards/audience → curriculum draft | Alignment and accessibility; no accreditation claim | Education |
| `education.instructor` / Instructor | Deliver lessons; curriculum → activities/feedback | Assigned materials → feedback | Learning evidence, privacy; no automatic student-data access | Education |
| `business.analyst` / Business analyst | Study needs; constraints/data → options | Approved business data → proposal | Assumptions, sensitivity, validation; no spend authority | Business, operations |
| `business.operations` / Operations specialist | Prepare workflow; policy + task → procedure | Assigned process → procedure draft | Controls, exceptions, owner review; no payments | Business, general |

There are 36 entries including engineering designer. `common.qa` specializes into publication/software/research QA through explicit domain playbooks, not hidden behavior based on label. `common.architect` is not synonymous with code. Education review can initially use `common.qa` with learning-objective checks. Recommended MVP: author, book researcher, developmental editor, continuity reviewer, copyeditor, proofreader, translator, librarian, illustrator, production, publication QA, common researcher/QA, developer, architect, media artist and rights reviewer. Show compatible top choices only after selecting an existing project; expand search by domain, with “all roles” and custom. Never add all catalog entries to every project.

## 3. Lifecycle and state transitions

| Operation | Preconditions and confirmation | Changes / replay semantics |
|---|---|---|
| Create | Project purpose and choices; optional Multi-Agent | Shared memory only; no role picker, invented member, default architect or coordinator. Replay same operation returns existing plan; conflicting identity fails |
| Enable Multi-Agent | Existing bound project, explicit owner decision | Change only behavior setting; no roster member. If unknown, inspect user-provided context or create advisory plan, not a presumed existing setup |
| Define role (Add Agent Type) | Multi-Agent enabled, authorized configuration owner | Instantiate or define reusable version; no member. Same ID/version/content is no-op; different content conflict |
| Register member | Existing project, kind, stable ID, optional role | Add minimal member and optional separately previewed assignment; same operation ID returns receipt, not another participant |
| Assign/change role | Existing active member + role version; review scope | Bind or supersede assignment; do not alter actual access; outstanding tasks flagged for revalidation |
| Update Existing Setup | Bound base revision; user selects targeted update | No general update implicitly enables Multi-Agent, changes roles, memory backend or existing persona |
| Revise definition | Review diff and affected members/tasks | New immutable version; existing assignments pinned; explicit migration, with active tasks reevaluated |
| Suspend/remove/reassign | Authorized actor; show open work and evidence | Revoke or request external revocation; pause/reassign tasks with generation change; preserve accepted work; prune obsolete private guidance |
| Generate Work Prompt | Existing context and member + one active assignment, or explicit unbound role template | Read-only output; no roster/config write; unbound is labeled advisory and grants nothing |

A project can remain with empty roster indefinitely. First member may be any role or no role; last member removal leaves collaboration enabled unless owner separately disables it. Disabling should flag active tasks and require review of pending assignments, not delete work. Retire a role with active assignments only after migration/suspension decision. Repeated enrollment requires explicit new identity; same role is normal. Duplicate names cause a disambiguation hint, not auto-merge. Configuration plans and application receipts must be distinguished.

## 4. Authority model

RBAC alone is attractive for mapping job functions to operations but cannot express chapter ownership, immutable proof revision, separation of duties or time-bound assignment without role explosion. Use a hybrid: role guidance defines intended action categories, assignment limits scope, task further narrows it, project policy forbids actions, and authenticated runtime/authorized human verifies actual access. Effective allow = explicit actual grant AND active project/member/assignment AND matching task scope/revision AND approval constraints AND no policy deny. Unknown means advisory/proposal only. Role guidance can never broaden a grant. Separate artifact-read, source-write, evidence-write, canon-approve, release/publish, and membership-admin operations. A reviewer's source-write set may be empty. A member acting as author cannot become independent by selecting their QA role; compare stable member/principal and contributor provenance, not role label. If no independent reviewer, record self-review explicitly and request owner disposition. Protected Totem, Taboo, Talisman and persona source are excluded from ordinary member operations.

## 5. Concrete proposed records and scenarios

```json
{
  "profile":"uaix.project-membership.v0.1-proposed",
  "project_id":"p-library-demo",
  "roles":[{"role_id":"book.author","version":1,"label":"Author","guidance_ref":"book-author-v1","actions":["draft","propose_canon_change"]},{"role_id":"book.publication_qa","version":1,"label":"Publication QA","actions":["inspect","submit_evidence"]}]
}
```

```json
{
  "project_id":"p-library-demo",
  "members":[{"member_id":"m-a1","kind":"ai","label":"Author A","status":"active"},{"member_id":"m-a2","kind":"ai","label":"Author B","status":"active"},{"member_id":"m-q1","kind":"human","label":"Proof reviewer","status":"active"}],
  "assignments":[{"assignment_id":"as-a1","member_id":"m-a1","role_id":"book.author","role_version":1,"scope":["vol-XVI/ch03"],"status":"active"},{"assignment_id":"as-a2","member_id":"m-a2","role_id":"book.author","role_version":1,"scope":["vol-XVI/ch04"],"status":"active"},{"assignment_id":"as-q1","member_id":"m-q1","role_id":"book.publication_qa","role_version":1,"scope":["vol-XVI/paperback"],"status":"active"}]
}
```

A: create with no backend, Multi-Agent true, empty roster. Register above plus `m-ed` human developmental editor, `m-q2` AI publication QA and later `m-prod` production. Shared library canon and volume/chapter indices are canonical owners; manuscript remains artifact. Author A/B share canon revision C7 but write separate chapters; divergent terminology goes to owner decision D8, then shared glossary updated once. QA reads proof revision P2 and submits findings; production receives layout-only task, checks prose source unchanged and proof P3; QA re-reviews. Editor proposes substantive revisions, owner alone accepts canon. Retain valuable evidence privately under `.uai/reports/`; do not auto-load. Replacement author `m-a3` inherits task scope by new assignment and handoff, not identity.

B: `m-d1`, `m-d2` humans, `m-d3` AI all `software.developer`; `m-sq1`, `m-sq2` QA; `m-arc` architect. Assign D1 API and D2 client changes, D3 documentation or third scoped code task; QA verifies exact release candidate independent of implementers. Architect submits ADR, owner decides. Retire D2, revoke runtime credentials separately, reassign task to D4 with current base, preserve accepted commits/decisions. Code checks apply only here or to executable subscopes.

C: `m-dir`, `m-art1`, `m-art2`, `m-ed`, `m-rights`; `m-ed` also receives a `media.artist` assignment scoped to a distinct shot. New illustrator uses same role and shared style/asset register; no new root. Rights reviewer records findings and escalates actual rights approval. Remove illustrator assignment without deleting assets; later script gets scoped technical tests only. No Git requirement for illustrations or prose.

## 6. Integration, release and open decisions

[B] existing advanced workload `uaix.multi-agent-workload.v1` with swarm-profile, roster, allocation, state-policy, recovery and receiver briefs remains intact, including its four workload classes. Do not map an ordinary empty/one-member/read-only roster into it. If advanced mode is explicitly chosen, create reviewed mapping to logical IDs and runtime principal references, validate its stricter schema, define canonical owner for overlapping fields and refuse lossy migrations; never auto-enable. Existing closed starter contract remains unchanged until a reviewed version transition; book workspace planning remains advisory. New role profile could live under `.uai/membership/` as optional records; no second active root.

Phases: (1) approve IDs, semantics, lifecycle and role-neutral initial setup tests; (2) local project context + catalog/roster delta preview, private storage; (3) separate work prompt and independent review tests; (4) custom roles, version migration and domain expansion; (5) explicit advanced adapter if justified. Unresolved: exact canonical profile name/version, whether to allow duplicate role bindings on disjoint scopes, owner identification mechanism for offline projects, ID migration, localization governance and retention schedule. Default: one active binding per role per member with scope list; no implicit grant; manual reviewer confirmation when no runtime.

### Proposed release checklist

- Create Multi-Agent off/on: no role controls or implicit members; shared config and protected anchors byte-identical except intended setup changes.
- Existing off/unknown: blocked enrollment or advisory template until explicit enablement/context; no side effect from URL.
- Empty, one and five QA members: no minimum, one definition, distinct IDs; repeated operation is no-op; same label not identity.
- One human/AI multi-role member: one selected assignment per task; self-review denied independent label; source read-only plus evidence output accepted.
- Role version change: no silent migration; revoked assignment cannot start work; accepted artifacts survive replacement/final removal.
- Book/media non-code: no branch or unit-test requirements; scope-specific proof/asset evidence; optional script alone has technical checks.
- Unauthorized read/write/publish attempts denied by real runtime including encoded alternate paths, APIs/caches/exports; no secrets in exported records; named public artifact only after explicit approval.
- Work prompt generation is read-only; private reports on demand; no per-member root or automatic archive.

### Recommendation register (proposed)

```json
[
 {"id":"UAIX-R01-01","priority":"P0","recommendation":"Separate membership from advanced workload","rationale":"Empty and read-only members conflict with advanced minima","affected_surfaces":["membership schema","setup"],"risk":"Duplicate authority if profiles overlap","verification_criteria":"No swarm files on ordinary enrollment; explicit adapter only"},
 {"id":"UAIX-R01-02","priority":"P0","recommendation":"Role-neutral Create; explicit later enrollment","rationale":"Shared setup must precede roles","affected_surfaces":["Create","Update","Add Member"],"risk":"Hidden defaults","verification_criteria":"No role field or member after Create with Multi-Agent on"},
 {"id":"UAIX-R01-03","priority":"P0","recommendation":"Stable IDs and pinned many-to-many assignments","rationale":"Reuse without impersonation","affected_surfaces":["catalog","roster","tasks"],"risk":"Stale role version","verification_criteria":"Five QA one definition; reassignment preserves provenance"},
 {"id":"UAIX-R01-04","priority":"P0","recommendation":"Runtime permission intersection and independent review","rationale":"Role is guidance, not grant","affected_surfaces":["authorization","work prompt","evidence"],"risk":"Self-review or privilege escalation","verification_criteria":"Unauthorized operations denied; same contributor cannot independently approve"},
 {"id":"UAIX-R01-05","priority":"P1","recommendation":"Book-first discoverable catalog with custom expansion","rationale":"Useful domain defaults without setup bloat","affected_surfaces":["catalog UI","playbooks"],"risk":"Over-specialized labels","verification_criteria":"Book and software QA outputs differ; custom role retains stable ID"}
]
```

## Sources

1. [E] NISO, [CRediT contributor roles](https://credit.niso.org/contributor-roles/) and [implementation guidance](https://credit.niso.org/implementing-credit/): many-to-many contribution attribution and contributor confirmation. Analogous, not authorization.
2. [E] NIST [SP 800-162, ABAC definition and considerations](https://csrc.nist.gov/pubs/sp/800/162/upd2/final): attributes and policy evaluation.
3. [E] OWASP [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html): default denial and authorization checks per request.
4. [B] UAIX research brief 01, supplied contract facts, owner requirements and scenarios A–C. No live UAIX implementation claim.
