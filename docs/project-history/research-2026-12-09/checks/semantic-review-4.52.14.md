# Scoped primary-claim reconciliation — 4.52.14

Date: 2026-12-09. Actual report passages reopened at the exact retained revision; scope is the cited statements below, not entire sections or compound sources. External sources consulted read-only; no UAIX origin or legacy-source repeat. All numbered evidence and figures preserved. No runtime changes, redistribution clearance or independent acceptance.

## S01-16 — R01 ### **3.1 Comparative Standards Matrix**
Original `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`; `agent-file-handoff/Improvement/UAIX Memory Lifecycle Architecture Research(1).md`; original source row 1101, passage 185–186 (LF-joined SHA-256 `9266585e6a71605360ff8373f0db70d3e1ed62e923613a89af7c74f4f8777143`).
Primary: https://json-schema.org/draft/2020-12/json-schema-validation.html#name-uniqueitems ; https://json-schema.org/draft/2020-12/.
Disposition: **scoped** — Draft 2020-12 Validation §§6.4.3, 6.5.4 and 7: uniqueItems compares complete array elements; dependentRequired requires properties; format annotation differs from assertion. Cannot guarantee uniqueness of one namespace inside differing objects, atomic local updates, or authority. Keep existing closed query grammar and R05 policy-gap probes. Stability blog/other keywords not fully rechecked.

## S01-17 — R01 ### **3.1 Comparative Standards Matrix**
Original `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`; `agent-file-handoff/Improvement/UAIX Memory Lifecycle Architecture Research(1).md`; original source row 1102, passage 185–188 (LF-joined SHA-256 `6e9ccc66e5932790b820a8cee65c50a6c35a7ebb00433176d65fbf8ea5e228ca`).
Primary: https://www.w3.org/TR/2015/REC-scxml-20150901/#LegalStateConfigurations.
Disposition: **scoped** — SCXML §3.11 defines valid configurations of active states, including parallel-state children. This is an execution notation, not proof of UAIX transition atomicity or authority; no SCXML implementation recommended as mandatory. Harel original paper not checked.

## S02-19 — R02 ### **3.1 Peer-Reviewed Findings on Long Context, Memory Decay, and Structured Grounding**
Original `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`; `agent-file-handoff/Improvement/UAIX Memory and Retrieval Architecture(1).md`; original source row 767, passage 169–171 (LF-joined SHA-256 `35d7289ded0bf274f93fa0069a492fa69134e645b69cb2ee2739b210fb981b46`).
Primary: https://proceedings.iclr.cc/paper_files/paper/2024/hash/8b4add8b0aa8749d80a34ca5d941c355-Abstract-Conference.html.
Disposition: **scoped** — ICLR 2024 primary abstract supports difficulty of intrinsic reasoning self-correction without external feedback, sometimes degradation. The receiving-agent corruption inference is an architectural risk hypothesis; no experiment here tests UAIX or proves universal inability to self-correct. Secondary commentary no longer necessary for this narrow claim.

## S03-14 — R03 ### **10.1 Source Register (S03-01 – S03-20)**
Original `1ffbee1eb4b5f65f895ab9ebc56b7f9ccb85425ca353d7fe24b855760d323a36`; `agent-file-handoff/Improvement/UAIX Security and Visibility Architecture(1).md`; original source row 567, passage 567–567 (LF-joined SHA-256 `686acbfbc7afcbb3e85fe10aef241e67f18acb8cf5e5f259fc7bd359c0d19cfc`).
Primary: https://labs.cloudsecurityalliance.org/agentic/agentic-nist-ai-rmf-profile-v1/.
Disposition: **scoped** — CSA page header dates 2026-03-27 and labels the white paper draft; executive summary proposes extensions to NIST RMF, not a NIST-issued normative profile. Treat the claimed gaps and categories as draft design analysis. Specific controls in §§3.1–3.4 and implementation acceptance remain open.

## S03-15 — R03 ### **10.1 Source Register (S03-01 – S03-20)**
Original `1ffbee1eb4b5f65f895ab9ebc56b7f9ccb85425ca353d7fe24b855760d323a36`; `agent-file-handoff/Improvement/UAIX Security and Visibility Architecture(1).md`; original source row 568, passage 568–568 (LF-joined SHA-256 `3e014fc9c3703fc53a769494320c8a0d808a8e698286c904a08b60252d068679`).
Primary: https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/.
Disposition: **scoped** — Official landing record confirms 2026 edition published 2025-12-09; risk guidance is not certification or evidence that UAIX implements controls. Full PDF taxonomy and individual mitigations not rechecked; preserve edition-specific risk IDs.

## S04-19 — R04 ### **3.1 Empirical Evidence From Long-Horizon Agent Benchmarks (2024–2026)**
Original `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md`; original source row 609, passage 96–96 (LF-joined SHA-256 `47b2c14adf5763e3b51be69943cea1f86c6006b976b8090fb95ef118a4b83180`).
Primary: https://www.anthropic.com/research/effective-harnesses-for-long-running-agents.
Disposition: **scoped** — First-party original describes initial environment, feature ledger, progress file and incremental sessions with basic end-to-end checks. Author experience is not a controlled comparison or independent UAIX evidence. Git commits in that harness do not grant this agent commit authority. Other SDK/Managed Agents references remain scoped.

## S04-21 — R04 ### **4.2 Workstream 2: Bounded Goal Lifecycle and Planning Paradigm Selection**
Original `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md`; original source row 611, passage 142–142 (LF-joined SHA-256 `396a9be4376a9392fa061c9efd7df4fa6f336d87a1bf949d9b2dddff4f8c6d9a`).
Primary: https://arxiv.org/html/2311.05772v2.
Disposition: **scoped** — Primary §5 ALFWorld paragraph links Table 2, not report source row Table 1. GPT-3.5 ADaPT gains 28.3 absolute points versus ReAct and Plan-and-Execute and 23.8 versus Try Again. These are task/environment-specific results; no guarantee for UAIX Loops, nor new orchestration authority.

## S04-22 — R04 ### **3.1 Empirical Evidence From Long-Horizon Agent Benchmarks (2024–2026)**
Original `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md`; original source row 612, passage 95–95 (LF-joined SHA-256 `eaf4e3b675f2b88d28b0b8bfd32c8e952fa977eab8976977d071bcc6d514ecbf`).
Primary: https://arxiv.org/html/2402.01622v4 ; https://arxiv.org/abs/2406.12045.
Disposition: **scoped** — TravelPlanner §3.4 formulas (1)–(2), Table 3 and §5.2 distinguish per-constraint micro and all-constraints-per-plan macro; gap alone does not prove the sequence caused earlier constraints to be violated. τ-bench primary abstract reports <50% task success and retail pass^8 <25% for then-evaluated agents; end database state and repeated reliability differ. Neither measures UAIX or independent receiver fidelity.

## S04-24 — R04 ### **3.1 Empirical Evidence From Long-Horizon Agent Benchmarks (2024–2026)**
Original `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md`; original source row 614, passage 93–93 (LF-joined SHA-256 `22f4fc1ce0aa3d19f8778c906d99b3b10cc584bd7c275571ac55bbf517ce5fb2`).
Primary: https://arxiv.org/html/2606.28480v1 ; https://arxiv.org/html/2512.18470v5.
Disposition: **scoped** — TUA-Bench primary abstract confirms 120 tasks and 65.8% for Claude Code Opus 4.8 max; arXiv header 26 June 2026 versus paper displayed 24 August date, retain both. SWE-EVO v5 confirms 48 tasks, seven repositories, mean 21 files and 874 tests; 25% SWE-EVO GPT-5.4 OpenHands versus 72.80% SWE-Bench Verified GPT-5.2 is not a controlled same-model comparison. No UAIX performance inference; causal failure taxonomy not fully rechecked.

## S04-25 — R04 ### **3.1 Empirical Evidence From Long-Horizon Agent Benchmarks (2024–2026)**
Original `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md`; original source row 615, passage 94–94 (LF-joined SHA-256 `524b5f67b7d959047c56b0871928b78e6ef5506a32453dd76ec685e8120ebc8e`).
Primary: https://openreview.net/forum?id=0zDStYC6Mk.
Disposition: **blocked** — Browser verification challenge instead of paper. No verification of 25/20 corpus counts, kappa, zero/one coverage, process metrics or peer-review status. Keep author-attributed numbers and explicitly blocked primary claim; do not retry absent new evidence.

## S05-17 — R05 ### **10.1 Source Register (**S05-01 **–** S05-20**)**
Original `2db86f8772b29e548bdf8b8abfbb0b13c7d8e52e6be0a9583ac7f6cf5f6a8f05`; `agent-file-handoff/Improvement/UAIX Multi-Agent Interoperability Analysis(1).md`; original source row 1093, passage 1093–1093 (LF-joined SHA-256 `77d9addc2a287cdb76818556fefd9da4004e0abcfe8555cacdc9f1fb3d5818d0`).
Primary: https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md.
Disposition: **scoped** — Pinned tagged spec abstract and overview establish event-data format and interoperable serialization, not delivery guarantees, authority, UAI checksum preimage or certification. Full individual extension verifiability subreference remains open.

## S06-21 — R06 ### **10.2 Source Register (S06-01 – S06-22)**
Original `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`; `agent-file-handoff/Improvement/UAIX Handoff and Memory Migration.md`; original source row 649, passage 649–649 (LF-joined SHA-256 `9ee9485498d0ac73db9e5c554b93c5b0715268d10310cfe3f0c9d3a156325bf5`).
Primary: https://github.com/gramps-project/gramps-web-api/security/advisories/GHSA-m5gr-86j6-99jp ; https://github.com/advisories/GHSA-p95f-9f9h-wwvh.
Disposition: **scoped** — CVE-2026-40258 concerns Gramps media archive path traversal. CVE-2026-29509 specifically concerns Patool tar extraction on older Python and character-prefix containment; distinguish TAR case from ZIP. This supports containment principle, not that UAIX depends on either library or has those CVEs. CVE-2026-39307 and other secondary sources not confirmed.

## S07-24 — R07 ### **3.3 Risk Governance, Personalization Bounds, and Psychometric Evaluation**
Original `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md`; original source row 855, passage 244–244 (LF-joined SHA-256 `bf679dfbaf5fe0f2f8bb25923004e30ef0911d4cb1033ffe035f072381b98922`).
Primary: https://www.nature.com/articles/s42256-025-01115-6.
Disposition: **scoped** — Peer-reviewed primary article describes measuring and shaping synthetic traits, including model-specific reliability and concurrent trait shaping. Supports separating source-byte identity from behavioral evaluation; does not validate the proposed five-axis rubric, fidelity of a named human, or activation of the current persona. Model/task/sample-specific results remain bounded.

## S07-26 — R07 ### **10.1 Source Register**
Original `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md`; original source row 857, passage 857–857 (LF-joined SHA-256 `4a43e9b85a039097d9572be29ab36f9126391271659935f5593f8eef5ca7a875`).
Primary: https://www.nature.com/articles/s42256-024-00820-y.
Disposition: **blocked** — Direct primary article inaccessible in this check. Do not independently attest specific I.R./S.R. taxonomy from secondary references; preserve proposed consent/rights boundaries under existing policy.

## S08-14 — R08 ### **10.1 Source Register (S08-01–S08-20)**
Original `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md`; original source row 475, passage 475–475 (LF-joined SHA-256 `4245f4d77200e8b7c073c4b4e1258402f64380c871ed2ae08142ff8c587cf821`).
Primary: https://www.w3.org/WAI/ARIA/apg/patterns/listbox/.
Disposition: **scoped** — APG listbox pattern explicitly excludes interacting with buttons/links/checkboxes within options. Keep reorder controls outside option roles or use a suitable native/grouped interface; do not assume custom widgets are accessible from markup alone. Combobox and old 1.1 note not fully rechecked.

## S08-16 — R08 ### **4.2 Create vs. Update Mental Models, Omission Semantics, and Actionable Error States**
Original `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md`; original source row 477, passage 140–140 (LF-joined SHA-256 `8dc826f330116fb9cad226600b3c8c4661947c4efdf1db8004d0d0208f7b295a`).
Primary: https://design-system.service.gov.uk/components/error-summary/.
Disposition: **scoped** — GOV.UK How it works requires focusing the summary, links to failing answers and matched inline wording. This is design-system guidance, not proof of WCAG failure from one generic string alone or proof of accessible UAIX implementation. Other three linked components/patterns remain scoped/open.

## S08-17 — R08 ### **10.1 Source Register (S08-01–S08-20)**
Original `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md`; original source row 478, passage 478–478 (LF-joined SHA-256 `b971c4007944c8523e53f447e6647b6b0cb377d0465761ec6b365ba8a2274900`).
Primary: https://designsystem.digital.gov/components/combo-box/.
Disposition: **scoped** — USWDS explicitly reports known assistive-technology usability concerns and suggests considering native Select. This supports native-first design, not universal >15-option mandatory cutoff or actual UAIX AT success. Other subreferences remain open.

## S09-15 — R09 ### **3.1 Comparative Analysis of Public Discovery and Interaction Mechanisms**
Original `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`; `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md`; original source row 725, passage 177–177 (LF-joined SHA-256 `fed1d31c3e3546db266f219a4e81f6a8daf66009fcd5a02bcef1a768d6fc3784`).
Primary: https://www.sitemaps.org/protocol.html.
Disposition: **scoped** — XML tag definitions: lastmod optional and date-only YYYY-MM-DD permitted; value reflects page modification, not sitemap generation. Each sitemap at most 50,000 URLs/50MB uncompressed. Separate vendor-specific recommendations and local desired canonical policy; no assertion that protocol mandates full UTC date/time or crawl freshness.

## S09-17 — R09 ### **10.1 Source Register (**S09-01**–**S09-22**)**
Original `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`; `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md`; original source row 727, passage 727–727 (LF-joined SHA-256 `4a724309f44c59ce3ee5bc1d81e3c05ffc9ac75ecfaa2064dc0a897fdb1958a1`).
Primary: https://developers.google.com/search/docs/specialty/international/localized-versions.
Disposition: **scoped** — Google Guidelines for all methods require self and alternate language links with fully qualified URLs; not a universal trailing-slash mandate or independent origin parity. Prior 16 local SSR observations remain local only. Other duplicate/locale-adaptive pages open.

## S09-21 — R09 ### **3.3 Search Engine, Answer Engine, and Generative Engine Evidence (2023–2026)**
Original `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`; `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md`; original source row 731, passage 241–241 (LF-joined SHA-256 `dd437a0491f928674b2d46de0ea2de59f379f0333ce83d4fe44c5839d8924469`).
Primary: https://aclanthology.org/2023.findings-emnlp.467/.
Disposition: **scoped** — Primary EMNLP Findings 2023 abstract: average 51.5% generated sentences fully citation-supported and 74.5% citations support associated sentence across four evaluated systems. Denominators differ; not present-day product or UAIX values. Per-system figures and later Tow/BBC secondary reports remain open.

## S09-22 — R09 ### **3.3 Search Engine, Answer Engine, and Generative Engine Evidence (2023–2026)**
Original `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`; `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md`; original source row 732, passage 248–248 (LF-joined SHA-256 `1228133e6e26e5ea964e82d6c8f50c734cffaa9fdf27ca49e41aefb121506c8b`).
Primary: https://arxiv.org/html/2311.09735v3.
Disposition: **scoped** — Primary KDD 2024 §§4–6: visibility gains up to 40% on benchmark, up to 37% on Perplexity; 30–40% relative position-adjusted word count vs 15–30% subjective impression; Table 2 rank-5 Cite Sources +115.1%, rank-1 -30.3%. Not citation recall or guarantee. Report source calls rank table Table 1; HTML caption says Table 2 (body cross-reference differs). No universal answer-block length or UAIX lift established.

## S10-19 — R10 ### **3.2 Synthesis of External Lessons and Approaches Explicitly Not Recommended**
Original `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`; `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md`; original source row 378, passage 93–93 (LF-joined SHA-256 `ee87e36a0b062b9728e6a2c2018ce702ee39e04d45058c3680b6adc884608439`).
Primary: https://semver.org/.
Disposition: **scoped** — SemVer clauses 1,3,6–10 require declared public API, immutable released contents, patch/minor/major compatibility rules and no build-metadata precedence effect. A numeric private handoff lineage is not necessarily SemVer API compliance. Preserve existing numeric policy and private vs deployment distinction; NuGet migration subreference remains open.

## S10-21 — R10 ### **3.2 Synthesis of External Lessons and Approaches Explicitly Not Recommended**
Original `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`; `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md`; original source row 380, passage 94–94 (LF-joined SHA-256 `e89b57e97975f4fcb74ed50e0ac0eba678f276568985a9a926e76e43b2675104`).
Primary: https://json-schema.org/draft/2020-12/ ; https://json-schema.org/draft/2020-12/json-schema-validation.html.
Disposition: **scoped** — Draft 2020-12 separates format annotation/assertion; uniqueItems does not ensure uniqueness by subproperty. Cross-version compatibility and extension namespaces need explicit policy, not schema PASS. OpenAPI dialect and maintainer unknown-keyword article not fully rechecked.

## S10-22 — R10 ### **3.1 Comparative Standards Evaluation Matrix**
Original `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`; `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md`; original source row 381, passage 85–85 (LF-joined SHA-256 `efa69a82d549108fe084aaf558cf07bb9f82d5848ea5e5ba50535deeec3fcd2e`).
Primary: https://www.w3.org/policies/process/20250818/ ; https://www.w3.org/policies/process/.
Disposition: **scoped** — 18 Aug 2025 Process §§6.2.3,6.5.3,6.5.5 distinguishes Class 5 registry-table changes within a registry definition from changes to the governing spec; report Class 1–4 taxonomy is a selected subset. Registry values do not define architectural/interoperability requirements. No W3C governance adoption or delegated registry authority asserted. QA guidance subreference open.

## S10-23 — R10 ### **3.1 Comparative Standards Evaluation Matrix**
Original `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`; `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md`; original source row 382, passage 86–86 (LF-joined SHA-256 `91b29b07aca80ec327a99bb6dd7a77dc85ddec92a1d35b34129220f5147bb980`).
Primary: https://www.rfc-editor.org/rfc/rfc6410.html.
Disposition: **scoped** — RFC 6410 abstract and §2 establish two maturity levels for IETF Standards Track; not all RFCs are standards and this does not certify UAIX or dictate its governance. Remaining RFC 2026/7127/9920 details not fully rechecked.

## Rights and remaining semantic dispositions
Actual root LICENSE.txt §§1–3 and 5 and NOTICE.txt distinguish UAIX-controlled material, generated outputs and separate third-party rights. They do not establish the right to publish these independently returned texts or their 32 embedded assets. All ten revision-level rights decisions remain protected local processing only; no new rights grant or separately authorized protected durable destination. No move, deletion or reclassification. No full-semantic flag promoted. Two primary accesses newly blocked; other remaining external, compound and author-simulation citations still open. Public regeneration and legacy blockers unchanged.

## Scope totals
23 scoped source-ID checks and two blocked primary accesses across all ten report families; 21 existing recommendation rows supplemented. No additional material finding IDs created: qualifications are attached to existing recommendations and scoped source receipts. No runtime milestone selected because no authorized coherent generator or independently justified source correction was established.
