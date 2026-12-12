# Scoped claim and rights reconciliation — 4.52.15

Date: 2026-12-09. Original report passages reopened at exact revision. This receipt advances specific previously open source claims, not full sections or independent acceptance. No previously blocked legacy/origin or figure probe repeated.

## S02-21 — R02 ### **3.1 Peer-Reviewed Findings on Long Context, Memory Decay, and Structured Grounding**
Original `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`; `agent-file-handoff/Improvement/UAIX Memory and Retrieval Architecture(1).md`; source row 769, passage 176–176 (LF-joined SHA-256 `0da82ce1fc734a8178ed36300e36b7880d4dc3b0d2a7e131a4c9731decee4248`).
Reference: https://www.sentra.app/articles/longmemeval-benchmark.
Disposition: **scoped-secondary** — Vendor article updated October 8 2026, confirms it is secondary analysis; organizational-memory limitations are an author interpretation, not an independent experiment on UAIX. Retain token-scale claims as attributed, not measured in this root.

## S02-22 — R02 ### **3.1 Peer-Reviewed Findings on Long Context, Memory Decay, and Structured Grounding**
Original `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`; `agent-file-handoff/Improvement/UAIX Memory and Retrieval Architecture(1).md`; source row 770, passage 193–196 (LF-joined SHA-256 `9911a6a9ddc4b4e4f6b2f1638ac2d04ee4e50e3d0ba20fc1e3de8e0cfbef57b6`).
Reference: https://www.cognee.ai/agent-memory-evaluation-datasets-benchmarks.
Disposition: **blocked** — Exact URL inaccessible via web retrieval. No independent verification of the benchmark comparison. Preserve the attribution and do not retry without new evidence.

## S02-23 — R02 ### **3.1 Peer-Reviewed Findings on Long Context, Memory Decay, and Structured Grounding**
Original `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`; `agent-file-handoff/Improvement/UAIX Memory and Retrieval Architecture(1).md`; source row 771, passage 197–198 (LF-joined SHA-256 `4ee75a1c71dbdbc17a847ac5fd0c11d773727e3411e5c4d1a4c3162ac706c7f2`).
Reference: https://awareness.market/en/benchmarks.
Disposition: **scoped-secondary** — Vendor page explicitly reports 96.0% recall@5, Apple M1, zero LLM calls and 4.2 seconds/query. This verifies attribution only, not accuracy, reproducibility, comparative rank or UAIX performance. V2 leaderboard and runtime claims remain unverified.

## S02-24 — R02 ### **10.1 Source Register (**S02-01 **through** S02-24**)**
Original `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`; `agent-file-handoff/Improvement/UAIX Memory and Retrieval Architecture(1).md`; source row 772, passage 772–772 (LF-joined SHA-256 `bae48bc7da358bcf751c2fb46d1df0280e5cd14f655bfcb563392cbd05a234e9`).
Reference: report-author local simulation; no external source.
Disposition: **author-reported** — The source-register row explicitly identifies author-local synthetic Project Lantern scenarios. No standalone fixture bundle in actual report intake; report output claims do not substitute for independent reproduction. Keep source-status author-reported; existing local gate and retrieval probes measure distinct properties.

## S04-14 — R04 ### **4.5 Workstream 5: Agentic Harness Architecture vs. Portable UAIX Records**
Original `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md`; source row 604, passage 169–169 (LF-joined SHA-256 `d080da0b49af2090fab4e24d833f7a18de8fb5f9b40e334e933265930c53acb8`).
Reference: https://openai.github.io/openai-agents-python/running_agents/ ; https://openai.github.io/openai-agents-python/handoffs/.
Disposition: **scoped-primary** — RunConfig.run_handoff_input_guardrails defaults False; enabling waits for destination input guardrails before its first model call after each handoff. Input filters shape context, not authority. No claim that all guardrails are skipped or SDK behavior grants UAIX role binding; other compound subclaims and prior HITL blocked access retained.

## S04-17 — R04 ### **3.2 Comparative Analysis of Six Orchestration, Planning, and Durability Approaches**
Original `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md`; source row 607, passage 108–108 (LF-joined SHA-256 `bb2afb5aaf6fdf1f33bc88f253139f21986f3e1331bc27447c465a8897e7a004`).
Reference: https://docs.temporal.io/encyclopedia/detecting-activity-failures.
Disposition: **scoped-primary** — What happens to an attempt that times out: retry can overlap an earlier attempt, late results discarded with NOT_FOUND; heartbeat cancellation delivery can be throttled and worker behavior differs across SDKs. Cancellation notification is not proof code or external effects stopped. Existing UAIX fencing proposal needs actual atomic resource enforcement; no mandatory Temporal dependency. Retry-default subreferences not fully checked.

## S07-21 — R07 ### **3.1 Instruction Hierarchy and Runtime Safety Precedence**
Original `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md`; source row 852, passage 194–198 (LF-joined SHA-256 `fa524f9963226891db64eee0604e350a7bb067e6bda14116708eb45b5bb80bd8`).
Reference: https://model-spec.openai.com/2025-12-18.html.
Disposition: **scoped-primary** — Pinned 2025-12-18 Model Spec distinguishes instruction authority and untrusted data, a provider behavior target. It is not a universal UAIX operational grant, mutation gate or implementation proof. October 2026 secondary reporting not reverified.

## S07-22 — R07 ### **3.1 Instruction Hierarchy and Runtime Safety Precedence**
Original `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md`; source row 853, passage 192–193 (LF-joined SHA-256 `eecadb91912845b9bb4fd11594a4a7b87f33dbbdb4714a32972fd2745da633fa`).
Reference: https://arxiv.org/abs/2404.13208 ; https://openai.com/index/the-instruction-hierarchy/.
Disposition: **scoped-primary** — Original 2024 abstract and first-party research page describe training to prioritize privileged instructions and selectively disregard conflicting lower-privilege instructions. Does not establish deterministic prompt isolation or validate the report’s follow-up single-token judge attack numbers; those secondary and compound studies remain open.

## S08-15 — R08 ### **2.3 Verified Observations, Preserved Conflicting Claims, Hypotheses, and Unavailable Evidence**
Original `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md`; source row 476, passage 82–82 (LF-joined SHA-256 `014189768a717c897cc8b4ab883218997b0ff483701cdeabec2049ec7fc9da5f`).
Reference: https://www.w3.org/International/articles/article-text-size/ ; https://www.w3.org/International/questions/qa-css-lang.
Disposition: **scoped-primary** — W3C i18n text-size guidance supports reflow and avoiding tight fixed containers; language styling favors :lang, including language subtags. Expansion rates are examples/estimates, not guaranteed per translation. SSR identical labels do not establish overflow or AT failure; measure actual localized UI at applicable dimensions. Remaining compound article open.

## S08-18 — R08 ### **4.2 Create vs. Update Mental Models, Omission Semantics, and Actionable Error States**
Original `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md`; source row 479, passage 139–140 (LF-joined SHA-256 `9576c41bfd8d1bda17fbfa4910b8bd48f559732ef00017095b628d57b0f268fc`).
Reference: https://www.nngroup.com/articles/error-message-guidelines/ ; https://www.nngroup.com/videos/progressive-disclosure/.
Disposition: **scoped-primary** — NN/g error guidance (May 14 2023) supports visible, constructive recovery communication and respecting user effort. Progressive disclosure is design guidance, not a mandatory two-branch control or proof of WCAG failure. No actual UAIX user research or video transcript verification claimed; direct local generic error observed in earlier SSR receipts.

## S09-14 — R09 ### **3.2 HTTP Semantics, Crawl Governance, and AI Preference Standards**
Original `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`; `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md`; source row 724, passage 206–210 (LF-joined SHA-256 `aeaeb925ab9037f8332b9f47e1daba5ccf8108eb54398bc554254f9af4328334`).
Reference: https://www.rfc-editor.org/info/rfc9969/.
Disposition: **scoped-primary** — RFC 9969 is May 2026 Informational Report from the IAB Workshop on AI-CONTROL (workshop September 2024). Sections 2.3.1–2.3.3 describe participant views on robots, embedded preferences and registries. Section 3.1.1 explicitly leaves enforcement and registry solutions out of initial scope. Not a normative AI preferences protocol or evidence of enforceability.

## S09-19 — R09 ### **3.1 Comparative Analysis of Public Discovery and Interaction Mechanisms**
Original `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`; `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md`; source row 729, passage 179–179 (LF-joined SHA-256 `b6e45ab6416f9b0515cbafdee9ac38237039fbf84c839b915a1a4632a0493f35`).
Reference: https://llmstxt.org/ ; https://llmstxt.org/changes.html.
Disposition: **scoped-primary** — Community proposal v2 August 2026, v2.1 November 2026, not August as table suggests. v2.1 allows relative links with optional Base URL, H3/deeper preamble and optional H2 summary paragraphs; Optional section convention dropped. Advisory only; do not promise crawler adoption, ranking or authorization. No regeneration of local discovery files.

## S10-25 — R10 ### **3.1 Comparative Standards Evaluation Matrix**
Original `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`; `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md`; source row 384, passage 88–88 (LF-joined SHA-256 `8938ef4411f373d928705a1b4dd6fc782188083edca2ff91943c004e97743f1c`).
Reference: https://www.iso.org/standard/81870.html ; https://www.iso.org/standard/93810.html?browse=tc ; https://spdx.dev/use/specifications/ ; https://cyclonedx.org/docs/1.7/json/.
Disposition: **scoped-primary** — ISO/IEC 5962:2021 is SPDX V2.2.1, not 2.3; ISO catalogue marks first edition withdrawn and second edition SPDX 3.0 appears in the December 2026 catalogue, with retrieved variants differing on publication status. SPDX project lists 3.0 current and 2.3 previous. CycloneDX v1.7 JSON identifies October 2025 and ECMA-424 second edition. BOM format, declared license and provenance are not rights adjudication or proof of inventory completeness. Exact new edition release-state and remaining compound references unresolved.

## Rights decision
Per-original non-clearance receipts: checks/rights-review-4.52.15.md. All ten originals remain protected, no retirement. No section fully attested based on this scoped review.

## Scope totals
13 source-ID dispositions: nine scoped primary, two scoped secondary, one blocked, one author-reported; 30 recommendation records supplemented. All existing 227 IDs preserved. No runtime milestone justified.
