# Project member expansion — integrated research strategy

Deployment 2026.12.06.11 • proposed design and ordered implementation plan. No member setup, role-aware work composer or membership validator implemented in this research-intake release.

## Core strategy

Establish shared project memory first. Then, for an existing Multi-Agent project, define reusable roles, register humans or AI participants, bind roles to members and create separate work prompts. All persistent authority stays in the one root `.uai/`; role instructions are reusable guidance, not permissions.

## Reconciled recommendations

### PM-01 — Role-neutral Create; explicit existing-project membership

P0 · recommended design / pending implementation and acceptance. Owner: `.uai/architecture.uai`.

Create establishes shared project memory only, even with Multi-Agent enabled. Update does not enroll implicitly. Only an existing project with explicitly enabled Multi-Agent can define a role, register a member or assign a role. Off/unknown requires separate enablement or unbound advisory help; no silent change.

Acceptance: Compare Create off/on DOM, output and starter inventories; test explicit enablement/cancel and unchanged protected state.

Evidence: [source 1](01-role-taxonomy-and-lifecycle.html#3-lifecycle-and-state-transitions), [source 2](03-website-pages-and-member-setup-ux.html#2-state-and-visibility-matrix), [source 3](06-domain-role-playbooks-and-acceptance.html#3-end-to-end-acceptance-design-proposed-not-executed).

### PM-02 — Ordinary membership is not an advanced workload

P0 · recommended design / pending implementation and acceptance. Owner: `.uai/architecture.uai`.

Introduce a sparse optional ordinary membership profile, separate from advanced workload v1 and existing swarm allocation. Zero or one member and source-read-only QA are valid. Future adapter only on explicit selection, with one authoritative roster and no fabricated write scope.

Acceptance: Old canonical starter and advanced workload fixtures byte/semantic stable; ordinary workflow requires no swarm, service, Git or two-member minimum.

Evidence: [source 1](01-role-taxonomy-and-lifecycle.html#1-alternatives-and-entity-model), [source 2](02-role-memory-records-and-package-contracts.html#1-storage-alternatives-and-ownership), [source 3](05-human-ai-coordination-and-authority.html#6-mode-comparison-and-implementation-roadmap).

### PM-03 — Reusable roles, stable members, versioned assignments

P0 · recommended design / pending implementation and acceptance. Owner: `.uai/architecture.uai`.

Separate role definition/version, human or AI member, many-to-many assignment, session, principal and task. One active assignment per task, not unioned privileges. Repeated roles share one definition; never recycle member IDs; retire/suspend only targeted bindings with task revalidation.

Acceptance: Two authors and two QA reuse role versions; one person can hold two roles; duplicate labels valid; stale assignment rejected.

Evidence: [source 1](01-role-taxonomy-and-lifecycle.html#1-alternatives-and-entity-model), [source 2](01-role-taxonomy-and-lifecycle.html#3-lifecycle-and-state-transitions), [source 3](02-role-memory-records-and-package-contracts.html#2-records-and-schema-sketches).

### PM-04 — Sparse root memory and authoritative shared continuity

P0 · recommended design / pending implementation and acceptance. Owner: `.uai/context.uai`.

Reuse root typed owners. Proposed .uai/membership/{profile,roles,roster}.uai plus task-specific pickup/evidence/receipt only as needed. Shared .uai/books/ catalog/canon/terminology and volume/chapter namespaces stay authoritative, not copied into member notes. Retain relevant current knowledge, no automatic archives.

Acceptance: Second QA adds no duplicate guidance/canon; only scoped pickup is loaded; shared canon updated once after review; accepted work survives replacement.

Evidence: [source 1](02-role-memory-records-and-package-contracts.html#1-storage-alternatives-and-ownership), [source 2](05-human-ai-coordination-and-authority.html#3-concurrency-revision-conflicts-and-failure-behavior), [source 3](04-role-aware-prompt-composer.html#4-role-domain-template-and-structured-input-output).

### PM-05 — Additive, revision-bound membership changes

P0 · recommended design / pending implementation and acceptance. Owner: `.uai/file-handoff.uai`.

Advisory JSON plan with project/base revision/digest, semantic operations, changed/unchanged records and review. Real apply needs authorization, safe path/hash/ref validation, current-base recheck, preview, serialized or transactional commit and receipt. Same operation/digest replay no-op; conflicts repreview; no cross-file atomicity claim for manual files.

Acceptance: Wrong project/stale/replayed/conflicting operation and crash cases; hashes unchanged on reject; no implicit grants or reset.

Evidence: [source 1](02-role-memory-records-and-package-contracts.html#3-additive-delta-and-transaction), [source 2](03-website-pages-and-member-setup-ux.html#3-member-setup-flow-wireframe-and-fields), [source 3](02-role-memory-records-and-package-contracts.html#5-worked-scenarios-and-changed-file-sets).

### PM-06 — Private access and hostile-input rejection

P0 · recommended design / pending implementation and acceptance. Owner: `.uai/matm-security-privacy.uai`.

Protect root memory, role/member data, reports, task/evidence, exports and backups using actual hosting authorization. Validate paths, bounded parsing, duplicate keys, archive limits and digests; never execute imported text or export secrets. No private URL, telemetry, browser persistence by default; verify unauthenticated/cross-project access and CDN.

Acceptance: Reject hostile fixtures before write; actual GET/HEAD and API/alternate path/cache tests; approved public control remains accessible.

Evidence: [source 1](02-role-memory-records-and-package-contracts.html#4-validation-and-threat-model), [source 2](03-website-pages-and-member-setup-ux.html#3-member-setup-flow-wireframe-and-fields), [source 3](06-domain-role-playbooks-and-acceptance.html#5-security-browser-and-package-acceptance).

### PM-07 — Separate role catalog, member setup and everyday work

P0 · recommended design / pending implementation and acceptance. Owner: `.uai/public-surface.uai`.

Public role catalog contains reusable templates only. Existing-project hub links Update, member setup and dedicated work prompt page. Define role, register member and assign role are distinct actions; imported snapshots are advisory. Public shell server-rendered, visible failure state, review/export explicit.

Acceptance: Actual browser changes controls and downloaded content, role-neutral Create preserved, work generation changes no project records.

Evidence: [source 1](03-website-pages-and-member-setup-ux.html#1-information-architecture-and-alternatives), [source 2](03-website-pages-and-member-setup-ux.html#4-dedicated-work-prompt-page), [source 3](03-website-pages-and-member-setup-ux.html#6-proposed-browser-acceptance-scripts-and-boundaries).

### PM-08 — Deterministic role/domain/task prompt composition

P0 · recommended design / pending implementation and acceptance. Owner: `.uai/handoff-pattern.uai`.

Distinct intents Create, Update, membership define/register/assign, work, resume, review, handoff and independent report. Compose concise active-role scope, focused read order, deliverables, evidence, allowed/forbidden actions and handoff. No hidden setup, enrollment or privilege; independent reports fully self-contained.

Acceptance: Same task yields distinct author/editor/QA/production guidance; stale/unknown authority proposal-only; independent report has no private dependencies.

Evidence: [source 1](04-role-aware-prompt-composer.html#1-intent-contract-and-alternatives), [source 2](04-role-aware-prompt-composer.html#2-composition-pipeline-and-trust-boundaries), [source 3](04-role-aware-prompt-composer.html#3-copy-ready-prompt-exemplars-synthetic), [source 4](04-role-aware-prompt-composer.html#3-12-independent-research-report-fully-self-contained), [source 5](04-role-aware-prompt-composer.html#5-prompt-change-and-failure-tests-proposed).

### PM-09 — Authority and independent review are separate from role

P0 · recommended design / pending implementation and acceptance. Owner: `.uai/constraints.uai`.

Actual authenticated grant intersects project policy, active assignment, task, revision and separation of duties; default deny unknown. Role, prompt, ID, hash or label is not a grant. Review, owner acceptance, application and publication distinct. Same contributor cannot self-certify independent QA by switching roles.

Acceptance: QA cannot alter source or publish by role; same member/principal independence fails; authorized approval tied to exact candidate.

Evidence: [source 1](01-role-taxonomy-and-lifecycle.html#4-authority-model), [source 2](05-human-ai-coordination-and-authority.html#4-authority-oversight-and-privacy), [source 3](06-domain-role-playbooks-and-acceptance.html#1-book-and-publishing-playbooks).

### PM-10 — File-first coordination and revision-bound handoff

P0 · recommended design / pending implementation and acceptance. Owner: `.uai/matm-coordination.uai`.

Human-assigned or reviewed claims; optional coordinator. One accountable task owner and explicit artifact base, generation, candidate, criteria, evidence and receipt. Disjoint work may proceed; overlapping/stale work requires reconciliation. No advisory lock, queue, lease or exactly-once claim; use advanced runtime only when chosen and enforced.

Acceptance: Two chapters disjoint; overlapping edits stop; stale proof invalidated; replay/reassignment checked; partial results not completion.

Evidence: [source 1](05-human-ai-coordination-and-authority.html#1-collaboration-alternatives-and-separation-of-concerns), [source 2](05-human-ai-coordination-and-authority.html#2-task-lifecycle-and-handoff-protocol), [source 3](05-human-ai-coordination-and-authority.html#3-concurrency-revision-conflicts-and-failure-behavior).

### PM-11 — Book-first complete role playbooks and actual proof QA

P0 · recommended design / pending implementation and acceptance. Owner: `.uai/context.uai`.

Begin with the 11 book roles in report 06, shared library continuity first. Author drafts; researcher supplies cited evidence; editor proposes; continuity reviewer routes cross-volume conflicts; production corrects approved layout; publication QA inspects exact candidate read-only, records current edition spec and observed findings. Preserve frozen text and require new QA after correction. No automatic publish or fixed example dimensions.

Acceptance: Book team with two authors/two QA and shared canon; layout-only M9 unchanged; new proof independently checked; no retailer acceptance inferred.

Evidence: [source 1](06-domain-role-playbooks-and-acceptance.html#1-book-and-publishing-playbooks), [source 2](06-domain-role-playbooks-and-acceptance.html#4-eviulon-like-book-series-walkthrough-synthetic), [source 3](04-role-aware-prompt-composer.html#3-7-independent-paperback-qa), [source 4](04-role-aware-prompt-composer.html#3-8-layout-only-correction-separate-production-authority).

### PM-12 — Extensible catalog, localization and end-to-end release gates

P1 · recommended design / pending implementation and acceptance. Owner: `.uai/test-plan.uai`.

Use 36 proposed reusable role seeds from report 01, 11 book roles first; custom or specialized roles with stable IDs, not mandatory team. Four-locale accessible server shell and actual browser acceptance; expand media, research, education, business and software after book MVP, with code checks only for executable work.

Acceptance: Actual locale/mobile/keyboard/JS-failure tests and semantic downloads; book acceptance before expansion; no software defaults for prose.

Evidence: [source 1](01-role-taxonomy-and-lifecycle.html#2-role-catalog-36-reusable-templates), [source 2](06-domain-role-playbooks-and-acceptance.html#2-additional-domain-playbooks), [source 3](06-domain-role-playbooks-and-acceptance.html#6-book-first-roadmap-measurable-release-gates-and-owner-checklist), [source 4](03-website-pages-and-member-setup-ux.html#6-proposed-browser-acceptance-scripts-and-boundaries).

## Reconciliation and boundaries

- The reports are independent research, not source patches. Their public-source observations are report-time claims; synthetic examples, IDs, schema names, tests and acceptance states are not verified production facts. No new role or membership record becomes canonical solely through this intake.
- Preserve existing 43 project type IDs. Report 02's illustrative `books` compatibility token is normalized to the actual `book` project type when implementing; `book.*` role IDs remain proposed role identifiers, not project-type IDs. Use the 36 report 01 seeds; report 06's optional education reviewer is initially a `common.qa` specialization, not an automatic 37th seed.
- Reuse existing `.uai/books/` ownership and paths, not report 02's illustrative `.uai/library/` tree. No second root or copied canon. The suggested `membership/` namespace is a proposal; reconcile with the existing ordinary/advanced roster contracts before implementation.
- Multi-Agent may be set during ordinary Create, but no role fields, member files or identities are required or generated then. Role/member setup is an existing-project action only when Multi-Agent is explicitly enabled; an unbound public template is guidance, not a bound member or permission. General single-agent work remains separate.
- An advisory snapshot or plan is not a verified project state or actual authorization. One person may hold multiple roles; review independence derives from actual contribution/identity, not role labels. No credentials in exports. Do not require a hosted runtime for ordinary collaboration.
- Retention: preserve useful current reports, necessary attribution and evidence, protected source and accepted work; forget obsolete duplicates and superseded facts after review. Do not create archives, another wiki, or a new backend automatically. UAIX already uses the protected docs area; no-backend projects use private `.uai/reports/` on demand.
- Book examples are synthetic, including C7/M9/P2/P3 and Volume XVI. Never import example canon, manuscript metadata, names, edition dimensions or role assignments into Eviulon. No Eviulon modifications.
- Future canonical file contracts, naming, ID/version rules, JSON canonicalization, apply/recovery semantics, authorization adapter, role catalog localization and scope granularity require explicit review and testing. Current UAI-1, closed starter archives and advanced workload v1 stay unchanged.

## Ordered implementation roadmap

| Stage | Deliverable | Gate before next stage |
|---|---|---|
| 1 | Inspect native source and existing workload/memory schemas; agree ordinary role/member/assignment contract and owner mapping. | Role-neutral Create and unchanged existing canonical contracts; no ambiguous authorities. |
| 2 | Public role catalog, existing-project hub and server-rendered member action shell. | Existing Multi-Agent gating, no role picker on Create, zero/one/repeated member cases. |
| 3 | Local advisory member delta preview/export and deterministic role-aware Work Prompt Builder. | Explicit base binding, preview, no hidden writes/grants, private fields excluded from public URLs/storage. |
| 4 | Reviewed receiver apply/validator and manual coordination; task ownership and revision-bound receipts. | Safe paths, replay/stale/failed apply, authorization and recovery tests; no invented transaction guarantee. |
| 5 | Book vertical: author, editor, continuity, research, proofreading, translation, illustration, library, production and independent publication QA. | Two authors/two QA, shared canon once, exact proof verification and unchanged manuscript on layout-only work. |
| 6 | Real browser/security/locale acceptance, documentation and discovery, then other domain playbooks. | Four locales, mobile/accessibility, real downloads, production/CDN access checks. Canonical format changes only after reviewed version transition. |

## Owner routing

Open the relevant typed memory owner first; open only required report sections afterward. All full reports and their derived HTML reading views are private under this directory. The exact Markdown source is authoritative as research evidence; the register is the current integrated design, not a grant or executable policy.
