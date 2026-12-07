# UAIX research 03 — Website information architecture, member setup UX and work prompt page

## Decision summary

Keep initial Create exactly role-neutral. Add a discoverable existing-project hub with three distinct actions: **Add role type** (reusable guidance), **Add project member** (human or AI identity), and **Assign role** (link identity to guidance). Place the everyday **Work prompt for an existing project** on its own page. Present locally supplied context as unverified until the receiving project validates it. Generate a private advisory delta preview, not a new project package or a grant. A public catalog can explain roles and link to templates without ever listing private project members.

[B] supplied brief/baseline; [E] public evidence retrieved 2026-12-06; [P] proposed route, UI and test. No actual UI, source or deployment tested. The current native PHP baseline and existing tools are as supplied. Routes below are illustrative, not claimed deployed. All owner requirements retained.

## 1. Information architecture and alternatives

| Alternative | Benefit | Drawback / recommendation |
|---|---|---|
| Put role picker in initial Setup URL Builder | One page, early visibility | Violates role-neutral Create; reject |
| One mega wizard for setup, roster, work | Fewer links | Ambiguous write effects, re-entry friction, private data leakage; reject |
| Existing-project hub + focused flows | Clear intent, deep-linkable public help, stable navigation | More routes, shared state component needed; preferred |
| Role catalog alone with downloadable instructions | Low implementation cost | No member binding, scope or targeted update; acceptable discovery only |

Proposed locale-aware navigation (`/{locale}/tools/…`, preserve existing slug conventions; translated titles, stable intent IDs):

| Page / proposed slug | Public title and description | Links/breadcrumbs |
|---|---|---|
| Existing `ai-memory-setup-url-builder/` [B] | AI Memory Setup URL Builder — plan new setup or existing update | Home > Tools > Setup; link existing-project hub below Create output, not in role fields |
| Existing `ai-memory-package-wizard/` [B] | AI Memory Package Wizard — generate setup planning package | Link to targeted membership delta, never add unreviewed files to closed starter |
| `existing-project/` | Existing project tools — continue a project without starting over | Home > Tools > Existing project; cards for update, members, work prompts |
| `project-member-types/` | Project roles — reusable guidance for people and AI agents | Home > Tools > Project roles; public role examples and filters, no private roster |
| `project-member-setup/` | Set up project members — add role, register member, assign role | Existing project > Members; action-specific stepper and preview |
| `project-member-update/` (or same form explicit intent) | Update a role or member — review changes to existing setup | Existing project > Members > Update; link from general Update |
| `existing-project-work-prompt/` | Work prompt for an existing project — scope today's task | Existing project > Work prompt; link from hub and member setup success |
| `independent-research-prompt/` or explicit separate mode | Independent research report — self-contained brief | Tools > Research prompt; no project binding prerequisite |

Prefer one member setup page with explicit action routes or intent selector, not five different components. Public link text: “Already set up a project? Manage members or create a work prompt.” After initial Create success: “Project setup is ready. If you enabled Multi-Agent, you can add people or AI agents later.” Do not show member roles during initial setup even if Multi-Agent checked. Existing general Update may offer a link “Update a project member or role instead”; never auto-select it. Name “Project role” for catalog, “Add role type (Agent Type)” as legacy discoverability alias; “member” encompasses human and AI; avoid persona/agent/provider confusion. Catalog landing uses domain filters and plain role cards, e.g. Publication QA: inspect proof, return findings, does not publish. Public URL may carry only non-sensitive locale/intent/public role seed, not private ID/name/path/task.

## 2. State and visibility matrix

| Intent / context | Visible | Block / output | Writes |
|---|---|---|---|
| Create, Multi-Agent off | Existing purpose/backend/behavior fields | Setup plan | No role or roster |
| Create, Multi-Agent on | Same controls, Multi-Agent summary | Ordinary setup plan; later link after completion | No role or invented member |
| Update, state off | Current settings summary, explicit enable control | If member path selected: enable first | Only explicitly confirmed settings |
| Update, state on | General update, link targeted member update | Scoped review of intended changes | No implicit role changes |
| Update, state unknown | Import/enter context or generic advisory | “Collaboration setting is not verified” | No claimed update |
| Add role type, on | Role picker/custom, scope/guidance, preview | Advisory role definition delta | No member unless separate action |
| Add member, on | Identity kind/label/ID, optional role | Member delta, optional separate assignment | No shared reset |
| Assign role, on | Existing member + role version + scope | Binding delta | No new identity |
| Change/suspend/remove | Member/assignment, active task/evidence impacts | Confirmation + targeted delta | No accepted artifact deletion |
| Any member operation, off | “Enable Multi-Agent for this existing project first” | Explicit enablement plan then continue after actual state checked | No silent enable |
| Any member operation, unknown/stale | Context picker, refresh/reimport, advisory template option | Bound apply disabled | No claimed enrollment |
| Work prompt, on + valid member | Context, role/member, task, scope, checks | Bound receiving brief | No config/roster writes |
| Work prompt, on + empty roster | Template-only or link add member | Explicit unbound advisory prompt | None |
| Work prompt, off/unknown | Generic unbound role guidance or ordinary work prompt; enable link only for enrollment | No claim of bound role/member | None |
| Independent research | Public/synthetic brief, question, deliverables, source policy | Fully self-contained report prompt | None |

Browser-only context cannot prove local directory existence or actual authorization. Context statuses: `none`, `manual_advisory`, `imported_snapshot`, `stale`, `receiver_verified` (only when actual authorized validation is available; imported file alone is not proof). Display “Imported snapshot, revision 13. The receiving project must confirm it is current.” A setup URL is a configuration recipe, not proof of project creation. No automatic local filesystem inspection, no fictional access to a user's directory. Manual project ID/description may enable advisory plans labeled unverified. For a mismatched ID, stop and offer reimport, not silently replace. If user explicitly chooses independent report, no private input fields required.

## 3. Member setup flow (wireframe and fields)

```text
Existing project > Members
[Choose project context]     Imported snapshot • revision 13 (unverified)
[Define role type] [Register member] [Assign role] [Update/remove]
Step 1 Context  >  2 Role/member  >  3 Scope  >  4 Review & export

Role type: Publication QA (book.publication_qa v1) [Change]
Member: ( ) Human  ( ) AI agent   Label [Reviewer B]
Stable member ID: [generated, copyable]   Existing role? [reuse v1]
Intended read: [Volume XVI paperback proof / manuscript reference]
Intended source write: [None]   Evidence output: [Task findings]
Approval owner: [Authorized project owner / unknown]
[Continue to review]

Review proposed changes (advisory, not applied)
 + member m-q2; + assignment as-q2; reuse Publication QA v1
 ~ membership roster/profile; unchanged shared library, backend, protected anchors
 No credentials or permission grants. [Change scope] [Copy plan] [Download JSON]
 [Open Work prompt]   [Register another member]
```

| Field | Required / default | Validation and rationale |
|---|---|---|
| Context source | Required for bound plan, manual/import/local explicit pick | Show project ID, revision, Multi-Agent, backend, behavior, source status; mismatch error “This plan belongs to a different project.” |
| Action | Required explicit | Define/attach role ≠ register person/agent ≠ assign to existing. Default none in member hub |
| Existing role | Required for binding, not identity-only registration | Search domain-compatible seeds then all; select stable ID/version, not translated label |
| Custom role | Optional | Name + purpose, responsibilities, inputs/outputs, boundaries, checks; generated `custom.<id>`; reject conflicting stable ID; no authority from description |
| Member kind | Required for registration | Human or AI agent, no provider/account/model required |
| Display label | Required plain text, reasonable max length | Duplicate label allowed with disambiguating ID; “A member with this name exists. Create another or select existing?” |
| Stable ID | Generated once, read-only normally | Existing select uses ID; duplicate operation replay no-op; same ID differing member error |
| Multiple assignments | Optional, add one at time | Separate scope/version per role; no blanket union; show affected active tasks |
| Responsibilities | Prefill role guidance; optional narrowing | Text cannot authorize actions; flag contradictions; custom notes untrusted |
| Read scope | Explicit logical resource refs; none/unknown safe | Validate project, volume/chapter/module, artifact availability; unknown → advisory |
| Source write | Default none | Separate evidence-write selector; review-only roles prevent source write without distinct authorized task/role |
| Review/approval owner | Required disposition for protected/external actions, otherwise unknown | “Role does not authorize approval. Confirm actual approver in receiving project.” No automatic owner/coordinator assignment |
| Preview | Required before export | Changed records, unchanged protected settings, warnings, base revision; no private URL |
| Export | Explicit click | Copy/download advisory JSON or text; after user review. “Downloaded is not applied.” No silent upload |

Use server-rendered accessible native controls for public shell and ordinary setup. Private context parsing and preview can be local JS; if JS unavailable, render a usable generic text template and explicit “Local import/preview needs JavaScript; no data was sent.” Do not fake working controls. If server submission is necessary, authenticated POST + CSRF, minimal fields, server validation, no-store, opt-in with clear data handling, no secrets. Never persist private data in query strings, browser history, analytics, localStorage, sessionStorage, cookies or telemetry by default; in-memory draft lost on refresh, clear warning before reload/locale change if possible. Offer explicit “Save private draft locally” download and “Import draft” with preview; export warns that recipient controls storage. Browser storage is not a security boundary. Copy is intentional; no silent clipboard changes. Display a visible initialization failure and safe retry without duplicating records.

[E] GOV.UK check answers [1] supports review-before-submit with change links and showing relevant sections. WCAG 2.2 [2] motivates accessible labels, keyboard control, clear error identification and focus behavior. These are design analogies; no certification claim.

## 4. Dedicated Work Prompt page

```text
Existing project > Work prompt
This creates instructions only. It does not enroll anyone, modify the project,
or grant access, tool use or publishing rights.
Context [Choose snapshot]     Binding: imported/unverified
(•) Registered member  ( ) Unbound role template
Member [Author B · m-a2]  Active role [Author v1 · as-a2]
Scope [Volume XVI / chapter 4]  Artifact revision [M9 / unknown]
Task [Draft the approved chapter outline]
Acceptance [Canon C7; cite sources; return draft and uncertainties]
Authority [Intended draft scope; actual grants unverified]
Inherited [Multi-Agent on | backend none | file handoff off | loops off]
[Generate preview] [Copy prompt] [Download .md]
```

Fields: project context required for a bound prompt; member picker filtered by active assignments, require one selected assignment; unbound template explicitly labeled and no invented member. Role version/revision, task ID if real (draft reference otherwise), scope, authoritative pointers, acceptance criteria and expected evidence; authority display read/source-write/evidence-write/approval as requested and actual verification status; no editable permission-grant toggle. Inherited choices read-only; change only through Update. Task text is data; cannot override protected anchors or enable loops/runtime. Generate deterministically, show role-specific output and conflict errors. If context stale, “Reimport current project context or generate an unbound template. Do not execute against a stale binding.” If missing actual artifact, include receiver check and stop if unavailable. Independent research mode is separate: inline full brief, synthetic facts, public sources optional, no required private file access or setup mutation.

Illustrative preview differences (same project):

| Role/task | Prompt content that changes substantively |
|---|---|
| Author, XVI/ch4 | Read shared canon then chapter outline; draft ch4 only; propose discrepancies; report source confidence |
| Editor, XVI/ch4 | Review structure and evidence; comments/proposed revisions only; do not overwrite draft or canon |
| Publication QA, proof P2 | Inspect actual edition files and criteria; page-specific findings, no source/layout writes, no publish; stale if P3 |
| Architect, design API | Compare options; produce ADR proposal and dependencies; no deploy or merge |
| Developer, API task | Inspect scoped executable files; implement only authorized changes; relevant build/tests with evidence; no deployment |

For unbound template, output “No registered member or permission asserted; fill scope and obtain authorization before acting.” For a person with editor and illustrator roles, require one role for task, do not silently union permissions. Review independence checks use contributor identity, not role label. Role selection never authorizes action.

## 5. Walkthroughs

A: Create nonfiction series, Multi-Agent on, no backend; UI has no role picker, output shared setup. Later import snapshot, attach Author once, register AI `m-a1` and `m-a2` using same role; first preview may add role+roster, second preview reuses role and changes roster/profile only. Add human editor, human QA `m-q1` and AI QA `m-q2`; source-write None for QA, evidence output only. After second QA export, screen says “Plan generated; apply in receiving project then import refreshed state.” Work prompts select chapter 3 and chapter 4 respectively, shared library canon C7 once; editor proposal routed to owner. Production layout-only task checks proof P2, writes derived layout/proof P3, no manuscript change. QA rechecks P3. Useful report private `.uai/reports/`, on-demand. No Git/code controls for non-code.

B: Import existing software project, on; show 3 developers, 2 QA, architect, no default coordinator. Register replacement developer after suspension of old one; preview impacted tasks and external access revocation reminder; accepted design/code unchanged. Read-only QA work prompt verifies candidate build, architect prompt writes proposal, developer scoped code prompt includes appropriate tests. Worktree field optional only when actual code workflow supports it. A general Update cannot accidentally change backend or assign role.

C: Media project director, two illustrators, editor, rights reviewer; editor also artist. Select member and active assignment explicitly. Custom role “Color continuity reviewer” derives from common QA, no new global type. New illustrator reuses style references, no root clone. Remove one assignment: other remains, no accepted assets deleted, rights evidence not clearance. Later automation script enables technical checks only in task executable scope. On mobile, single-column stepper, summary cards with expand/change, sticky controls must not obscure focus, native select/search, no horizontal dependency on table; preview scrolls with clear download. No private roster on public catalog.

Locale plan: use existing English, French, Spanish, Chinese locale routes (actual locale codes to be confirmed by integrator). Stable role/intent/error IDs independent of translated strings; maintain glossary for project/member/role/assignment/authority, human-review translations and fallback visibly, no English-only error path. Example labels: Project role / Rôle du projet / Rol del proyecto / 项目角色; Project member / Membre du projet / Miembro del proyecto / 项目成员. Validate accented/CJK labels with unchanged IDs, no mixed-direction assumptions. Language switch must not send private context in URL; confirm if unsaved local draft will be lost. Accessibility: fieldset/legend, explicit labels, error summary focus + field errors, live status for preview, native keyboard actions, visible focus, contrast/reflow/target size WCAG 2.2 AA, screen-reader accessible change links. No reliance on color, placeholder or icon alone.

## 6. Proposed browser acceptance scripts and boundaries

Run in all four locales at desktop and mobile, server-rendered and after hydration, with JS disabled/failure case separately. Evidence includes DOM controls/screenshots, keyboard and screen reader observations, actual downloaded text/JSON diff, network/storage/URL inspection, no claim of execution here.

| ID / steps | Expected result / evidence |
|---|---|
| UX01 open Create, toggle Multi-Agent off/on | No role/member controls in DOM or output; only existing settings; compare starter inventory |
| UX02 open Update with off, choose Add member | explicit enable confirmation; cancel returns unchanged; after reviewed enable import new state; no automatic role |
| UX03 import malformed/unknown/stale project | accessible error, no bound output; manual template marked advisory; no claim local files read |
| UX04 attach role then register two QA with same label | one role definition, distinct IDs; repeat same operation no duplicate; explicit “select existing” path |
| UX05 source-write none; add evidence scope | valid review plan; unauthorized source-write/publish request blocked or marked proposal-only; no credential fields |
| UX06 choose one person two roles, switch active assignment | preview purpose, scope, allowed/forbidden operations and checks change; independence unchanged |
| UX07 generate work prompt; compare editor/author/QA same task | outputs semantically differ, not just label; no membership/config change; download content matches preview |
| UX08 existing update preview, cancel, refresh | diff limited to intended paths; cancel no mutation; unsaved draft clears with warning; explicit save/import works |
| UX09 use private marker in label/task/path | absent from URL/history/referrer/network/analytics/storage by default; inspect export only after explicit action |
| UX10 keyboard tab, errors, language, narrow viewport | focus logical, errors spoken, no clipping; localized strings; accessible file chooser/copy/download |
| UX11 forced JS/init error | meaningful server shell and visible error, safe retry; HTTP 200 alone not success |
| UX12 inspect actual server/API/cache/private exports/backups and named public control | unauthorized requests fail without body leak; encoded aliases and cross-project denied; public control only named approved artifact |
| UX13 custom role / remove last assignment | stable custom ID, no role grants, accepted artifacts intact; Multi-Agent stays on |
| UX14 independent research mode | complete standalone prompt with no private prerequisites; no setup or role enrollment |

Data boundaries: public catalog/versioned translations read-only, no project data. Local context parser validates schema and labels; deterministic composer consumes normalized typed inputs, never executes imported text. Advisory exporter exact preview. If later authenticated receiver service is added, explicit apply operation with project binding/base digest, actual permission checks, conflict preview, receipt; no invented API endpoints. Closed starter v0.1 remains intact; advanced workload v1 separate (its two-entry/required-write constraints unsuitable for ordinary membership). Separate package version only after reviewed validation transition.

## 7. Phased release and decisions

MVP: public role catalog + role-neutral Create, existing-project hub, local import/manual advisory context, three action types, book-first role seeds, private preview/export and standalone work page, four-locale server baseline/accessible controls. Then targeted receiver apply/recovery and role version migrations, richer domain filters, task/approval evidence and optional advanced adapter. Prioritize no silent writes and privacy over polished member dashboard. Open decisions: exact localized slugs, local-only vs authenticated receiver integration, canonical snapshot and delta format/version, how to prove current project state, persistence opt-in policy, translated custom role handling and supported browser matrix. Do not treat a preview/download as live application.

### Recommendation register

```json
[
 {"id":"UAIX-R03-01","priority":"P0","recommendation":"Separate Create from role/member setup","rationale":"Preserve role-neutral project creation","affected_surfaces":["Setup URL Builder","Package Wizard","navigation"],"risk":"Hidden role defaults","verification_criteria":"UX01 and UX02 pass in four locales"},
 {"id":"UAIX-R03-02","priority":"P0","recommendation":"Context status and explicit additive review","rationale":"Browser snapshot is not verified project state","affected_surfaces":["member setup","update preview"],"risk":"False application or destructive update","verification_criteria":"UX03, UX04, UX08; changed paths scoped"},
 {"id":"UAIX-R03-03","priority":"P0","recommendation":"Dedicated read-only work prompt page","rationale":"Daily work does not enroll or grant","affected_surfaces":["composer","existing-project hub"],"risk":"Semantic role labels only","verification_criteria":"UX06, UX07, UX14 compare actual downloads"},
 {"id":"UAIX-R03-04","priority":"P0","recommendation":"Private local context and verified access controls","rationale":"Avoid URL, cache and export disclosure","affected_surfaces":["browser storage","HTTP","download"],"risk":"Sensitive telemetry or alternate path leak","verification_criteria":"UX09 and UX12 no disclosure"},
 {"id":"UAIX-R03-05","priority":"P1","recommendation":"Accessible localized catalog and forms","rationale":"Human and AI users need discoverable usable tools","affected_surfaces":["PHP rendering","translations","mobile"],"risk":"Hydration-only invisible controls","verification_criteria":"UX10 and UX11 in all locales and viewport classes"}
]
```

## Sources

1. [E] GOV.UK Design System [Check answers](https://design-system.service.gov.uk/patterns/check-answers/): review and change pattern.
2. [E] W3C [WCAG 2.2](https://www.w3.org/TR/2023/REC-WCAG22-20231005/): keyboard, focus, labels, errors and reflow requirements; target AA, not asserted compliance.
3. [E] OWASP [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html): deny by default and check all requests.
4. [B] Supplied UAIX brief 03, existing Setup URL Builder/Package Wizard, advanced workload/closed package facts and acceptance scenarios. Routes above are proposals, not observed live pages.
