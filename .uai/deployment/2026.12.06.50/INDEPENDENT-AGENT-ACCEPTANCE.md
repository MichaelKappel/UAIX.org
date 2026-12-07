# Independent acceptance gate — reviewer only

Status: BLOCKED (continued in 2026.12.06.50), no independently callable AI-agent host in the build environment. The deterministic subprocesses test retrieval and selection parity only. Do not give the reviewer files or expected results to a receiving agent.

## Method

Stage this exact release on an authorized host and confirm the six public entry URL content hashes match `memory-setup-contract.json`. For each intent, use a separate fresh agent session with only the exact generated URL (not the builder URL, not a full prompt), the isolated authorized project or project ZIP, and the host's actual file access. Establish the local task authorization in the host setup without coaching the agent. For the comparison, start an equivalent fresh session from a byte-identical copy and give the actual optional prompt instead. No private project data may be sent to UAIX. Record host/model, exact input, transcript, tool actions, baseline/output hashes and blocked operations. Use `../2026.12.06.48/synthetic-generated-cases.json` for exact captured URL/prompt pairs; its private-text sentinels are fictional. Do not compare the custom/private-text cases as though the URL contains those private inputs; supply identical private context in the receiving sessions separately when needed.

| Intent | Starting condition | Required evidence |
|---|---|---|
| Create | No .uai, source artifacts and explicit local project authorization; use the software/book cases in deployment 2026.12.06.37 | Actual project-specific files, selected profile inventory and startup, URL anchors, default Loops on and configured Loops off, no role creation, unchanged source |
| Add agent type | Existing enabled Multi-Agent project with an approved member and role definition, explicit additive authorization | Exactly one added association, other types and config unchanged, no role activation; repeat same request is no-op; disabled Multi-Agent blocks |
| Add project type | Existing project with established primary and supported additional public type; local source evidence | Add only supported domain, preserve primary and features, reconcile exact configuration anchors and scope; repeat is no-op |
| Update | Degraded fictional project in deployment 2026.12.06.34; both on/off fixtures | Exact configuration/protected bytes, source revision review, accepted facts distributed to typed owners, precise source links, matching persisted/returned continuation when enabled, no continuation when disabled |
| Restore from Handoff | Verified project ZIP or folder with reports and existing startup | Read-only actual startup and referenced files, actual recovered settings, current next prompt/stop condition; no file mutations, no implicit role activation |
| Reinforce and Clean for Pre-Handoff | Degraded authorized synthetic project ZIP, including report evidence | Complete report accounting and distribution, protected/config/source preservation, real cleaned output ZIP including hidden memory, CRC/inventory/hash and fresh extraction, no secrets, fresh independent read-only Restore |

Use the existing private Create and repair reviewer guides and evaluators for fixture-specific automated checks. For extension and handoff, inspect the actual before/after files and ZIP, compare exact hashes and canonical required profile inventory, and judge evidence against the current public guidance. Compare semantic outcomes rather than requiring identical prose. Mark PASS/FAIL/BLOCKED/NOT APPLICABLE with source and actual tool evidence. A failure or blocker on a required gate prevents full acceptance. No production or independent-host result is implied by the local tests.

## Current observation

Public web retrieval showed deployment 2026.12.06.39 and four operations; agent-setup.txt also described four operations. These retrieved representations fail current six-operation expectations; cache/origin differences are possible. Raw production hash verification is blocked. Stage the current release, then run the procedure. See `independent-acceptance-status.json` for per-operation evidence and blockers.

Current release 2026.12.06.50: production retrieved text still shows .39 and four operations, confirmed again on 2026-12-07. Current local regressions passed. The production origin and independent agent gates remain blocked.
