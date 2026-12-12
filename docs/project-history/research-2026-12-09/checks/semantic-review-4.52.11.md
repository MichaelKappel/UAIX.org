# Focused substantive interoperability review — private candidate 4.52.11

Parent archive 4.52.10 SHA-256 3d7295727da5dde7e8f61233bcfb7a87727de5233159a638cd9c28f5c01d7dc2, 2,644 manifest members verified; ten owner-supplied original attachment hashes matched. No public mutation or report retirement. All prior figure receipts retained. This is a focused review, not complete report/rights attestation.

## Recommendation-specific dispositions

- **R05-01 — original line 1119, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Prior fixture placeholder verified again by actual PHP baseline: current-contract PASS and cryptographic_verification NOT TESTED. ConformanceRecordFactory::create hashes Json::encode of message plus result summary, not a declared self-excluded envelope; root key reordering changes the output checksum despite jcs label. RFC 8785 requires deterministic property sorting; changing labels or replacing placeholders alone cannot solve preimage incompatibility. Coordinate canonicalizer, preimage version, schema, record factory and independent vectors. See R05-F-01.

- **R05-02 — original line 1120, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Actual current-contract service accepts the existing pending_review + reviewed producer confidence fixture, while the cold_memory + approved mutation fails cold_memory_promotion_blocked (syntax-schema PASS). Producer label is not review authority; no memory promotion was attempted. Separate claim confidence, reviewer decision and runtime authorization; tighten only through coherent owner review.

- **R05-03 — original line 1121, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Current prebuilt conformance-levels.json has seven named levels, seven client levels L0–L6, AND v1_conformance_model levels L0–L5. Local generated UAI-1 page links conformance levels but raw HTML does not directly list L1–L7 (shortcodes not rendered here). Do not flatten distinct schemes or declare report-time L1–L4 verified from raw HTML. Coordinate R10-06 and R09-03 through canonical regeneration.

- **R05-04 — original line 1122, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Actual full ValidationService current-contract PASS when delivery.sequence changes from 5 to 6 while conversation.sequence remains 5. This establishes a local non-rejection, not precedence or ordering semantics. Define logical/transport scope before enforcing equality or deprecation, then test mismatched sequences and keyless parity.

- **R05-05 — original line 1123, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Actual JsonArtifactRepository resolves schema and registry separately for uai.task.status.v1, uai.agent.task-status.v1, uai.capability.profile.v1, uaix.capability-profile.v1 and uaix.spec-01.envelope.v1. These are distinct identifiers, not automatically aliases. SPEC-01 title is Canonical Envelope; identifier is uaix.spec-01.envelope.v1. Crosswalk mappings need explicit loss and compatibility tests; no automatic aliasing.

- **R05-06 — original line 1124, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Official MCP 2026-07-28 release confirms stateless core, MRTR, headers and formal extensions; Tasks extension uses explicit opt-in and task handles rather than a final result. Local UAIX-SPEC-0049 generated record lacks 2026-07-28 string; existing native MCP reference owner already records modern revision. Distinguish core and optional extension support, not a blanket claim of live SDK compatibility. Detailed SEP/authorization matrix and coherent regeneration remain pending.

- **R05-07 — original line 1125, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** A2A v1.0.1 primary specification retrieved: §8.3 supportedInterfaces and tenant matching, §8.4 optional signing with JCS, field presence and signatures field exclusion. This resolves that selected primary-source access gap, not origin bridge support. Preserve native task/tenant/error details and mapping loss; signature verifies signed card under trusted key, not runtime permission or result truth. Local Standards Fit lacks supportedInterfaces string. Remaining detailed mapping/error checks pending.

- **R05-08 — original line 1126, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Existing schemas/uaix-multi-agent-workload.schema.json already declares authority, agent_roster logical identities, project bindings, read/write scopes and configuration-and-evidence-only policy; example references credential principal rather than secret. Distinguish advanced workload record from proposed actor-scope envelope extension. Do not duplicate owner or automatically activate Multi-Agent; exact authority_ref verification remains external.

- **R05-09 — original line 1127, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Existing workload schema and example already declare coordinator_epoch, lease_duration_seconds and stale_worker_fencing; owner matm-coordination explicitly requires atomic effect-boundary checks. Report proposal of a new envelope extension is not proof of missing all fencing design. Fencing must reject stale operations at the actual authoritative resource with scoped token/epoch semantics; no runtime lock or monotonicity proof here.

- **R05-10 — original line 1128, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Actual stateless validator accepts altered fact with same input checksum and idempotency_key, while transport and runtime layers remain NOT TESTED. It does not establish replay receiver behavior. IETF Idempotency-Key draft -09 (2026-11-21) remains an Internet-Draft, not normative UAI code vocabulary. Define scoped operation identity, atomic compare/apply, retention and mismatched-payload rejection before runtime conformance claim.

- **R05-11 — original line 1129, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Actual service accepts current-contract and syntax-schema only; audit-replay scope throws unsupported-scope exception. At explicit frozen time 2026-12-09T22:38:00Z expired synthetic packet fails expired_message in current-contract and passes syntax-schema while policy layer stays FAIL. Structural historical inspection already possible; never call it successful historical policy validation or grant live authority. Separate historical evaluation time and immutable evidence from live eligibility.

- **R05-12 — original line 1130, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Actual native PHP current-contract and syntax-schema both PASS duplicate namespace with different purpose and unknown critical:true extension; proposed extension data property fails undeclared_field. GeneralValidationPolicy::validateExtensions only warns on invalid namespace. Unique whole-array items would not guarantee uniqueness by namespace property. Requires canonical extension registry, schema and validator/error ownership; new critical codes remain proposed. See R05-F-02.

- **R05-13 — original line 1131, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Eight agent schemas already verified; prebuilt registry, schema list and conformance pack contain 63 profile entries, and error registry has 26 message error and 92 validator issue entries. These are list counts, not distinct error coverage or all public routes tested. Earlier report blocked routes are not origin failure proof; no unavailable origin probe repeated.

- **R05-14 — original line 1132, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Existing local conformance-pack bridge_evidence_pack is reference-only, runtime_proxy_available=false. Do not claim the reference pack provides executed MCP/A2A interoperability. Proposed bridge packets require exact current schemas (extension data currently rejected), primary-version mappings, loss/redaction evidence, negative artifact trust tests and two consumers. No vendor SDK installation or external execution.

- **R05-15 — original line 1133, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Actual conformance ladder has L0–L6 client levels and separate named L1–L7 protocol conformance levels, plus L0–L5 declaration model. Preserve text-first access and typed blocker when capability missing; no invented trace identifiers, signatures, HSM or successful execution. Reconcile R10-06 before changing labels or default fields.

- **R05-16 — original line 1134, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Actual campaign README and dispatch guide already require independent source-free research briefs, owner-supplied returns and single integration review. Existing matm-coordination has scoped task ownership and role boundaries. This is a local precedent, not simulated or actual dispatched swarm acceptance. Preserve ordinary file-first flow; no parallel canonical writes, automatic grants or new service.

- **R05-17 — original line 1135, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Prior local 1.3.0 sparse Update and closed-query/SSR/browser receipts support narrow omission-preservation behavior; actual workspace profile unknown persona/Multi-Agent and prior AIWikis retained. This is not a real receiving-agent mutation/anchor-preservation proof or live Wizard inspectability. Reuse existing test receipts rather than reimplement completed correction.

- **R05-18 — original line 1136, ### **10.3 Complete Recommendation Register (**R05-01 **–** R05-18**)**:** Scenario 8 T05-01–10 explicitly NOT RUN. A single actual PHP implementation probe is not independent interoperability. Need independently implemented serializers/receivers, pinned profiles and expected loss, exact input/output bytes, negative and authority cases and scoped authorization; no recruitment, publication or synthetic independent claim in this private session.

- **R10-01 — original line 407, ### **10.4 Consolidated Recommendation Register Index**:** Prebuilt registry, schemas and conformance-pack profile_id lists each have 63 entries and exact ordered equality; this locally supersedes the specific machine-list divergence concern, not public prose/alias completeness or 63 passing fixtures. Separate message/agent/governance profile namespaces and inspect actual generated/localized views when regeneration unblocked.

- **R10-04 — original line 407, ### **10.4 Consolidated Recommendation Register Index**:** Actual ValidationService exposes syntax_schema and current_contract_policy verdicts separately; transport_binding, cryptographic_verification, runtime_authorization and reference_profiles are explicitly NOT TESTED. Expired and cold-approved mutations pass syntax and fail policy; placeholder/unknown-critical still pass current policy. Partial local support, not full layered conformance or semantic truth. Conformance export hash concern tracked R05-F-01.

- **R10-06 — original line 408, ### **10.4 Consolidated Recommendation Register Index**:** Actual conformance-levels.json includes levels L1–L7, capability_ladder L0–L6, and v1_conformance_model model_id uaix-v1-conformance-l0-l5 with six declaration levels. Distinct dimensions and claim scopes need explicit canonical crosswalk before renaming; CL/C proposals not implemented. No public source regeneration.

- **R10-07 — original line 408, ### **10.4 Consolidated Recommendation Register Index**:** Local 63 registry, schema-list and conformance-pack profile IDs align exactly; pack conformance_fixture_pack counts 4 valid and 25 invalid fixtures, not 63 independent executed tests. Core/extension inventories differ from fixture counts. Preserve R10-F-01 and release freshness as separate domain; no origin parity or execution inferred.

## R05 evidence table — exact original evidence rows (report-time evidence versus actual local)



- E05-01, original line 1102: Report-time public observation. Local raw generated page links conformance artifact; do not infer rendered ladder count.

- E05-02, original line 1103: Actual local 63 profile list, 8 agent profiles, distinct identifiers; origin not rechecked.

- E05-03, original line 1104: Local full service tested exact baseline and mutations. PASS does not verify checksum, identity or execution.

- E05-04, original line 1105: Local seven named protocol levels plus other ladders; no remote validator test.

- E05-05, original line 1106: Local contract 1.3.0 preserved; selected primary MCP/A2A retrieval succeeded, not live bridge mapping.

- E05-06, original line 1107: Report-time access blocked; no new origin probe.

- E05-07, original line 1108: Selected A2A v1.0.1 specification now accessible; local raw schema/registry lists available; other origin and independent tests remain blocked/not run.

- E05-08, original line 1109: Author-reported offline lifecycle simulation; not an independent run or full JCS proof.

- E05-09, original line 1110: Author-reported anomaly simulation; actual service accepts changed same-key packet; receiver behavior not tested.

- E05-10, original line 1111: Author-reported lease simulation; actual workload schema contains fencing guidance; no external storage gate tested.

- E05-11, original line 1112: Author simulation of proposed behavior; actual local service accepts duplicate namespaces and unknown critical, rejects data; no full Scenario 6 reproduction.

- E05-12, original line 1113: Author simulation; actual cold-memory approved negative fails policy, producer reviewed pending baseline passes. No external memory promotion tested.

## Selected primary sources checked

- [RFC 8785 §§3.1–3.2](https://datatracker.ietf.org/doc/html/rfc8785): I-JSON input and deterministic primitive/property serialization. Does not define UAIX checksum preimage. [RFC 7515](https://datatracker.ietf.org/doc/html/rfc7515): signing input and signature verification distinct from authorization.

- [Official MCP release 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/) and [Tasks extension](https://tasks.extensions.modelcontextprotocol.io/specification/2026-07-28/tasks): stateless core and negotiated explicit task handles; not a blanket replay or authority contract.

- [A2A v1.0.1 §§8.3–8.4](https://a2a-protocol.org/v1.0.1/specification/): interface preference and tenant matching; optional signing requires JCS, presence rules and exclusion of signatures field. Native trust and runtime execution remain distinct.

- [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) and [RFC 9207](https://www.rfc-editor.org/rfc/rfc9207.html): OAuth security and issuer identification, not evidence of UAI content review.

- [Idempotency-Key Internet-Draft -09](https://datatracker.ietf.org/doc/html/draft-ietf-httpapi-idempotency-key-header-09): revision -09 active, dated 2026-11-21 per IETF tracker. Report cites -08; both work in progress, not UAI normative error codes.

- [JSON Schema array uniqueness](https://json-schema.org/understanding-json-schema/reference/array): whole-item uniqueness is not uniqueness of one object property.

## Actual local validation scope

[Probe script](validator-probes-4.52.11.php) and [raw results](validator-probes-4.52.11.json) invoke existing JsonArtifactRepository, ValidationService and FrozenClock, with unchanged synthetic public example and isolated in-memory changes. Nine cases in each of two validation scopes (18 result records). Both root orders are syntactically and policy valid yet output checksums differ. Baseline, sequence mismatch, duplicate namespace, unknown critical and changed same-key body are current-contract valid; optional extension data, expired message and cold-approved are invalid. Syntax-schema excludes policy errors from valid flag. Unsupported audit-replay scope rejects. All result layers explicitly distinguish untested transport, crypto, runtime and reference profiles. This is observation, not 18 passing acceptance tests. No PHP validator/runtime/schema/fixture mutation.

Actual prebuilt conformance/registry/schema IDs exactly aligned locally; count domains distinct. Advanced workload schema and example already include coordinator_epoch, lease_duration_seconds, stale_worker_fencing and portable evidence-only policy.

## Remaining scope

All ten originals remain protected active. R05 all 18 recommendation passages and 12 evidence rows now have focused notes; R10 four overlapping recommendations advanced. R01/R02/R03/R04/R06 remaining primary sources, R07/R08/R09/R10 unresolved full text and detailed citations, redistribution rights and separately authorized durable retention remain open. No evidence from source-free research grants external authority. No runtime implementation selected; current P0 issues require coordinated contract ownership and regeneration.
