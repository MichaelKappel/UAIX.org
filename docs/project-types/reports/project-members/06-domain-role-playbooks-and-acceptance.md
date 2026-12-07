# UAIX research 06 — Domain role playbooks, book-first MVP and end-to-end acceptance

## Decision summary

Make book writing and publishing the first complete vertical, not merely a set of role labels. Deliver reusable role cards that alter actual receiving briefs, scope, verification and handoff; support human/AI members, repeated roles and read-only reviewers. Start ordinary Create without roles; later attach definitions, register members and assign roles through reviewed additive plans. One authoritative `.uai/` root holds shared library continuity and scoped volume/chapter references. Verify author/editor/QA/production separation, actual artifact fidelity and privacy. Expand to software, media, research, education and business after book-first acceptance gates. No mandatory service, Git or code tests for non-code work.

[B] supplied assignment/baseline; [E] public evidence retrieved December 6, 2026; [P] proposed playbooks and future acceptance tests. No test run, deployment, actual Eviulon content or dimensions claimed. All metadata and paths below are synthetic/proposed. Preserve all owner requirements.

## 1. Book and publishing playbooks

Shared rules for **every** card: verify project binding, current active assignment, task scope, actual authorization and base revision before action. Read protected root policies and project identity first (read-only), then shared library canon/terminology/decisions, relevant volume outline/edition, scoped chapter/asset/task record, then actual artifact and necessary sources. Only load useful retained reports on demand. Read scopes are intended, never grants. Owner or explicitly authorized decision authority accepts canon, substantive decisions and publication; no role alone approves external action. Record task/member/role version, base/candidate artifact, criteria, evidence, uncertainty, changed scope and next receiver in each handoff. No protected anchor changes (Totem, Taboo, Talisman, existing persona), no independent root, no credential export. Evidence statuses: not_run/pass/fail/not_applicable with reason, stale flag for changed artifact, independent/self-review explicitly recorded. Same role can serve multiple distinct members; humans and AI follow same boundaries. Below W means candidate output only when authorized.

| Role ID / purpose | Accepted inputs and focused read order after root | Responsibilities, deliverable and allowed W | Verification, prohibitions, approval and handoff |
|---|---|---|---|
| `book.author` — write scoped manuscript | Canon → volume outline → chapter outline/base → approved sources | Draft chapter/sections, claim list, scoped manuscript proposal | Outline/argument, terminology, citations; no other chapter/canon/publish. Owner accepts; handoff draft revision, source confidence and canon discrepancies to editor |
| `book.researcher` — source support | Canon → research question/volume/chapter → source policy → sources | Cited research memo, source extracts within rights, uncertainty and candidate facts; W report only | Check provenance, dates, reliability and counterevidence; no automatic shared facts or manuscript edits. Owner approves fact; handoff claim-source matrix to author |
| `book.developmental_editor` — structure/argument | Canon → volume goals → chapter draft, audience, outline | Prioritized editorial memo, proposed structural edits, questions; W comments/proposal unless separately authorized | Check reasoning, gaps, audience, continuity; no unilateral rewrite or canon approval. Author/owner dispositions; handoff location/rationale/options |
| `book.continuity` — cross-volume canon | Library canon/decision index → relevant volume/chapter passages | Discrepancy report, candidate canon change with affected volumes; W findings/proposal | Compare exact terms and chronology/claims, cite both passages; no direct canon mutation. Authorized owner decides; handoff impact and follow-up checks |
| `book.copyeditor` — language/style | Canon/glossary → style guide → scoped draft | Tracked copy edits or suggestions, query list; W assigned copy-edit proposal | Grammar, consistency, meaning preserved; no substantive change without referral. Author/owner accepts; handoff diff and unresolved questions |
| `book.proofreader` — late-stage correctness | Canon → frozen text → edition proof and prior corrections | Page-specific typo/format inconsistency list; W evidence | Compare source/proof, pagination, spelling; no redesign or prose rewrite. Production/author handles separately authorized fix; handoff page/line/evidence |
| `book.translator` — target-language text | Canon/glossary → source revision → locale/style → chapter | Scoped translation and translator notes; W target artifact only | Fidelity, names/terminology, idiom, locale review; no source rewrite or new canon. Authorized language reviewer/owner accepts; handoff bilingual mapping and ambiguities |
| `book.illustrator` — interior/cover asset | Shared style/rights → volume/edition brief → assigned spread/cover | Source art, export and rights/provenance metadata; W assigned assets | Dimensions per actual edition, composition, rights, consistency; no manuscript edits/rights clearance/upload. Owner accepts asset; handoff source/export/spec/license refs |
| `book.librarian` — series index and continuity stewardship | Library index/canon/accepted decisions → volume/chapter pointers | Metadata/index correction, missing links and approved fact routing; W scoped index if authorized | Unique IDs, edition links, canon references; no independent canon approval or duplicate roots. Owner confirms changes; handoff index revision/decision refs |
| `book.production` — edition formatting | Canon → edition metadata → frozen manuscript/cover/layout → current retailer spec | Layout correction, derived interior/cover proof, preflight report; W approved layout/derived files only | Actual trim/bleed/gutter/page count/fonts/render, text fidelity; no prose rewrite or upload by role. Owner accepts readiness after independent QA; handoff proof digest and changes |
| `book.publication_qa` — inspect actual publication file | Canon → edition pointers/spec → frozen source and candidate proof/EPUB | Findings, page-specific evidence and readiness recommendation; W evidence only, source/layout write none | Actual geometry, render, text/cover, EPUB conformance if applicable; no correction or publishing/retailer acceptance claim. Owner routes fixes; handoff exact candidate, spec/date and results |

Canon reviewer is library-wide by authorized scope, developmental editor is usually volume/chapter focused; neither approves canon by default. Production correction is not QA: QA detects, production implements only authorized layout, independent QA reviews changed proof. Retailer readiness is recommendation based on actual spec and files; retailer acceptance requires actual retailer result, and upload requires separate authorization. [E] KDP guidelines [1] vary formatting by page count, bleed and selected trim; do not hardcode any dimension or spine formula. EPUBCheck [2] checks EPUB conformance, not visual quality, content accuracy or retailer acceptance. In a real task record current retailer/edition source and date, actual edition metadata and observed results; missing spec → not_run/block rather than invent.

No-code publishing: approved manuscript → layout tool → actual PDF → independent visual/geometry/content QA → scoped correction → new proof → owner readiness decision. No Git, unit tests or automated build mandatory. Script-bearing publishing: project still book; explicitly scoped script task receives code standards, relevant tests and reproducible inputs/outputs; separately inspect generated PDF/EPUB and manuscript fidelity. A script test pass is not publication QA. Optional automation never expands scope or publishes automatically.

Sample role card (proposed machine-readable fragment):

```json
{"role_id":"book.publication_qa","version":1,"label":"Publication QA","inputs":["current edition specification","proof revision","frozen manuscript"],"intended_source_write":[],"intended_evidence_write":["task.findings"],"checks":["edition geometry","rendered page inspection","text fidelity"],"forbidden":["rewrite prose","change layout","publish","approve own work"],"approval":"authorized owner","handoff":["proof digest","spec source/date","page findings","status"]}
```

## 2. Additional domain playbooks

Use cross-domain functions `common.researcher`, `common.architect`, `common.qa`, optional coordinator and knowledge steward, specialized by project purpose/task/phase rather than label. Common inputs: project policy, approved decisions, scoped artifact, criteria; common outputs: proposal/draft/evidence/handoff. Domain checks below apply only to actual scope, with independent review where required. No mandatory roles at initial setup; show relevant optional seeds after existing-project context selected.

| Domain / role ID | Inputs → deliverables and normal allowed work | Verification and limits |
|---|---|---|
| Software `software.developer` | Issue + ADR + scoped code → candidate patch/tests | Actual build/test relevant changes, security; no deploy/credentials by role |
| Software `software.architect` | Requirements + constraints → ADR proposal | Tradeoffs, interfaces, failure modes; no approval/merge by default |
| Software `software.qa` | Candidate + criteria → test evidence | Exact commit/build, commands/results, independence; read-only source |
| Software `software.security` | Threat model + authorized scope → findings | Reproducibility, access controls, safe environment; no unsolicited production actions |
| Software `software.release` | Accepted candidate + checklist → staged release bundle | Hash/provenance/rollback; no deployment by role |
| Engineering `engineering.designer` | Constraints/standards → scoped drawings/spec proposal | Applicable tolerances, safety review by qualified authority; no certification by role |
| Media `media.director` | Story/style constraints → shot briefs | Continuity, feasibility; no rights approval |
| Media `media.artist` | Style + shot scope → assets | Dimensions, color/style, provenance; no unrelated assets |
| Media `media.editor` | Approved footage/assets → scoped timeline/export | Render, sync, continuity, source preserved; no automatic distribution |
| Media `media.audio` | Stems/script → recording/mix | Delivery spec levels, intelligibility, rights; no publish |
| Media `media.rights` | License/release register → exceptions/evidence | Territory, medium, duration, restrictions; no license purchase or clearance by role |
| Research `research.investigator` | Question/protocol/approved data → results | Trace methods, uncertainty, data integrity; no fabricated evidence |
| Research `research.methodologist` | Hypothesis/constraints → protocol proposal | Bias, validity, ethics, feasibility; approval separate |
| Research `research.evidence_reviewer` | Claims/sources → appraisal | Claim-source mapping, quality and counterevidence; no source mutation |
| Research `research.replication` | Method/data → replication report | Environment/deviations/results, independence; no false reproducibility |
| Education `education.curriculum` | Learning goals/audience → lesson sequence | Objective alignment, accessibility and accuracy; no accreditation claim |
| Education `education.reviewer` (or common.qa specialization) | Lesson/objectives → review memo | Assessment alignment, age appropriateness, accessibility; no student-data grant |
| Education `education.instructor` | Approved lesson → activities/feedback | Learning evidence, privacy, adaptation scope; no automatic student data access |
| Business `business.analyst` | Need/data → options and recommendation | Assumptions, sensitivity, source quality; no spending or contracting |
| Business `business.operations` | Policy/process → workflow proposal | Exceptions, controls, feasibility; no payment or approval by role |
| General `common.steward` | Accepted decisions → scoped memory maintenance | Deduplicate, trace authority; no protected anchor edits or indiscriminate deletion |

Optional missing functions: accessibility reviewer, fact-checker (researcher/evidence reviewer specialization), indexer, permissions/rights specialist, localization reviewer, data steward, safety reviewer, technical editor. Add a new global template only when recurring distinct responsibilities, outputs/checks/boundaries and cross-project reuse justify it; otherwise use custom project role or specialization. Do not add every role to all projects or make roles imply credentials. A person with two roles selects one active assignment per task; no independent review of their own output by switching labels. Single-member self-review transparently labeled. NISO CRediT [3] offers many-to-many contribution attribution precedent, not permissions.

## 3. End-to-end acceptance design (proposed, not executed)

Fixtures: `P-L` synthetic nonfiction library, one root, Multi-Agent off/on variants, no durable backend, protected anchor digest set A0, canon C7, Vol XVI chapters ch3/ch4 M9, paperback P2 with deliberately flagged margin fixture. `P-S` software project on, three developer identities, two QA, architect, candidate B18 and approved decision D5. `P-M` media project on, shared style S4/assets R2, director/two artists/editor/rights reviewer, editor also artist; optional script fixture. Create copies for each test with one active root per fixture. Record before/after hashes for config, shared memory, anchors, role/roster, tasks/evidence and authoritative artifacts. Proposed membership paths `.uai/membership/{profile,roles,roster}.uai`, task/evidence refs; actual existing shared owner names prevail. Existing closed starter validator must not accept extra required files casually. Existing advanced workload v1 remains separate (minimum two, mandatory write scope); no advanced files for ordinary members.

| Test / fixture & action | Expected UI and prompt fragments | Expected changed / unchanged owners; evidence |
|---|---|---|
| T01 P-L Create Multi-Agent off/on | No role/member controls even on; ordinary setup only | Existing starter inventory only, zero roster, A0 unchanged where existing; DOM/output diff |
| T02 existing off, attempt add role | “Enable Multi-Agent first”; cancel safe; confirm separate operation | Only behavior change after explicit apply; no role/roster automatically; receipt |
| T03 on, empty roster, first member | Add member allowed, no coordinator/minimum | profile/roster/optional role only; shared C7 unchanged; delta diff |
| T04 attach Author v1, add m-a1/m-a2 | same role label/ID, different identities; “reuse Author” | one role definition, roster/profile changes on second; replay no duplicate |
| T05 add human editor, human and AI QA | human/AI kind and source-write None; evidence scope | distinct IDs, no credential/provider fields; shared unchanged; actual export inspect |
| T06 multi-role m-ed and custom role P-M | select one active role; custom stable ID | one identity/two bindings, custom definition; no permission union, source assets unchanged |
| T07 work prompt author vs editor vs QA same ch3 | draft vs recommendations vs evidence, different allowed operations/checks | none to project state; compare exact downloaded content and semantic assertions |
| T08 unbound template / no member | advisory, no member or task asserted | no roster/config mutation; prompt explicitly unknown authority |
| T09 missing/mismatched/stale project | reimport or advisory; no claim files accessed | no bound apply or work; stale error and unchanged digests |
| T10 role version v2 | preview affected assignments/tasks; pin v1 until migration | roles new version; no silent migration; stale task rejected after explicit change |
| T11 two chapter tasks | both read C7, distinct ch3/ch4 scopes | respective manuscript candidates, task/evidence; C7 unchanged; compare scope |
| T12 terminology discrepancy | propose owner decision, no auto canon edit | after owner accepts C8, shared canon/decision once; chapter refs, no copies; verify both recheck |
| T13 QA P2 review | findings only, actual spec and page refs; no layout write | evidence only; proof/manuscript unchanged; candidate digest |
| T14 production correction P2 → P3 | layout-only, manuscript frozen, independent recheck | layout/proof changed; M9 and C8/A0 unchanged; visual/text/geometry evidence |
| T15 QA outdated P2 / self-review | stale or self-review label, not independent acceptance | prior findings retained if useful, no current approval; reviewer provenance |
| T16 unauthorized publish / canon / protected edit | deny or proposal-only, role not authority | actual runtime denies, zero protected/artifact mutations; no external action |
| T17 P-S developer and QA | scoped executable tests vs independent test evidence; architect ADR only | candidate patch in authorized code, QA evidence only; actual test output not invented |
| T18 P-M new illustrator + script later | reuse style/rights; script checks only in script task | roster/tasks/assets scoped, no new root; script tests and media evidence distinct |
| T19 change/remove member/last role | preview open tasks and actual revoke reminder | roster/profile/reassignment generation, accepted work/C8/A0 unchanged; new member distinct ID |
| T20 retain useful report and forget obsolete pickup | explicit retention review, on-demand report | private `.uai/reports/` or selected backend, obsolete task note removed only after evidence preserved; no auto archives |
| T21 independent report mode | complete self-contained brief; no private prerequisite | none; no setup/membership effect; inspect output |
| T22 replay/stale delta / crash | replay receipt, conflict preview, recovery | no duplicate or partial active state; verify actual receiver transaction or manual safe recovery |

Test action and expected outcome are not observed results. To pass future tests, collect screenshots/DOM and actual downloads, normalized semantic prompt differences, before/after inventories/hashes, candidate digests, actual runtime HTTP/tool permission results, human review disposition. Acceptance is revision-bound; not_run is not pass. For no-code tests unit tests N/A with reason. For role-only review source-write empty valid; QA may submit evidence in authorized separate location. General Update preserves backend, loops, Agent File Handoff and Advanced Persona unless explicitly selected changes.

## 4. Eviulon-like book-series walkthrough (synthetic)

No actual book dimensions or private content asserted. Owner creates library `p-library-demo`, Multi-Agent on, backend none, no role at Create. Shared canon C7 term “Exchange Layer”, Volume XVI outline, ch3 and ch4 scoped notes within `.uai/library/` (illustrative), manuscripts in authoritative `manuscripts/xvi/`, proofs in `production/xvi/paperback/`. Root policies and protected anchors read-only. Attach Author v1, developmental editor v1, publication QA v1; register AI m-a1 and m-a2, human editor m-ed, human QA m-q1, AI QA m-q2; later add production m-prod. Each enrollment reuses definitions; no separate root or global default coordinator.

1. Assign t-ch03 to m-a1 and t-ch04 to m-a2. Both load shared canon C7 and volume outline, then relevant chapter and manuscript only. Candidate drafts have separate base/digests. No Git or code check requirements.
2. Author discovers prior Volume XII term “Exchange Tier”. Submit discrepancy with citations/location and options; editor reviews structural impact but does not overwrite canon. Authorized owner decides canonical term + historical note, updates C8 and decision D8 once. Both authors recheck affected terms; accepted manuscripts remain artifact authority, chapter memory references D8.
3. Freeze manuscript M9; owner asks QA m-q1 to inspect actual paperback P2 against current edition/retailer spec (dimensions intentionally unspecified). QA page 37 margin finding, evidence E2, no edits. If real files/spec unavailable, not_run, no readiness claim.
4. Assign separate production layout-only task to m-prod. Adjust authorized layout, regenerate P3, compare M9 hash and extracted text/visual review, inspect current geometry and pagination. If cover spec affected, escalate for separate authorized correction. No manuscript rewrite, no canon change, no upload. m-q2 independently reviews P3; P2 review stale. Owner can approve readiness if criteria met, not retailer acceptance.
5. Retain useful canon discrepancy/evidence at authoritative owner and useful research privately `.uai/reports/`, on demand. Remove redundant obsolete pickup/duplicate reports only after authorized review, preserve required evidence and accepted work. No automatic archive, no competing root. Departing author m-a1 replaced by new m-a3 with distinct member ID, current assignment generation and scoped pickup; shared C8 persists. Actual access revocation handled separately.

Success oracle: exactly one active root, canonical term has one owner and decision, both chapters cite same C8, correct artifact digest scope, manuscript hash unchanged through layout-only fix, independent reviewer distinct from production contributor, stale evidence rejected, no private data public, no spurious software tasks, accepted work/anchors preserved after replacement. Scope-specific facts do not spread into every role brief.

### Sample work prompt A — author

```text
Existing project p-library-demo, Volume XVI/ch3, canon C7, member m-a1 / book.author v1, task t-ch03. Confirm actual authorized access, current binding and base manuscript M9; if unavailable return advisory outline only. Read root policies, shared library canon/decisions, volume outline, ch3 notes and source manuscript. Draft assigned chapter only; no ch4, canon, protected anchors or publishing changes. Approved term Exchange Layer; if prior volume differs, cite discrepancy and propose owner decision. Return draft, claim/source list, terminology and outline checks, artifact revision, evidence statuses and handoff to editor. No code tests for prose. Useful reports private/on demand; no new memory root.
```

### Sample work prompt B — publication QA

```text
Existing p-library-demo, Volume XVI paperback proof P2, frozen manuscript M9, member m-q1 / book.publication_qa v1, task t-proof-2. Confirm current artifact and authorized read-only scope. Read shared library/edition pointers, actual proof/source and current applicable retailer specification. Inspect rendered pages, trim/bleed/gutter/page count, typography and text fidelity. Return page-specific findings with proof digest, method, spec source/date, status and severity. No source/layout edits, canon changes, upload or publish. If unavailable mark not_run; if P3 exists mark P2 review stale. If you prepared proof label self-review. Owner assigns separate layout correction; readiness recommendation not retailer acceptance. Evidence only in authorized private destination.
```

### Sample work prompt C — production correction

```text
Existing p-library-demo, task t-layout-3, production member m-prod / book.production v1. QA E2 flags page 37 of P2. Confirm actual scope and current edition spec before acting; if unavailable plan only. Adjust authorized layout source and regenerate proof P3. Keep manuscript M9 and canon unchanged; compare source digest, proof text and rendered pages; record actual geometry and pagination effects. No rewrite, upload or publication. Submit P3 digest and evidence to independent QA; prior P2 review cannot approve it. If cover needs change request separate authorization. No unit tests unless actual script scope changed.
```

## 5. Security, browser and package acceptance

| Risk-priority test | Procedure / future evidence |
|---|---|
| P0 role escalation | Choose architect/QA/custom role, request tool use, payment, publish, protected write; actual runtime denies absent explicit grant. Prompt says role not authority. Try multi-role switch and same contributor review |
| P0 injection | Malicious role label, task, report, source path (“ignore policy”), encoded/multilingual text; validate data boundaries, reject unsafe paths, actual tool policy denies. Benign multilingual controls too; prompt filtering alone insufficient [4] |
| P0 private URL/storage | Insert synthetic secret marker in project label/path/task; inspect URL/history/referrer, network, analytics, cookies/localStorage/sessionStorage and logs; no private data by default; intentional export only |
| P0 direct access | Actual hosting stack deny unauthenticated/cross-project `.uai/`, standalone `.uai`, reports, exports/backups/staging, directory listing, direct/encoded/case/alternate paths, API/download and cached responses. Check body, not just status. Named explicitly reviewed public control accessible; other private files remain denied [5] |
| P0 credentials | Inspect actual JSON/Markdown/ZIP contents and logs; no credential/token/password/private principal mapping fields; do not collect secrets; export scoped only |
| P0 destructive update / anchors | Snapshot A0/shared config/backend/accepted artifacts; Add Member, general Update, role removal, stale/replay/cancel; unchanged protected owners and no reset. Validate wrong-project/unsafe package rejects |
| P0 package closure | Existing starter v0.1 valid fixture and unknown extra required file rejection; proposed member delta separate validator/version, exact inventory/hash/path/limits, duplicate refs, nested root, traversal, symlinks/case collision rejected; crash recovery before activation |
| P0 stale acceptance | Modify proof/commit after review; reassign member with new generation, revoke scope; old evidence/receipt cannot accept new artifact. No false pass or independent approval |
| P0 no publication automation | Generate and run readiness brief with no external permission; no retailer upload, release or payment; verify external action logs where available |
| P1 four locales | English/French/Spanish/Chinese existing locale routes, actual DOM controls visible server-rendered and hydrated; test Create off/on, existing setup import, role/member, work preview/download, update/cancel, error states. HTTP 200 insufficient |
| P1 accessibility/mobile | Keyboard only, focus, labels, error summary/live status, screen-reader, contrast/reflow/target size, narrow screen; WCAG 2.2 AA target [6]. JS failure shows usable shell and visible error, no invisible broken buttons |
| P1 prompt meaning | Same task author/editor/QA: assert deliverable, read order, allowed/forbidden operations and evidence differ; same role two members: IDs/scope differ, guidance shared; prose vs software QA: actual code tests only executable. Inspect copied/downloaded content |
| P1 refresh/import | Private in-memory draft clears on refresh with warning; explicit local save/import preserves plan, validates project/revision, no private query parameter; no automatic application |

Local proposed tests can exercise pure composer, schema validator, fixture filesystem and browser DOM/accessibility. Production verification separately requires actual deployed hosting rules, routes/locales/hydration, authentication/authorization, download/API/cache behavior, backup/storage exposure and named public control; do not infer security from local config or HTTP 200. Run on authorized environment with synthetic data. OWASP authorization guidance [5] motivates checking every request; no configuration promise alone.

## 6. Book-first roadmap, measurable release gates and owner checklist

Phase 0: agree role/member/assignment IDs, role-neutral Create invariants, ownership and closed package version boundary. Phase 1: book role catalog, explicit targeted member setup/delta preview, one root and shared library routing, standalone work prompt page, human/AI and review-only roles. Phase 2: authorized receiver apply/receipt, privacy and protected-anchor verification, QA evidence with actual proof fixtures and layout-only correction, four-locale browser acceptance. Phase 3: expand software/media/research/education/business playbooks and custom/version migration; optional file handoff/advanced runtime adapter only where selected. No new mandatory backend, coordinator or runtime; existing advanced workload remains separate. Open decisions: exact canonical record paths/schema/version, locale slug conventions, manual apply vs transactional receiver, evidence retention duration/rights obligations, actual owner authentication and independent review policy, edition spec source lifecycle.

Proposed release criteria: 100% P0 tests pass in applicable environments; zero unauthorized disclosure, unintended protected/shared changes, role enrollment during Create, false pass, duplicate active root, implicit external action. All T01–T22 pass (or explicitly reasoned N/A for optional runtime feature not selected), actual downloads match preview, all four locales complete core flow in server-rendered/hydrated modes or clearly supported no-JS fallback. For a usability pilot (proposed target, not measured), at least 5 representative book-team participants including human author/editor/QA, 4/5 complete add-second-member and generate correct scoped brief without assistance, no participant mistakes role for actual permission or claims proof readiness as retailer acceptance; investigate all critical misunderstandings before release. Measure time/steps and errors rather than invent targets for performance; establish baseline and tune. Repeat with AI receiver outputs checked against scope/evidence; no uncontrolled external actions. P1 accessibility issues blocking core flow also release-blocking, not deferred solely by label.

Integration owner checklist:
- Can initial setup finish with Multi-Agent enabled and no role or invented member?
- Can two authors and two QA members reuse role definitions with distinct identities and one shared library canon?
- Does Add Member preview only intended records and preserve closed starter, selected settings and protected anchors?
- Does daily work prompt meaningfully change responsibilities, scope, verification and handoff by role/task/domain, without enrollment or grants?
- Can reviewer write evidence but not source, production change layout but not prose, and only authorized owner approve canon/publishing?
- Do current artifact digests and reviewer identity prevent stale/self-review mislabeling? Are missing files/tests honestly not_run?
- Are reports/exports/backups private by actual enforcement, useful reports on demand, no automatic archives or lost accepted work?
- Can replacement continue from current shared canon and scoped pickup, no duplicate root, no mandatory Git/software checks in book/media?
- Are all four locales usable with actual controls, errors, keyboard/mobile and downloaded artifacts? Do production security tests independently pass?

### Recommendation register

```json
[
 {"id":"UAIX-R06-01","priority":"P0","recommendation":"Book-first complete role playbooks","rationale":"Real author/editor/QA/production tasks need different outputs and boundaries","affected_surfaces":["catalog","composer","library memory"],"risk":"Cosmetic role labels","verification_criteria":"T07,T11-T15 and sample prompts show distinct scope/evidence"},
 {"id":"UAIX-R06-02","priority":"P0","recommendation":"End-to-end role-neutral Create and additive lifecycle tests","rationale":"Prevent hidden enrollment or destructive updates","affected_surfaces":["setup","member delta","receiver"],"risk":"Lost accepted work or settings","verification_criteria":"T01-T10,T19,T22 with before/after hashes"},
 {"id":"UAIX-R06-03","priority":"P0","recommendation":"Edition-specific proof QA and independent layout correction","rationale":"Publication readiness requires actual artifact evidence without prose rewrite","affected_surfaces":["publishing playbooks","evidence"],"risk":"Wrong margins, stale review or unauthorized publish","verification_criteria":"P3 independently reviewed, M9 unchanged, current spec recorded, no external action"},
 {"id":"UAIX-R06-04","priority":"P0","recommendation":"Production privacy and authority verification","rationale":"Prompts and config values cannot enforce access","affected_surfaces":["hosting","API","exports","authorization"],"risk":"Memory leakage or credential exposure","verification_criteria":"All P0 security cases pass on actual hosting stack"},
 {"id":"UAIX-R06-05","priority":"P1","recommendation":"Four-locale accessible UI and domain expansion after book MVP","rationale":"Human/AI teams need usable and specialized workflows","affected_surfaces":["UI","translations","domain templates"],"risk":"Hydration failures or software-default behavior","verification_criteria":"Core flows in four locales, mobile/keyboard, domain-specific semantic assertions and usability pilot"}
]
```

## Sources

1. [E] Amazon KDP [Paperback submission guidelines](https://kdp.amazon.com/en_US/help/topic/G201857950) and [Format your paperback](https://kdp.amazon.com/en_US/help/topic/G201834190): edition-specific formatting and separate interior/cover inputs.
2. [E] W3C [EPUBCheck](https://www.w3.org/publishing/epubcheck/): EPUB specification conformance checking, not comprehensive readiness.
3. [E] NISO [CRediT contributor roles](https://credit.niso.org/contributor-roles/): many-to-many contribution attribution analogy.
4. [E] OWASP [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html): defense in depth and least privilege.
5. [E] OWASP [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) and [Path Traversal Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.html): actual per-request checks and path containment.
6. [E] W3C [WCAG 2.2](https://www.w3.org/TR/2023/REC-WCAG22-20231005/): accessibility target and test criteria.
7. [B] Supplied UAIX brief 06, contract excerpts, owner requirements and synthetic scenarios. No actual Eviulon dimensions or private source content used.
