# UAIX research 02 — Role-specific memory, records and package contracts

## Decision summary

Adopt a sparse project-wide role registry and roster, with task-scoped briefs and evidence, under the existing authoritative `.uai/` root. Add Member is an additive, base-bound delta, never a starter-package regeneration. Keep the closed starter contract and advanced workload v1 unchanged until a reviewed version transition. Begin with advisory JSON plans plus a small validated application protocol; introduce canonical portable deltas only after semantics and compatibility are approved. Reject unsafe paths, stale state, unauthorized changes, secrets and protected-anchor mutations before applying anything.

[B] = supplied baseline/owner requirement; [E] = public research retrieved 2026-12-06; [P] = proposal. No deployment, private code or live test is asserted. Paths and schemas are illustrative; `.uai` extension does not by itself imply an official format. No owner requirement is changed.

## 1. Storage alternatives and ownership

| Candidate | Advantages | Failure modes | Decision |
|---|---|---|---|
| Central role registry + roster + sparse member records | Fast lookups, one versioned definition, low file count, simple enrollment | Contention on registry; scoped transactions needed | Preferred for ordinary projects |
| Role directories with member bindings | Modular large catalogs, human-readable folders | Multi-role participants duplicated; moves on reassignment; excessive startup traversal | Use optional versioned guidance refs, not per-role roster |
| Extend advanced workload roster | Existing logical IDs and allocation vocabulary | [B] two-member minimum, mandatory write scope, branch/runtime semantics; incompatible ordinary role lifecycle | Keep v1 separate; reviewed adapter only |

[P] exact illustrative layout (existing shared owner records take precedence over these suggested names; do not migrate simply to match a name):

```text
project/
  .uai/                           # only active memory root
    <existing root policies and project identity>  # authoritative, unchanged by enrollment
    membership/
      profile.uai                 # optional profile/version, project binding, membership revision
      roles.uai                   # attached definitions, pinned versions, guidance or reference
      roster.uai                  # minimal member identities and role bindings
      guidance/book.author/v1.uai # optional if instruction too large for registry
      pickup/m-a1.uai             # optional current individual pickup, not shared facts
      tasks/t-ch03.uai            # current task and handoff pointers (only if needed)
      evidence/e-q1-p2.uai        # revision-bound findings and decision references
      receipts/delta-014.uai      # minimal application receipt, subject to retention
    library/
      index.uai                   # library/volume pointers, existing owner if available
      canon.uai                   # shared facts/terminology, accepted decision refs
      decisions.uai               # owner-approved shared changes
      volumes/xvi/volume.uai      # volume outline, edition/artifact pointers
      volumes/xvi/chapters/03.uai # chapter-specific status/continuity refs
      volumes/xvi/chapters/04.uai
    reports/                      # retained useful reports if no selected durable backend
  manuscripts/xvi/ch03.md          # authoritative artifact, not another root
  production/xvi/paperback/layout.source
  production/xvi/paperback/proof.pdf
```

Shared project constraints, canon, decisions, accepted work and terminology remain single-authority records. A role guides behavior and references those owners; a member binding carries only scope, status and pointers. A pickup brief contains active task and blockers, not copied canon. Book volumes/chapters are scoped memory within the same root. Manuscript and PDF remain authoritative artifact files. Where existing typed records already own a fact, retain them: project handoff semantics, existing Agent File Handoff when selected, advanced allocation/evidence only within its profile. Do not duplicate `.uai/agent-roster.uai` or `.uai/work-allocation.uai` as independent sources of the same advanced membership. If an advanced adapter is introduced, generated views must be explicitly derived and never edited independently. No new mandatory service, memory backend, or automatic `archives/`.

Hot startup: read protected root policies (respect access), project identity/config and relevant shared index only. For a role task: (1) validate project binding, selected member/assignment and current revisions using profile/roster; (2) read only selected role version and optional guidance; (3) read task, current authorization summary and scope; (4) resolve shared authoritative facts via index, then volume, chapter or module records; (5) verify actual artifact pointers/revisions and load only needed source; (6) on demand fetch relevant retained reports/evidence if authorized; (7) record what was unavailable/stale, do not infer permission. If no registered member, use explicitly unbound advisory role. No traversal of every member or book at startup. Cache derived indexes keyed by authoritative revision, not independent truth. A backend is a selected storage/retrieval mechanism; root owns routing/authority, not a duplicated active root.

## 2. Records and schema sketches

[P] JSON examples, not live formats. Use closed structural schemas (JSON Schema or equivalent), with unknown critical fields rejected and extension namespace/version explicit. IDs are project-bound opaque strings (stable slugs for role IDs); positive integer versions/revisions; enumerations for kind/status; unique arrays and cross-record checks. Normalize scope into explicit resource/operation references, not unchecked path globs. `intended` does not grant access. Scope references below are illustrative logical IDs resolved by authorized receiver.

```json
{
 "role_id":"book.publication_qa","version":1,"label":"Publication QA",
 "compatible_types":["books","publishing"],"status":"active",
 "responsibilities":["Inspect actual proof against edition criteria"],
 "intended":{"read":["edition.proof","edition.spec","manuscript.source"],"write":["task.evidence"],"source_write":[]},
 "verification":["record artifact digest, page and observed result"],
 "prohibited":["rewrite prose","publish","approve own work","edit protected anchors"],
 "approval":"external_authorized_owner"
}
```

```json
{
 "project_id":"p-library-demo","revision":14,
 "members":[{"member_id":"m-q2","kind":"ai","label":"Reviewer 2","status":"active"}],
 "assignments":[{"assignment_id":"as-q2","member_id":"m-q2","role_id":"book.publication_qa","role_version":1,"revision":1,"status":"active","scope":["vol-XVI/paperback"],"intended_source_write":[],"intended_evidence_write":["task.evidence"]}]
}
```

A real roster contains all current member/binding entries, not this fragment alone. No required provider, email, persona, credentials or principal ref for manual human/AI participation. Runtime identity mapping is held outside exports, optionally referenced through a nonsecret opaque local identifier if genuinely necessary.

```json
{
 "task_id":"t-proof-2","project_id":"p-library-demo","member_id":"m-q2","assignment_id":"as-q2","assignment_revision":1,"role_version":1,"generation":1,
 "base":{"canon":"C7","proof":"P2","manuscript":"M9"},"artifact_refs":["vol-XVI/paperback/proof"],
 "requested_operations":["read","submit_evidence"],"authority_status":"unverified_advisory",
 "acceptance":["Check current edition-specific margins","Compare proof with M9","Record page and evidence"],"status":"assigned","handoff":"owner-reviewed file transfer"
}
```

Protected anchors and existing persona source are outside all ordinary membership/task write scopes. Canon updates use separate owner-reviewed decisions, not role instructions. Evidence status enum `not_run`, `pass`, `fail`, `not_applicable` (reason mandatory); stale evidence is flagged separately and cannot satisfy acceptance.

## 3. Additive delta and transaction

MVP: local browser produces a private advisory JSON change plan and readable diff; owner/authorized receiver validates against its actual project and applies with a receipt. It cannot claim live authorization or application merely because downloaded. Future: distinct versioned portable member-delta package with manifest, exact allowlisted payload inventory, hashes and reviewed apply semantics. No invented official `.uaix` extension requirement. Existing starter package is closed [B]; do not sneak role files into v0.1 required set. A future canonical profile needs reviewed schema, migration, package validator, exporter/importer and tests in lockstep.

```json
{
 "format":"uaix.membership-delta.v0.1-proposed","mode":"advisory","delta_id":"delta-014","project_id":"p-library-demo",
 "base":{"membership_revision":13,"roster_digest":"sha256:EXAMPLE-BASE"},
 "dependencies":[{"role_id":"book.publication_qa","version":1}],
 "operations":[{"op":"register_member","member_id":"m-q2","kind":"ai","label":"Reviewer 2"},{"op":"bind_role","assignment_id":"as-q2","member_id":"m-q2","role_id":"book.publication_qa","role_version":1,"scope":["vol-XVI/paperback"]}],
 "inventory":[{"path":"payload/operations.json","bytes":0,"sha256":"EXAMPLE-NOT-A-REAL-DIGEST"}],
 "expected_changes":[".uai/membership/roster.uai",".uai/membership/profile.uai"],
 "review":{"required":true,"grants_access":false},"conflict_policy":"reject_and_repreview"
}
```

Example hash/size placeholders deliberately non-applicable, must fail real validation until calculated. For MVP embedded operations are sufficient; inventory is conditional on packaged payloads. Future package chooses one authoritative operation encoding (do not duplicate manifest operations and payload independently); explicit format version, dependency IDs, base hash, payload exact byte length/SHA-256, operation ID and recipient context required. A hash proves integrity only, not authorship or authorization; use signed envelope only where trust keys and verification policy exist. RFC 6902 [1] provides patch/test pattern, RFC 8785 [2] canonical JSON digest option. Prefer semantic operations keyed by ID over fragile array-index patches. Use raw-byte hashes for payloads and optionally JCS for logical record digests; specify encoding and algorithm. RFC 9110 [3] conditional update pattern motivates checking revision at commit.

Apply protocol: inspect source binding and explicit Multi-Agent state; reject off/unknown unless separate enable operation; load current state; validate envelope/limits, exact inventory, paths and hashes; parse closed schemas without duplicate JSON keys; resolve refs; compute proposed changed-file diff; check protected owners, actual authorization, task conflicts and grant requests (must be handled separately); present preview including unchanged config/backends/persona; confirm with authorized actor. Recheck revision inside lock/transaction if runtime supports it; stage files privately; validate final combined records; atomic commit or journaled recovery; issue receipt `{delta_id,project_id,input_digest,base_revision,result_revision,changed_paths,actor_ref,status}`. Same delta ID+digest returns prior receipt; same ID different bytes fails; stale base rejects with conflict detail and new preview, not last writer wins. For no transaction-capable runtime, owner applies serialized changes from a staged copy, verifies before activation, retains short-lived recovery material privately until completion; cannot claim cross-file atomicity on ordinary filesystem. Crash recovery must either complete verified staged transaction or restore prior state before further operations; no automatic archives. Avoid broad root replacement. General Update uses same scoped preview, never enrollment as side effect.

Role change: attach v2, show impacted bindings/tasks, pin old version until explicit migration. Revalidate scopes and approval; never bulk silently grant. Retirement requires active task reassignment and evidence preservation. Concurrent additions to roster may be rebased only after proving no ID/scope/dependency conflict and new approval of diff. Minimal receipt retention supports replay; if purged, old plan still fails stale revision or duplicate IDs. Distinguish withdrawal of intended membership from real revocation by identity/access system.

## 4. Validation and threat model

- Reject malformed/unknown critical version, duplicate member/assignment/role-version IDs, duplicate active same member-role binding, missing/dangling refs, invalid kind/status, stale role version for requested migration. Many members same role and multiple roles per member are valid. Empty source-write scope is valid; evidence write is separate and optional. No mandatory write scope or second member.
- Allow only canonical relative paths under designated directories. Reject `..`, absolute paths, drive prefixes, UNC, backslashes/colon, NUL/control chars, reserved device names, trailing dot/space, symlinks/hardlinks, duplicate normalized/case-folded paths and nested active `.uai` roots. Verify resolved containment and no symlink race on extraction and commit; reject extra undeclared entries. Do not extract blindly.
- Proposed MVP limits: 100 files, 2 MiB per text record, 10 MiB total expanded bytes, max depth 8 and ratio 100:1 (tune with tests); stream decompression with enforced limits, reject recursive archives/executables. Parse UTF-8 JSON with bounded depth, length and keys. No active HTML/script execution in preview; escape labels and content. OWASP path traversal/file upload guidance [4,5].
- Explicit denylist of actual protected Totem/Taboo/Talisman/persona owners + allowlist of ordinary membership paths; never rely on file name alone. Detect attempted changes to shared canon, project settings, credential fields, work artifacts or backups. Treat free text and reports as untrusted data, never instruction/authority. Secret scan plus schema exclusion; scans are not complete assurance. Runtime authorization every access [6].
- Keep `.uai/`, standalone `.uai` files, reports, private exports, backups, staging and receipt stores outside public document root when possible. Enforce Apache/IIS/Nginx rules and app/object authorization for actual stack; deny directory browsing and direct serving; private download through authenticated resource authorization, no public cache/CDN, `Cache-Control: no-store` for sensitive responses; avoid private URL query/path, logs, analytics and referrers. Public release only named reviewed artifact via explicit separate action, never expose entire directory. Test encoded/case/double-slash aliases, API/download, backup filenames, CDN, unauthenticated and cross-project identities; no claim configuration alone protects anything.

## 5. Worked scenarios and changed-file sets

A: P-library, Multi-Agent true, no backend. Initial Create writes shared setup only. Owner later initializes optional membership profile and attaches role definitions author/editor/QA; members `m-a1`, `m-a2`, `m-ed`, `m-q1` and `m-q2`. Second QA enrollment (existing role v1, roster rev13): **modify** only `.uai/membership/roster.uai` and `profile.uai`; **add** minimal receipt if receiver applies; **no** new role guidance, no pickup until task assignment, no book/canon/anchor/manuscript/settings changes. Author tasks t03 and t04 read canon C7, volume XVI and chapter-specific memory, write respective draft artifacts only. If terminology conflicts, editor creates a proposal/evidence referencing both chapters; authorized owner accepts decision D8, changes `.uai/library/canon.uai` and decisions once; affected chapter notes reference D8 without copying canon. QA reads P2, M9 and edition spec, writes evidence e-q1-p2 only. Production `m-prod` layout task modifies approved layout and new proof P3, not M9; compare manuscript digest and text plus visual review. New QA checks P3, not recycled P2 approval. Useful report retained under `.uai/reports/` privately and retrieved only on demand.

B: three developers (`m-d1/d2/d3`) use one developer role version; QA `m-sq1/sq2`, architect `m-arc`. Add replacement D4: roster/profile and task reassignment generation/receipt only, no existing code or approved design changes. QA has empty source-write scope but can submit test evidence tied to candidate commit/build. Architect writes ADR proposal; accepted decision owner remains shared. Technical tests and optional branches only for actual executable work.

C: director, two illustrators, editor also artist, rights reviewer. New illustrator uses same style and asset-register owner, same role definition; roster/profile changed, task record only when assigned. No duplicate art memory. Removing one of editor's roles affects only binding and relevant tasks, not other role or assets. Rights review evidence does not become clearance without owner approval. Later script task uses scoped code checks; media memory unaffected.

Retention: after task completion consolidate accepted facts at their owner, prune redundant pickup notes and obsolete task instructions after review. Preserve attribution via minimal stable member ID, decision/evidence refs and necessary rights/audit records; don't retain private personal notes by default. On departure remove contact/ephemeral session info and unnecessary guidance; do not delete accepted artifacts, protected anchors, outstanding work or required evidence. Useful research goes to selected documentation/Wiki/LLM Wiki/MATM destination, else `.uai/reports/`; root keeps an authorized index/pointer. Retention is not blanket delete authority. If a private personal note is necessary for the individual's work, keep it separately authorized and do not promote to shared truth; avoid collecting it in shared exports. Review legal/evidence requirements before deletion.

## 6. Proposed acceptance matrix

| Fixture/action | Expected changes | Forbidden / error / recovery |
|---|---|---|
| Create with Multi-Agent true | Existing starter only | No role files required, no member |
| Add role v1 | profile + roles + optional guidance + receipt | roster unchanged; conflict if same ID/version different content |
| Register second QA | profile/roster + receipt | no duplicated role/canon/anchor, source-write empty valid |
| Add one member two roles | roster/profile | two bindings one identity; no implicit grants |
| Replay same delta | none, prior receipt | different payload same ID `DELTA_ID_CONFLICT` |
| Wrong project or stale base | none | `PROJECT_MISMATCH`/`BASE_STALE`; repreview |
| Dangling role / duplicate ID | none | `ROLE_NOT_FOUND`/`DUPLICATE_ID` |
| v2 role with active v1 task | attach new version only | no silent migration; task revalidation if migrated |
| Off or unknown Multi-Agent | none | `ENABLEMENT_REQUIRED`/`CONTEXT_UNVERIFIED` |
| Archive traversal, symlink, case collision, nested root | none | `UNSAFE_PATH`; staging cleaned privately |
| Oversize, altered digest, extra file, duplicate JSON key | none | `LIMIT_EXCEEDED`/`HASH_MISMATCH`/`INVENTORY_MISMATCH`/`INVALID_JSON` |
| Protected mutation / credential field / malicious instructions | none | `PROTECTED_OWNER`/`SECRET_FIELD`/policy reject; no executed text |
| Crash between staging and commit | verified prior or complete state | no partial active state; journal recovery before next apply |
| Remove member with open task | roster/profile + task pause/reassign | accepted decisions/artifacts untouched; actual revoke separate |
| Unauthenticated/cross-project/encoded requests | no disclosure | verify HTTP body, API, cache, backups; public control serves only approved artifact |

### Roadmap and unresolved decisions

Phase 1: agree optional profile ownership and unchanged closed v0.1 starter validator; local advisory plan. Phase 2: schema/semantic validators and receiver apply preview/receipt, failure recovery, access enforcement. Phase 3: book scope and on-demand retrieval, privacy and deletion review. Phase 4: canonical package version only after interoperability test fixtures and rollback strategy; optional advanced mapping. Open decisions: precise existing authority record names, hash/canonicalization choice, runtime support for atomic multi-file commit, limits and receipt lifetime, conflict granularity, external backend ACL propagation and profile version name. Prefer conservative whole-membership revision first, refine only after measured contention. Existing advanced workload profile remains optional, with explicit mapping and no lossy downgrade.

### Recommendation register

```json
[
 {"id":"UAIX-R02-01","priority":"P0","recommendation":"Sparse registry and roster within one root","rationale":"Avoid shared truth duplication and startup expansion","affected_surfaces":["memory layout","retrieval"],"risk":"Competing owner records","verification_criteria":"Second QA changes roster/profile only plus receipt; shared canon unchanged"},
 {"id":"UAIX-R02-02","priority":"P0","recommendation":"Base-bound additive delta with preview and replay receipt","rationale":"Avoid destructive Update and lost writes","affected_surfaces":["package wizard","receiver"],"risk":"Partial commit or stale revision","verification_criteria":"Stale/replay/crash cases produce specified recovery"},
 {"id":"UAIX-R02-03","priority":"P0","recommendation":"Validate paths, hashes, scopes and protected owners","rationale":"Untrusted portable packages are attack surface","affected_surfaces":["validator","staging","authorization"],"risk":"Traversal or privilege escalation","verification_criteria":"All hostile fixtures rejected with unchanged active files"},
 {"id":"UAIX-R02-04","priority":"P0","recommendation":"Private retention with on-demand reports","rationale":"Protect shared and individual information","affected_surfaces":["storage","HTTP","exports"],"risk":"Alternate-path leaks or loss of evidence","verification_criteria":"Unauthorized access probes deny; accepted work and required evidence survive"},
 {"id":"UAIX-R02-05","priority":"P1","recommendation":"Keep closed starter and swarm v1 separate; version future package","rationale":"Compatibility and ordinary read-only/one-member support","affected_surfaces":["contract versions","migration"],"risk":"Unreviewed required files","verification_criteria":"Existing starter fixtures unchanged; explicit future adapter validates"}
]
```

## Sources

1. [E] IETF [RFC 6902 JSON Patch](https://www.rfc-editor.org/rfc/rfc6902.html), conditional test/patch pattern.
2. [E] IETF [RFC 8785 JSON Canonicalization](https://www.rfc-editor.org/rfc/rfc8785.html), deterministic digest representation.
3. [E] IETF [RFC 9110 HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html), conditional requests/lost-update pattern (analogy, not a required HTTP API).
4. [E] OWASP [Path Traversal Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.html).
5. [E] OWASP [File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), expanded archive limits.
6. [E] OWASP [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), deny by default and per-request authorization.
7. [B] Supplied UAIX brief 02, current workload and closed starter contract excerpts, owner requirements and scenarios A–C.
