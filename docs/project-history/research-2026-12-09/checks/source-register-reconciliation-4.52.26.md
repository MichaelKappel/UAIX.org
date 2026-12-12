# Source-register reconciliation and remaining verification — 4.52.16

One row per original numbered Sxx-yy source entry, with exact original line. A scoped primary check never clears a compound citation or all claims; unresolved/blocked rows are explicit. Local locator only means exact bytes exist, not origin parity. Report-specific rights remain open. Do not re-probe unavailable origin/legacy stores without new evidence.

## R01 — `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`

- S01-01 (line 1086) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: memory-setup-contract.json @ 64ed9be8ff39c9f145d745b1c52d5036e9d66e1d6d9563162e9bd17331e49266.

- S01-02 (line 1087) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: agent-setup.txt @ 11e3e6c3a58b6848836a25d27cf4fbb8778275571b38e4ceee4aaccbdd401222.

- S01-03 (line 1088) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S01-04 (line 1089) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/update.txt @ c052958017288b02dda577377976a5f54795570828f9e3749810f4fdf68bf664.

- S01-05 (line 1090) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/repair-verification.txt @ 5e9e5a3d854fb832d1d76051e73d3ea6743b8ab94641c7c4d435136a2a994dd3.

- S01-06 (line 1091) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/open-project.txt @ 5615591c085d262cdab473a5d6dd32f14470715e5076a24567934e4a2db5a128.

- S01-07 (line 1092) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/finish-project.txt @ 6ecdf7133f13c6c4aed2335888affbf08d28bb5ff79613eb9532bde286d6cf1c.

- S01-08 (line 1093) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/add-project-type.txt @ f2487ed5216ed4aa179c65172b090b3bc0b1b8b591ada2c9d031f027fe05ff8b.

- S01-09 (line 1094) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/individual-work.txt @ d47e5484de629e1261d15d5c03ebc521ab380eed8602f222f3218510bbb7754a.

- S01-10 (line 1095) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: docs/project-types/agent-memory-setup.html @ 7d85382ab3b12790ce63b899ade2b639f963d893e2579ca4f818f547da2cb351.

- S01-11 (line 1096) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S01-12 (line 1097) — prior scoped primary receipt. RFC 9110 safe semantics only; representation/conditional requests remain open. Receipt: checks/semantic-review-4.52.12.md.

- S01-13 (line 1098) — scoped primary check this pass. RFC 7396 §2: null removes an object member; arrays are replaced wholesale. This patch algebra is not a rule for UAIX unknown/omitted state. Receipt: checks/semantic-review-4.52.13.md.

- S01-14 (line 1099) — scoped primary check this pass. RFC 6902 §§4–5: test/operation failure and HTTP PATCH atomicity; a local file write is not inherently an atomic transaction. Receipt: checks/semantic-review-4.52.13.md.

- S01-15 (line 1100) — scoped primary check this pass. SSA apply conflicts are server-enforced, can be forced, and ordinary update does not fail on field-manager conflicts; digest tracking alone cannot provide the same protection. ApplySet subreference not checked. Receipt: checks/semantic-review-4.52.13.md.

- S01-16 (line 1101) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** Draft 2020-12 Validation §§6.4.3, 6.5.4 and 7: uniqueItems compares complete array elements; dependentRequired requires properties; format annotation differs from assertion. Cannot guarantee uniqueness of one namespace inside differing objects, atomic local updates, or authority. Keep existing closed query grammar and R05 policy-gap probes. Stability blog/other keywords not fully rechecked. Primary: https://json-schema.org/draft/2020-12/json-schema-validation.html#name-uniqueitems ; https://json-schema.org/draft/2020-12/. Receipt: checks/semantic-review-4.52.14.md.

- S01-17 (line 1102) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** SCXML §3.11 defines valid configurations of active states, including parallel-state children. This is an execution notation, not proof of UAIX transition atomicity or authority; no SCXML implementation recommended as mandatory. Harel original paper not checked. Primary: https://www.w3.org/TR/2015/REC-scxml-20150901/#LegalStateConfigurations. Receipt: checks/semantic-review-4.52.14.md.

- S01-18 (line 1103) — prior scoped primary receipt. RFC 9111 no-store/private and 4.52.12 RFC 9309 access boundary; not full caching proof. Receipt: checks/semantic-review-4.52.7.md.

## R02 — `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`

- S02-01 (line 749) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: memory-setup-contract.json @ 64ed9be8ff39c9f145d745b1c52d5036e9d66e1d6d9563162e9bd17331e49266.

- S02-02 (line 750) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S02-03 (line 751) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S02-04 (line 752) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S02-05 (line 753) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S02-06 (line 754) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S02-07 (line 755) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S02-08 (line 756) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S02-09 (line 757) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S02-10 (line 758) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S02-11 (line 759) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S02-12 (line 760) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S02-13 (line 761) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S02-14 (line 762) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: docs/project-types/private-memory-access.html @ 6051537e6e3c7f9032fba3761b7fb1d25ef936b84fcc4898ced4e75a1ea2f8cb.

- S02-15 (line 763) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S02-16 (line 764) — prior scoped primary receipt. PROV-O derivation/attribution not truth/rights. Receipt: checks/semantic-review-4.52.9.md.

- S02-17 (line 765) — prior scoped primary receipt. SHACL 2017 §3.4; draft variants not verified. Receipt: checks/semantic-review-4.52.9.md.

- S02-18 (line 766) — prior scoped primary receipt. Lost in the Middle experiment scope, not universal ordering. Receipt: checks/semantic-review-4.52.9.md.

- S02-19 (line 767) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** ICLR 2024 primary abstract supports difficulty of intrinsic reasoning self-correction without external feedback, sometimes degradation. The receiving-agent corruption inference is an architectural risk hypothesis; no experiment here tests UAIX or proves universal inability to self-correct. Secondary commentary no longer necessary for this narrow claim. Primary: https://proceedings.iclr.cc/paper_files/paper/2024/hash/8b4add8b0aa8749d80a34ca5d941c355-Abstract-Conference.html. Receipt: checks/semantic-review-4.52.14.md.

- S02-20 (line 768) — prior scoped primary receipt. LongMemEval Table 2(b) ranges and commercial system comparison; no UAIX measurements. Receipt: checks/semantic-review-4.52.10.md.

- S02-21 (line 769) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.15 scoped-secondary check:** Vendor article updated October 8 2026, confirms it is secondary analysis; organizational-memory limitations are an author interpretation, not an independent experiment on UAIX. Retain token-scale claims as attributed, not measured in this root. Reference: https://www.sentra.app/articles/longmemeval-benchmark. Receipt: checks/semantic-review-4.52.15.md.

- S02-22 (line 770) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.15 blocked check:** Exact URL inaccessible via web retrieval. No independent verification of the benchmark comparison. Preserve the attribution and do not retry without new evidence. Reference: https://www.cognee.ai/agent-memory-evaluation-datasets-benchmarks. Receipt: checks/semantic-review-4.52.15.md.

- S02-23 (line 771) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.15 scoped-secondary check:** Vendor page explicitly reports 96.0% recall@5, Apple M1, zero LLM calls and 4.2 seconds/query. This verifies attribution only, not accuracy, reproducibility, comparative rank or UAIX performance. V2 leaderboard and runtime claims remain unverified. Reference: https://awareness.market/en/benchmarks. Receipt: checks/semantic-review-4.52.15.md.

- S02-24 (line 772) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.15 author-reported check:** The source-register row explicitly identifies author-local synthetic Project Lantern scenarios. No standalone fixture bundle in actual report intake; report output claims do not substitute for independent reproduction. Keep source-status author-reported; existing local gate and retrieval probes measure distinct properties. Reference: author-reported simulation. Receipt: checks/semantic-review-4.52.15.md.

## R03 — `1ffbee1eb4b5f65f895ab9ebc56b7f9ccb85425ca353d7fe24b855760d323a36`

- S03-01 (line 554) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S03-02 (line 555) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S03-03 (line 556) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: memory-setup-contract.json @ 64ed9be8ff39c9f145d745b1c52d5036e9d66e1d6d9563162e9bd17331e49266.

- S03-04 (line 557) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S03-05 (line 558) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S03-06 (line 559) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S03-07 (line 560) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S03-08 (line 561) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S03-09 (line 562) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: uaix-project-types.html @ 1ed857957c476376b1f1d9a3de0450d0759d5aac39d00559c028bdd5e0712775.

- S03-10 (line 563) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/update.txt @ c052958017288b02dda577377976a5f54795570828f9e3749810f4fdf68bf664.

- S03-11 (line 564) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/repair-verification.txt @ 5e9e5a3d854fb832d1d76051e73d3ea6743b8ab94641c7c4d435136a2a994dd3.

- S03-12 (line 565) — scoped primary check this pass. Official SP 800-207 publication record; abstract distinguishes resource-focused access and no implicit trust from location/ownership. This is architectural guidance, not proof UAIX enforces it; PDF/section-by-section not reviewed here. Receipt: checks/semantic-review-4.52.13.md.

- S03-13 (line 566) — scoped primary check this pass. Official NIST AI 600-1 publication record for GenAI RMF profile. Publication identity/scope only; report’s exact action/risk crosswalk requires full-text mapping. No NIST conformance claim. Receipt: checks/semantic-review-4.52.13.md.

- S03-14 (line 567) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** CSA page header dates 2026-03-27 and labels the white paper draft; executive summary proposes extensions to NIST RMF, not a NIST-issued normative profile. Treat the claimed gaps and categories as draft design analysis. Specific controls in §§3.1–3.4 and implementation acceptance remain open. Primary: https://labs.cloudsecurityalliance.org/agentic/agentic-nist-ai-rmf-profile-v1/. Receipt: checks/semantic-review-4.52.14.md.

- S03-15 (line 568) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** Official landing record confirms 2026 edition published 2025-12-09; risk guidance is not certification or evidence that UAIX implements controls. Full PDF taxonomy and individual mitigations not rechecked; preserve edition-specific risk IDs. Primary: https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/. Receipt: checks/semantic-review-4.52.14.md.

- S03-16 (line 569) — prior scoped primary receipt. OWASP 2025/2026 excessive-agency numbering; other mappings open. Receipt: checks/semantic-review-4.52.7.md.

- S03-17 (line 570) — prior scoped primary receipt. RFC 9111 cache/privacy distinction; RFC 9110 §9.2.1 in 4.52.12. Receipt: checks/semantic-review-4.52.7.md.

- S03-18 (line 571) — prior scoped primary receipt. SLSA v1.2 Source levels and Build verification, not UAIX conformance. Receipt: checks/semantic-review-4.52.8.md.

- S03-19 (line 572) — prior scoped primary receipt. C2PA 2.5 trust/verification scope, not claim truth. Receipt: checks/semantic-review-4.52.8.md.

- S03-20 (line 573) — prior scoped primary receipt. Git ignore, secret rotation/history remediation; no incident execution; remaining sources open. Receipt: checks/semantic-review-4.52.7.md.

## R04 — `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`

- S04-01 (line 586) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: memory-setup-contract.json @ 64ed9be8ff39c9f145d745b1c52d5036e9d66e1d6d9563162e9bd17331e49266.

- S04-02 (line 587) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/loops.txt @ 791f414ab5f0308aabc992d9003012311ecbff693eeb54ba86dc33b75f0b64f4.

- S04-03 (line 588) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/update.txt @ c052958017288b02dda577377976a5f54795570828f9e3749810f4fdf68bf664.

- S04-04 (line 589) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/individual-work.txt @ d47e5484de629e1261d15d5c03ebc521ab380eed8602f222f3218510bbb7754a.

- S04-05 (line 590) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/repair-verification.txt @ 5e9e5a3d854fb832d1d76051e73d3ea6743b8ab94641c7c4d435136a2a994dd3.

- S04-06 (line 591) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S04-07 (line 592) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S04-08 (line 593) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S04-09 (line 594) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S04-10 (line 595) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S04-11 (line 596) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S04-12 (line 597) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S04-13 (line 598) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S04-14 (line 604) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.15 scoped-primary check:** RunConfig.run_handoff_input_guardrails defaults False; enabling waits for destination input guardrails before its first model call after each handoff. Input filters shape context, not authority. No claim that all guardrails are skipped or SDK behavior grants UAIX role binding; other compound subclaims and prior HITL blocked access retained. Reference: https://openai.github.io/openai-agents-python/running_agents/ ; https://openai.github.io/openai-agents-python/handoffs/. Receipt: checks/semantic-review-4.52.15.md.

- S04-15 (line 605) — prior scoped primary receipt. LangGraph interrupt re-execution and side effects; full compound source open. Receipt: checks/semantic-review-4.52.10.md.

- S04-16 (line 606) — prior scoped primary receipt. Temporal activity idempotency and retry distinction. Receipt: checks/semantic-review-4.52.10.md.

- S04-17 (line 607) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.15 scoped-primary check:** What happens to an attempt that times out: retry can overlap an earlier attempt, late results discarded with NOT_FOUND; heartbeat cancellation delivery can be throttled and worker behavior differs across SDKs. Cancellation notification is not proof code or external effects stopped. Existing UAIX fencing proposal needs actual atomic resource enforcement; no mandatory Temporal dependency. Retry-default subreferences not fully checked. Reference: https://docs.temporal.io/encyclopedia/detecting-activity-failures. Receipt: checks/semantic-review-4.52.15.md.

- S04-18 (line 608) — prior scoped primary receipt. Temporal retry policy, non-retryable failures only. Receipt: checks/semantic-review-4.52.10.md.

- S04-19 (line 609) — scoped primary check this pass. Effective harnesses article, experiment and footnote 1: same system prompt/tools/harness, different initial user prompts. Compaction failure patterns and incremental coding artifacts described; not evidence for distinct independent agents or universal effect size. Receipt: checks/semantic-review-4.52.13.md. **4.52.14 scoped check:** First-party original describes initial environment, feature ledger, progress file and incremental sessions with basic end-to-end checks. Author experience is not a controlled comparison or independent UAIX evidence. Git commits in that harness do not grant this agent commit authority. Other SDK/Managed Agents references remain scoped. Primary: https://www.anthropic.com/research/effective-harnesses-for-long-running-agents. Receipt: checks/semantic-review-4.52.14.md.

- S04-20 (line 610) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.16 scoped-partial check:** University repository metadata confirms Georgievski and Aiello 2015, Artificial Intelligence 222:124–156. Earlier authors’ overview describes hierarchy; Yao et al. abstract confirms interleaved reasoning and action. Exact journal full-text retrieval failed; formal tuple, comparative claim about all HTNs committing upfront, and compound corroborating papers remain unverified. No universal FSM or depth policy follows. Reference: https://research.rug.nl/en/publications/htn-planning-overview-comparison-and-beyond/ ; https://arxiv.org/abs/1403.7426 ; https://arxiv.org/abs/2210.03629. Receipt: checks/semantic-review-4.52.16.md.

- S04-21 (line 611) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** Primary §5 ALFWorld paragraph links Table 2, not report source row Table 1. GPT-3.5 ADaPT gains 28.3 absolute points versus ReAct and Plan-and-Execute and 23.8 versus Try Again. These are task/environment-specific results; no guarantee for UAIX Loops, nor new orchestration authority. Primary: https://arxiv.org/html/2311.05772v2. Receipt: checks/semantic-review-4.52.14.md.

- S04-22 (line 612) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** TravelPlanner §3.4 formulas (1)–(2), Table 3 and §5.2 distinguish per-constraint micro and all-constraints-per-plan macro; gap alone does not prove the sequence caused earlier constraints to be violated. τ-bench primary abstract reports <50% task success and retail pass^8 <25% for then-evaluated agents; end database state and repeated reliability differ. Neither measures UAIX or independent receiver fidelity. Primary: https://arxiv.org/html/2402.01622v4 ; https://arxiv.org/abs/2406.12045. Receipt: checks/semantic-review-4.52.14.md.

- S04-23 (line 613) — scoped primary check this pass. Publisher leaderboard row for Claude Opus 4.8 max batched: 20.6% binary, 54.8% partial. Dynamic leaderboard, not archived release rank; later 44.3/77.7 pair not found on this page, do not reject or certify it; exact OSWorld 2.1 source and paper remain unresolved. Receipt: checks/semantic-review-4.52.13.md.

- S04-24 (line 614) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** TUA-Bench primary abstract confirms 120 tasks and 65.8% for Claude Code Opus 4.8 max; arXiv header 26 June 2026 versus paper displayed 24 August date, retain both. SWE-EVO v5 confirms 48 tasks, seven repositories, mean 21 files and 874 tests; 25% SWE-EVO GPT-5.4 OpenHands versus 72.80% SWE-Bench Verified GPT-5.2 is not a controlled same-model comparison. No UAIX performance inference; causal failure taxonomy not fully rechecked. Primary: https://arxiv.org/html/2606.28480v1 ; https://arxiv.org/html/2512.18470v5. Receipt: checks/semantic-review-4.52.14.md.

- S04-25 (line 615) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 blocked check:** Browser verification challenge instead of paper. No verification of 25/20 corpus counts, kappa, zero/one coverage, process metrics or peer-review status. Keep author-attributed numbers and explicitly blocked primary claim; do not retry absent new evidence. Primary: https://openreview.net/forum?id=0zDStYC6Mk. Receipt: checks/semantic-review-4.52.14.md.

- S04-26 (line 616) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.16 scoped-partial check:** Final GenAI Profile introduction identifies voluntary risk-management guidance. NIST 2025 ARIA pilot report and 2026 planning manual metadata identify model, red-team and field testing; useful corroboration, not the exact August 2024 plan or all cited AI 100-1 sections. Four-plane UAIX evidence separation remains project-specific, not a NIST mandate or certification. Reference: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf ; https://www.nist.gov/publications/assessing-risks-and-impacts-ai-aria-pilot-evaluation-report ; https://www.nist.gov/publications/aria-evaluation-planning-manual-elements-aria-style-ai-evaluations. Receipt: checks/semantic-review-4.52.16.md.

## R05 — `2db86f8772b29e548bdf8b8abfbb0b13c7d8e52e6be0a9583ac7f6cf5f6a8f05`

- S05-01 (line 1077) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S05-02 (line 1078) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: memory-setup-contract.json @ 64ed9be8ff39c9f145d745b1c52d5036e9d66e1d6d9563162e9bd17331e49266.

- S05-03 (line 1079) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S05-04 (line 1080) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S05-05 (line 1081) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S05-06 (line 1082) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S05-07 (line 1083) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S05-08 (line 1084) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S05-09 (line 1085) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S05-10 (line 1086) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S05-11 (line 1087) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S05-12 (line 1088) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S05-13 (line 1089) — scoped primary check this pass. Pinned Base Protocol §Statelessness and communication patterns; MRTR is separate from normal result and subscribe/notify. Stateless request context does not make side effects replay-safe. Tools specification https://modelcontextprotocol.io/specification/2026-07-28/server/tools. Complete SEP and extension authorization crosswalk remains open. Receipt: checks/semantic-review-4.52.13.md.

- S05-14 (line 1090) — scoped primary check this pass. Official RC explanation: MRTR input_required, Mcp-Method/Name, ttlMs/cacheScope and trace context; Tasks is a negotiated extension. RC explanation not normative substitute for pinned final spec; prior 4.52.11 release and Tasks receipt retained. Receipt: checks/semantic-review-4.52.13.md.

- S05-15 (line 1091) — scoped primary check this pass. §4.1.6 exactly one of text/raw/url/data, §4.1.7 artifact identity/parts, §9.5 standard JSON-RPC error code/message and data array, §11 HTTP+JSON error binding. A2A-specific ErrorInfo does not mean both bindings use identical google.rpc.Status envelopes. v1.0.1 signing/interface evidence retained separately. Receipt: checks/semantic-review-4.52.13.md.

- S05-16 (line 1092) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.16 deferred-secondary check:** The compound secondary migration guides were not individually fetched in this pass. Earlier actual bridge negative probes and binding-specific primary A2A evidence govern; secondary commentary cannot establish more. Defer remaining guide-by-guide claims with exact source row retained; no new interoperability proof. Reference: author-reported simulation. Receipt: checks/semantic-review-4.52.16.md.

- S05-17 (line 1093) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** Pinned tagged spec abstract and overview establish event-data format and interoperable serialization, not delivery guarantees, authority, UAI checksum preimage or certification. Full individual extension verifiability subreference remains open. Primary: https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md. Receipt: checks/semantic-review-4.52.14.md.

- S05-18 (line 1094) — prior scoped primary receipt. RFC 9700 and 9207 security/issuer identification; no authority inheritance. Receipt: checks/semantic-review-4.52.11.md.

- S05-19 (line 1095) — prior scoped primary receipt. Idempotency-Key draft -09; not RFC. Receipt: checks/semantic-review-4.52.11.md.

- S05-20 (line 1096) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.16 scoped-partial check:** Bibliographic record confirms 1989 Gray/Cheriton paper; indexed primary abstract identifies time-bounded leases for distributed file cache consistency using physical clocks. Full-text open blocked; no full formal verification. Do not attribute the report’s epoch/token wire extension to this paper or infer resource-side enforcement from a lease receipt. Existing local .uai/matm-coordination.uai#asynchronous-recovery and #ordinary-file-first-member-coordination--proposed separate atomic effect preconditions from optional advanced runtime enforcement. Reference: https://dblp.org/rec/conf/sosp/GrayC89.html ; https://www.andrew.cmu.edu/course/15-440/assets/READINGS/gray1989.pdf. Receipt: checks/semantic-review-4.52.16.md.

## R06 — `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`

- S06-01 (line 629) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S06-02 (line 630) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S06-03 (line 631) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S06-04 (line 632) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: memory-setup-contract.json @ 64ed9be8ff39c9f145d745b1c52d5036e9d66e1d6d9563162e9bd17331e49266.

- S06-05 (line 633) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: agent-setup.txt @ 11e3e6c3a58b6848836a25d27cf4fbb8778275571b38e4ceee4aaccbdd401222.

- S06-06 (line 634) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S06-07 (line 635) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S06-08 (line 636) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S06-09 (line 637) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S06-10 (line 638) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S06-11 (line 639) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/update.txt @ c052958017288b02dda577377976a5f54795570828f9e3749810f4fdf68bf664.

- S06-12 (line 640) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/repair-verification.txt @ 5e9e5a3d854fb832d1d76051e73d3ea6743b8ab94641c7c4d435136a2a994dd3.

- S06-13 (line 641) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/finish-project.txt @ 6ecdf7133f13c6c4aed2335888affbf08d28bb5ff79613eb9532bde286d6cf1c.

- S06-14 (line 642) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/open-project.txt @ 5615591c085d262cdab473a5d6dd32f14470715e5076a24567934e4a2db5a128.

- S06-15 (line 643) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S06-16 (line 644) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S06-17 (line 645) — prior scoped primary receipt. RFC 8493 Bag-Count, completeness/validity, fetch list; not authorization. Receipt: checks/semantic-review-4.52.7.md.

- S06-18 (line 646) — prior scoped primary receipt. Final PROV-DM Recommendation supersedes report working draft reference. Receipt: checks/semantic-review-4.52.7.md.

- S06-19 (line 647) — prior scoped primary receipt. PREMIS 3.0 portal four entities; full dictionary remains open. Receipt: checks/semantic-review-4.52.7.md.

- S06-20 (line 648) — scoped primary check this pass. Current cited URL serves 6.3.11 PRELIMINARY, revised 2026-11-06, not the report’s pinned 6.3.10. §4.4.15 host-dependent attributes, §4.4.17.1 relative forward-slash paths, §4.4.26 unsecured comment. Do not silently ratify preliminary revision, change local preflight or claim historical bytes verified. LoC format registry subreference remains open. Receipt: checks/semantic-review-4.52.13.md.

- S06-21 (line 649) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** CVE-2026-40258 concerns Gramps media archive path traversal. CVE-2026-29509 specifically concerns Patool tar extraction on older Python and character-prefix containment; distinguish TAR case from ZIP. This supports containment principle, not that UAIX depends on either library or has those CVEs. CVE-2026-39307 and other secondary sources not confirmed. Primary: https://github.com/gramps-project/gramps-web-api/security/advisories/GHSA-m5gr-86j6-99jp ; https://github.com/advisories/GHSA-p95f-9f9h-wwvh. Receipt: checks/semantic-review-4.52.14.md.

- S06-22 (line 650) — scoped primary check this pass. Project guidance identifies mtime, archive ordering and metadata as reproducibility inputs; https://reproducible-builds.org/docs/timestamps/ describes timestamp normalization. Does not prove builds reproducible without exact environment and independent repeat; journal paper not rechecked. Receipt: checks/semantic-review-4.52.13.md.

## R07 — `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`

- S07-01 (line 832) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: memory-setup-contract.json @ 64ed9be8ff39c9f145d745b1c52d5036e9d66e1d6d9563162e9bd17331e49266.

- S07-02 (line 833) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/advanced-persona.txt @ 289fe9ba6d1f703606567f292f2566c2abecc95716f32bc5be2e5dafd70a131f.

- S07-03 (line 834) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/persona-safety-overlay.txt @ a34eaf33c6e6f826fd728b1b61b7884e94445c4c986c996c0eea5832ce1c35b6.

- S07-04 (line 835) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/update.txt @ c052958017288b02dda577377976a5f54795570828f9e3749810f4fdf68bf664.

- S07-05 (line 836) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S07-06 (line 837) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: docs/project-types/advanced-persona-readiness.html @ 1f81923212fb67b715c558f2f27aa59d3a6a10ccf8f570f8a140f77441b4b1b3.

- S07-07 (line 838) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S07-08 (line 839) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S07-09 (line 840) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S07-10 (line 841) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S07-11 (line 842) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S07-12 (line 843) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S07-13 (line 844) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S07-14 (line 845) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S07-15 (line 846) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S07-16 (line 847) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: docs/project-types/agent-memory-setup.html @ 7d85382ab3b12790ce63b899ade2b639f963d893e2579ca4f818f547da2cb351.

- S07-17 (line 848) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: docs/project-types/reviewed-package-intake.html @ b4e36c806da01072e0eeafb9bd5266d62d6bdcf0aeef296c5ffc54749a35c03e.

- S07-18 (line 849) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S07-19 (line 850) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S07-20 (line 851) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S07-21 (line 852) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.15 scoped-primary check:** Pinned 2025-12-18 Model Spec distinguishes instruction authority and untrusted data, a provider behavior target. It is not a universal UAIX operational grant, mutation gate or implementation proof. October 2026 secondary reporting not reverified. Reference: https://model-spec.openai.com/2025-12-18.html. Receipt: checks/semantic-review-4.52.15.md.

- S07-22 (line 853) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.15 scoped-primary check:** Original 2024 abstract and first-party research page describe training to prioritize privileged instructions and selectively disregard conflicting lower-privilege instructions. Does not establish deterministic prompt isolation or validate the report’s follow-up single-token judge attack numbers; those secondary and compound studies remain open. Reference: https://arxiv.org/abs/2404.13208 ; https://openai.com/index/the-instruction-hierarchy/. Receipt: checks/semantic-review-4.52.15.md.

- S07-23 (line 854) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.16 scoped-primary check:** Final July 2024 publication pp. 16,17,19 (PDF indices 19,20,22), text and rendered table checked: GV-1.5-003 concerns retention policy for TEVV/content transparency evidence; GV-1.7-001 concerns deactivation protocols; GV-4.3-002 concerns incident-reporting criteria. Voluntary suggested actions, not required retention of all files, automatic persona deactivation proof or certification. Remaining risk mapping and parent-RMF revision claims not closed. Reference: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf. Receipt: checks/semantic-review-4.52.16.md.

- S07-24 (line 855) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** Peer-reviewed primary article describes measuring and shaping synthetic traits, including model-specific reliability and concurrent trait shaping. Supports separating source-byte identity from behavioral evaluation; does not validate the proposed five-axis rubric, fidelity of a named human, or activation of the current persona. Model/task/sample-specific results remain bounded. Primary: https://www.nature.com/articles/s42256-025-01115-6. Receipt: checks/semantic-review-4.52.14.md.

- S07-25 (line 856) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.16 scoped-provenance-only check:** Depositor record v1 September 10 2025 calls itself primarily AI-conducted research, explicitly warns of significant flaws, and restricts file access. Abstract reports d=1.22, average r=.65, ICC=.68 and beta=-.45; the report’s notebook correction values are not verified by this abstract or accessed files. Retain discrepancy; do not use these numbers to calibrate persona acceptance. Separate peer-reviewed Serapio-Garcia evidence remains scoped. Record-level CC BY does not grant rights in the entire UAIX return. Reference: https://zenodo.org/records/17096574. Receipt: checks/semantic-review-4.52.16.md.

- S07-26 (line 857) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 blocked check:** Direct primary article inaccessible in this check. Do not independently attest specific I.R./S.R. taxonomy from secondary references; preserve proposed consent/rights boundaries under existing policy. Primary: https://www.nature.com/articles/s42256-024-00820-y. Receipt: checks/semantic-review-4.52.14.md.

- S07-27 (line 858) — prior scoped primary receipt. VC 2.0 verification not claim truth; PROV and provider notes distinct. Receipt: checks/semantic-review-4.52.12.md.

## R08 — `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`

- S08-01 (line 462) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S08-02 (line 463) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S08-03 (line 464) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S08-04 (line 465) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: memory-setup-contract.json @ 64ed9be8ff39c9f145d745b1c52d5036e9d66e1d6d9563162e9bd17331e49266.

- S08-05 (line 466) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S08-06 (line 467) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S08-07 (line 468) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/project-types/project-types.json @ 3a3a44a511506837134bbd56d66edf3d6b5421a02a93b0b82de239d7b2038b28.

- S08-08 (line 469) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: assets/agent-setup-guidance/update.txt @ c052958017288b02dda577377976a5f54795570828f9e3749810f4fdf68bf664.

- S08-09 (line 470) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: docs/project-types/agent-memory-setup.html @ 7d85382ab3b12790ce63b899ade2b639f963d893e2579ca4f818f547da2cb351.

- S08-10 (line 471) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S08-11 (line 472) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S08-12 (line 473) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S08-13 (line 474) — prior scoped primary receipt. WCAG 2.2 language/consistent help exceptions; no actual AT acceptance. Receipt: checks/semantic-review-4.52.12.md.

- S08-14 (line 475) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** APG listbox pattern explicitly excludes interacting with buttons/links/checkboxes within options. Keep reorder controls outside option roles or use a suitable native/grouped interface; do not assume custom widgets are accessible from markup alone. Combobox and old 1.1 note not fully rechecked. Primary: https://www.w3.org/WAI/ARIA/apg/patterns/listbox/. Receipt: checks/semantic-review-4.52.14.md.

- S08-15 (line 476) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.15 scoped-primary check:** W3C i18n text-size guidance supports reflow and avoiding tight fixed containers; language styling favors :lang, including language subtags. Expansion rates are examples/estimates, not guaranteed per translation. SSR identical labels do not establish overflow or AT failure; measure actual localized UI at applicable dimensions. Remaining compound article open. Reference: https://www.w3.org/International/articles/article-text-size/ ; https://www.w3.org/International/questions/qa-css-lang. Receipt: checks/semantic-review-4.52.15.md.

- S08-16 (line 477) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** GOV.UK How it works requires focusing the summary, links to failing answers and matched inline wording. This is design-system guidance, not proof of WCAG failure from one generic string alone or proof of accessible UAIX implementation. Other three linked components/patterns remain scoped/open. Primary: https://design-system.service.gov.uk/components/error-summary/. Receipt: checks/semantic-review-4.52.14.md.

- S08-17 (line 478) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** USWDS explicitly reports known assistive-technology usability concerns and suggests considering native Select. This supports native-first design, not universal >15-option mandatory cutoff or actual UAIX AT success. Other subreferences remain open. Primary: https://designsystem.digital.gov/components/combo-box/. Receipt: checks/semantic-review-4.52.14.md.

- S08-18 (line 479) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.15 scoped-primary check:** NN/g error guidance (May 14 2023) supports visible, constructive recovery communication and respecting user effort. Progressive disclosure is design guidance, not a mandatory two-branch control or proof of WCAG failure. No actual UAIX user research or video transcript verification claimed; direct local generic error observed in earlier SSR receipts. Reference: https://www.nngroup.com/articles/error-message-guidelines/ ; https://www.nngroup.com/videos/progressive-disclosure/. Receipt: checks/semantic-review-4.52.15.md.

- S08-19 (line 480) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.16 scoped-partial check:** UCL secondary guidance identifies six new criteria in its 2023 context; Level Access alternate overview likewise describes six new A/AA criteria. W3C Recommendation dated October 5 2023 confirms the named criteria; exact cited November 2026 checklist and its counts, edition/legal applicability statements not independently verified here. Do not infer legal obligations or actual UAIX WCAG conformance from secondary guidance. Reference: https://www.ucl.ac.uk/isd/news/2023/nov/web-content-accessibility-guidelines-wcag-22-come-effect ; https://www.levelaccess.com/compliance-overview/en-301-549-compliance/ ; https://www.w3.org/TR/2023/REC-WCAG22-20231005/. Receipt: checks/semantic-review-4.52.16.md.

- S08-20 (line 481) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

## R09 — `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`

- S09-01 (line 711) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S09-02 (line 712) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S09-03 (line 713) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: memory-setup-contract.json @ 64ed9be8ff39c9f145d745b1c52d5036e9d66e1d6d9563162e9bd17331e49266.

- S09-04 (line 714) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S09-05 (line 715) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S09-06 (line 716) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S09-07 (line 717) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S09-08 (line 718) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S09-09 (line 719) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S09-10 (line 720) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S09-11 (line 721) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S09-12 (line 722) — prior scoped primary receipt. RFC 9110 safe methods; cache semantics separately tested. Receipt: checks/semantic-review-4.52.12.md.

- S09-13 (line 723) — prior scoped primary receipt. RFC 9309 not ACL; draft-illyes subreference open. Receipt: checks/semantic-review-4.52.12.md.

- S09-14 (line 724) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.15 scoped-primary check:** RFC 9969 is May 2026 Informational Report from the IAB Workshop on AI-CONTROL (workshop September 2024). Sections 2.3.1–2.3.3 describe participant views on robots, embedded preferences and registries. Section 3.1.1 explicitly leaves enforcement and registry solutions out of initial scope. Not a normative AI preferences protocol or evidence of enforceability. Reference: https://www.rfc-editor.org/info/rfc9969/. Receipt: checks/semantic-review-4.52.15.md.

- S09-15 (line 725) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** XML tag definitions: lastmod optional and date-only YYYY-MM-DD permitted; value reflects page modification, not sitemap generation. Each sitemap at most 50,000 URLs/50MB uncompressed. Separate vendor-specific recommendations and local desired canonical policy; no assertion that protocol mandates full UTC date/time or crawl freshness. Primary: https://www.sitemaps.org/protocol.html. Receipt: checks/semantic-review-4.52.14.md.

- S09-16 (line 726) — prior scoped primary receipt. Google Search AI markup/llms.txt scope, not universal clients. Receipt: checks/semantic-review-4.52.12.md.

- S09-17 (line 727) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** Google Guidelines for all methods require self and alternate language links with fully qualified URLs; not a universal trailing-slash mandate or independent origin parity. Prior 16 local SSR observations remain local only. Other duplicate/locale-adaptive pages open. Primary: https://developers.google.com/search/docs/specialty/international/localized-versions. Receipt: checks/semantic-review-4.52.14.md.

- S09-18 (line 728) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.16 scoped-primary check:** Microsoft primary transition notice: eligible legacy-tag sites can record temporary grounding preferences from December 15 2026, crawler honors new preferences beginning February 1 2027; by March 1 training preference must be published, while preserving grounding restrictions requires page-level preference plus temporary BWT setting. Temporary grounding expires September 30 2027 or earlier on recrawl. IndexNow signals changes, not guaranteed recrawl dates. February 10 2026 AI Performance public preview aggregates citation data, not individual-answer rank. No change to UAIX publication policy or actual BWT access; detailed header and all guideline assertions still open. Reference: https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/ ; https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/ ; https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a ; https://www.bing.com/webmasters/help/indexnow-0z209wby. Receipt: checks/semantic-review-4.52.16.md.

- S09-19 (line 729) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.15 scoped-primary check:** Community proposal v2 August 2026, v2.1 November 2026, not August as table suggests. v2.1 allows relative links with optional Base URL, H3/deeper preamble and optional H2 summary paragraphs; Optional section convention dropped. Advisory only; do not promise crawler adoption, ranking or authorization. No regeneration of local discovery files. Reference: https://llmstxt.org/ ; https://llmstxt.org/changes.html. Receipt: checks/semantic-review-4.52.15.md.

- S09-20 (line 730) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.16 scoped-vendor check:** Original vendor methodology: 137210 Ahrefs Web Analytics domains with May 2026 traffic; about 38000 identified Markdown files and 97% of that subset had zero requests during that month. Sample skews technical/SEO-aware and did not test llms.txt specification conformance. This is attribution and denominator verification, not universal crawler behavior, current UAIX data or independent causal ranking evidence. SE Ranking and Semrush studies and remaining secondary guides unverified. Reference: https://ahrefs.com/blog/llmstxt-study/. Receipt: checks/semantic-review-4.52.16.md.

- S09-21 (line 731) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** Primary EMNLP Findings 2023 abstract: average 51.5% generated sentences fully citation-supported and 74.5% citations support associated sentence across four evaluated systems. Denominators differ; not present-day product or UAIX values. Per-system figures and later Tow/BBC secondary reports remain open. Primary: https://aclanthology.org/2023.findings-emnlp.467/. Receipt: checks/semantic-review-4.52.14.md.

- S09-22 (line 732) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** Primary KDD 2024 §§4–6: visibility gains up to 40% on benchmark, up to 37% on Perplexity; 30–40% relative position-adjusted word count vs 15–30% subjective impression; Table 2 rank-5 Cite Sources +115.1%, rank-1 -30.3%. Not citation recall or guarantee. Report source calls rank table Table 1; HTML caption says Table 2 (body cross-reference differs). No universal answer-block length or UAIX lift established. Primary: https://arxiv.org/html/2311.09735v3. Receipt: checks/semantic-review-4.52.14.md.

## R10 — `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`

- S10-01 (line 360) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-02 (line 361) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-03 (line 362) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-04 (line 363) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-05 (line 364) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-06 (line 365) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-07 (line 366) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-08 (line 367) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-09 (line 368) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-10 (line 369) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-11 (line 370) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: NOTICE.txt @ 4b89770c2b147d4886a59533f2684329f9c12a6030a473cc7af01764beab1584.

- S10-12 (line 371) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence. Direct local file locator(s) identified with hashes; not proof of report-time public bytes. Local: memory-setup-contract.json @ 64ed9be8ff39c9f145d745b1c52d5036e9d66e1d6d9563162e9bd17331e49266.

- S10-13 (line 372) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-14 (line 373) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-15 (line 374) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-16 (line 375) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-17 (line 376) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-18 (line 377) — report-time UAIX citation; origin not re-probed. Precise public origin claim remains unverified; consult scoped prior local receipts and compare the actual source owner, not the report assertion. Do not repeat blocked retrieval absent new evidence.

- S10-19 (line 378) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** SemVer clauses 1,3,6–10 require declared public API, immutable released contents, patch/minor/major compatibility rules and no build-metadata precedence effect. A numeric private handoff lineage is not necessarily SemVer API compliance. Preserve existing numeric policy and private vs deployment distinction; NuGet migration subreference remains open. Primary: https://semver.org/. Receipt: checks/semantic-review-4.52.14.md.

- S10-20 (line 379) — prior scoped primary receipt. RFC 8174 case and normative prose; no forced keyword replacement. Receipt: checks/semantic-review-4.52.12.md.

- S10-21 (line 380) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** Draft 2020-12 separates format annotation/assertion; uniqueItems does not ensure uniqueness by subproperty. Cross-version compatibility and extension namespaces need explicit policy, not schema PASS. OpenAPI dialect and maintainer unknown-keyword article not fully rechecked. Primary: https://json-schema.org/draft/2020-12/ ; https://json-schema.org/draft/2020-12/json-schema-validation.html. Receipt: checks/semantic-review-4.52.14.md.

- S10-22 (line 381) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** 18 Aug 2025 Process §§6.2.3,6.5.3,6.5.5 distinguishes Class 5 registry-table changes within a registry definition from changes to the governing spec; report Class 1–4 taxonomy is a selected subset. Registry values do not define architectural/interoperability requirements. No W3C governance adoption or delegated registry authority asserted. QA guidance subreference open. Primary: https://www.w3.org/policies/process/20250818/ ; https://www.w3.org/policies/process/. Receipt: checks/semantic-review-4.52.14.md.

- S10-23 (line 382) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.14 scoped check:** RFC 6410 abstract and §2 establish two maturity levels for IETF Standards Track; not all RFCs are standards and this does not certify UAIX or dictate its governance. Remaining RFC 2026/7127/9920 details not fully rechecked. Primary: https://www.rfc-editor.org/rfc/rfc6410.html. Receipt: checks/semantic-review-4.52.14.md.

- S10-24 (line 383) — prior scoped primary receipt. SLSA v1.2 levels and verification; GitHub artifact attestations separate. Receipt: checks/semantic-review-4.52.8.md.

- S10-25 (line 384) — open external or report-simulation citation. Exact cited source/section and associated claim verification remain open; no new source access or simulation reproduction claimed. **4.52.15 scoped-primary check:** ISO/IEC 5962:2021 is SPDX V2.2.1, not 2.3; ISO catalogue marks first edition withdrawn and second edition SPDX 3.0 appears in the December 2026 catalogue, with retrieved variants differing on publication status. SPDX project lists 3.0 current and 2.3 previous. CycloneDX v1.7 JSON identifies October 2025 and ECMA-424 second edition. BOM format, declared license and provenance are not rights adjudication or proof of inventory completeness. Exact new edition release-state and remaining compound references unresolved. Reference: https://www.iso.org/standard/81870.html ; https://www.iso.org/standard/93810.html?browse=tc ; https://spdx.dev/use/specifications/ ; https://cyclonedx.org/docs/1.7/json/. Receipt: checks/semantic-review-4.52.15.md.

- S10-26 (line 385) — scoped primary check this pass. Specific archive metadata guidance supports stable ordering and timestamp considerations; no reproducible-build claim from one verified ZIP. Definition/build-environment details remain scoped. Receipt: checks/semantic-review-4.52.13.md.



## 4.52.26 compound-reference supplements

- S06-20 (original line 648): LoC format registry FDD000354 (https://www.loc.gov/preservation/digital/formats/fdd/fdd000354.shtml), Format Description Properties, Identification and Description, Local use and Sustainability factors. Last significant update 2020-05-28; ZIP_PK is a family with variants and header/central-directory metadata. LoC describes use for transmission and discarding its wrappers in its workflows; not UAIX policy or evidence for APPNOTE 6.3.10. Previously established preliminary 6.3.11 distinction remains. Receipt: checks/semantic-review-4.52.26.md.

- S06-21 (original line 649): NVD exact URL returned no readable body; new accessible published advisory GHSA-4ph2-f6pf-79wv at https://github.com/advisories/ghsa-4ph2-f6pf-79wv identifies PraisonAI template extraction, affected <=4.5.112 and patched 4.5.113, published April 5, 2026; CWE-22/23. This corroborates third-party containment risk, not UAIX dependency, vulnerability, exploit reproduction or all secondary claims. CVE search record snippet used inconsistent patched version; use explicit advisory package version, do not infer NVD text verified. Receipt: checks/semantic-review-4.52.26.md.

- S06-22 (original line 650): https://reproducible-builds.org/docs/archives/ (file ordering, permissions, Zip files) and https://reproducible-builds.org/docs/env-variations/ (Archive Metadata, Build Timestamp, File Encoding) qualify archive repeatability beyond timestamps. ZIP extra metadata and locale-independent order matter. Author manuscript https://arxiv.org/abs/2104.06020 (Lamb and Zacchiroli, April 13 2021; cited journal IEEE Software 39(2), 62–70, 2022) Definition 1 and Reproducibility in the Small distinguish reproducible independent builds from repeating one fixed producer; author manuscript checked, not exact final typeset journal bytes. Prior 4.52.24 synthetic-state native ZIP equality is insufficient for root or upstream reproducibility. Receipt: checks/semantic-review-4.52.26.md.
