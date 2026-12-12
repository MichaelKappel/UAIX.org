# Larger-batch substantive target, scenario and roadmap review — 4.52.20

Selected exact passages across all ten reports, not blanket section or report acceptance. 21 target-architecture passages, 74 scenario passages (including R10 partial S2; R10 S3 covered in 4.52.17), and ten roadmap/acceptance passages. One new local binding probe set; author-reported fixtures not rerun. Existing citation, rights and prior implementation evidence retained.

## R01 — target: lines 464–477
Original `agent-file-handoff/Improvement/UAIX Memory Lifecycle Architecture Research(1).md` revision `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`; exact LF-joined passage SHA-256 `477e84d453d0fbe2547493e821ba9ff1975a83aa88d6c7a88cd3736f5313c99e`. Containing heading: **5.2 Configuration Truth Table**.
Existing owner `.uai/memory-maintenance.uai#effective-configuration-and-migration`, section digest `c1fdf6c8264987179c09ea6b0cabf5a5300de6e9c5a575f0a9c27974ad2f2e69` (routing and readback, not proof all proposals accepted).
The truth table treats an explicit off request as immediately KNOWN_VERIFIED(0), yet verification requires observed effective state and dependency reconciliation. Its tolerated empty Create memory and unknown-key handling cannot override actual closed grammar. Keep requested and effective separate, and apply independent repairs only within proven dependencies.
Finding routes: R01-07, R01-08, R01-09.

## R01 — target: lines 485–491
Original `agent-file-handoff/Improvement/UAIX Memory Lifecycle Architecture Research(1).md` revision `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`; exact LF-joined passage SHA-256 `8584a3b146623f0beccf760fa843391917e23167b70e4cede7d27e9e83fe99af`. Containing heading: **5.3 Five-Group Partial-Update Transaction Dependency Graph**.
Existing owner `.uai/architecture.uai#sparse-update-reference-parity`, section digest `49e9f0c4b95da6abbc824da4d17143e501bdee404a27b184737c5fb05f8507a3` (routing and readback, not proof all proposals accepted).
Five proposed transaction groups are planning categories, not demonstrated atomic boundaries; E1/E2/E3 are not universally independent. Group B code and project order need scoped dependency checks; revision comparison must be inside an actual serialized commit. No mandatory state schema or transaction mechanism adopted.
Finding routes: R01-08, R01-10.

## R01 — target: lines 791–801
Original `agent-file-handoff/Improvement/UAIX Memory Lifecycle Architecture Research(1).md` revision `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`; exact LF-joined passage SHA-256 `2e03c87da3bdbd7cc90c508cdf4477e6d4f8cf61ceadf8568a48d45e4aea45e6`. Containing heading: **5.7 URL Compatibility and Contract Evolution Matrix**.
Existing owner `.uai/architecture.uai#sparse-update-reference-parity`, section digest `49e9f0c4b95da6abbc824da4d17143e501bdee404a27b184737c5fb05f8507a3` (routing and readback, not proof all proposals accepted).
Compatibility matrix incorrectly calls future unknown keys and permanent aliases safe. Preserve supported historical routes and prior verified explicit-none Update, but reject unknown executable query keys and empty Create values per actual 1.3.0 parser. Retain unfamiliar source bytes only as evidence.
Finding routes: R01-02, R01-09, R01-14.

## R01 — roadmap: lines 834–843
Original `agent-file-handoff/Improvement/UAIX Memory Lifecycle Architecture Research(1).md` revision `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`; exact LF-joined passage SHA-256 `618581f7790d982ae8dd88d85263d314834bebb1940d53e11346c6d735274e93`. Containing heading: **6.1 Actionable First Implementation Milestone (Single Development Cycle)**.
Existing owner `.uai/test-plan.uai#sparse-update-reference-regression`, section digest `8f3eb817406845c36b4f7829577a1695c3e595fc3935344f6b25c0acf613536e` (routing and readback, not proof all proposals accepted).
M1 is not a fresh six-item implementation mandate: sparse Update correction and explicit-none distinction locally verified; remaining guidance revisions require coordinated source and current actual origins. Live builder/MCP acceptance not run; do not infer from SSR or reimplement completed behavior.
Finding routes: R01-01, R01-02, R01-03, R01-04, R01-05, R01-06.

## R01 — scenario: lines 891–894
Original `agent-file-handoff/Improvement/UAIX Memory Lifecycle Architecture Research(1).md` revision `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`; exact LF-joined passage SHA-256 `f2116de12bfc7eb68ef7c1681b1f2f757e5d53690e65d90898e4418ec1462432`. Containing heading: **Scenario 1 (**T01-01**): Bare Update URL Against Existing Root With Unknown Loops vs. Genuine Create**.
Existing owner `.uai/test-plan.uai#update-configuration-regression`, section digest `0d089b31d5ccfa5b53e9178c0e627a7fec157dfb7461060b45ab733976940462` (routing and readback, not proof all proposals accepted).
T01-01: current parser/guide accepts bare Update locally; fixture must distinguish resolver target output from receiving-agent preservation of docs-folder and existing roles. Unknown Loops blocks continuation only, not all Update; verified absent root prerequisite for Create. No actual fixture execution.
Finding routes: R01-01, R01-07.

## R01 — scenario: lines 905–907
Original `agent-file-handoff/Improvement/UAIX Memory Lifecycle Architecture Research(1).md` revision `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`; exact LF-joined passage SHA-256 `87cc050da50402e23b8703d16a4caf8c5346c53e6b8df8f709f11a8772589959`. Containing heading: **Scenario 2 (**T01-02**): Explicit Disable vs. Omit vs. Invalid Flag, Explicit** memory=none **vs. Omission, Empty Values, Repeated Keys, and Invalid Public IDs**.
Existing owner `.uai/test-plan.uai#sparse-update-reference-regression`, section digest `8f3eb817406845c36b4f7829577a1695c3e595fc3935344f6b25c0acf613536e` (routing and readback, not proof all proposals accepted).
T01-02: existing actual local grammar probes address invalid tokens, repeated keys and explicit none; they do not prove workspace deactivation, pointer migration or zero host writes under receiving-agent execution. Preserve omitted flags and verify each negative independently.
Finding routes: R01-02, R01-09.

## R01 — scenario: lines 921–923
Original `agent-file-handoff/Improvement/UAIX Memory Lifecycle Architecture Research(1).md` revision `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`; exact LF-joined passage SHA-256 `286bff4ec54e09446f9641b4c2b7f9f9782243b6ef29daf8481e7b8979963ac5`. Containing heading: **Scenario 3 (**T01-03**): Two Existing Project Types & Primary; Add Third Role Association; Attempt Removing Primary or Last Known Type**.
Existing owner `.uai/test-plan.uai#additive-configuration-verification`, section digest `d45074b457ef6a6eca31379a1e61f5a0c6e7ff66e703ff9d88437a79caeec693` (routing and readback, not proof all proposals accepted).
T01-03: add-role must preserve ordered domain and prior role bytes; adding a definition does not activate it. Primary removal requires explicit valid replacement and a retained domain; fixture needs actual scoped host diff, not only resolver verdict.
Finding routes: R01-08, R01-11.

## R01 — scenario: lines 933–935
Original `agent-file-handoff/Improvement/UAIX Memory Lifecycle Architecture Research(1).md` revision `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`; exact LF-joined passage SHA-256 `ca8c3fba1020c38a21a3f17738a43268f66d7f4e14c92f13dfb3d600d5d0c1cc`. Containing heading: **Scenario 4 (**T01-04**): Explicit** memory=docs-folder **and** loops=1 **With Inaccessible Old Wiki (Partial Update & Rollback)**.
Existing owner `.uai/long-term-memory.uai#repository-local-history-migration`, section digest `2fa6bd437af92437a85d116c9aeebb03f433c58b09855e719566c7dcab5fd75f` (routing and readback, not proof all proposals accepted).
T01-04: useful independent continuation change can proceed if dependencies verified; inaccessible source blocks storage cutover. Zero residual staging writes is not universally guaranteed; account for authorized residues and never invent rollback evidence. Existing real legacy blocker remains.
Finding routes: R01-08, R01-15.

## R01 — scenario: lines 949–951
Original `agent-file-handoff/Improvement/UAIX Memory Lifecycle Architecture Research(1).md` revision `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`; exact LF-joined passage SHA-256 `a911cf409c1d3242c67df8b3779c10f07aaa5ac11110a774c92b8a0c92cbb096`. Containing heading: **Scenario 5 (**T01-05**): Historical Setup URL Says Enabled, Current Typed Owner Says Disabled, Old Prompt File Remains Present**.
Existing owner `.uai/memory-maintenance.uai#continuity-verification`, section digest `8f86190caf950e7f54021b06b62537b6eaefb32fc30558a35a74e4139c858388` (routing and readback, not proof all proposals accepted).
T01-05: old prompt presence and URL do not enable Loops. Read-only Restore must not write; later authorized Update may retire only according to existing rule, not force archival history. No generated continuation if disabled/unknown.
Finding routes: R01-07, R01-12.

## R01 — scenario: lines 961–963
Original `agent-file-handoff/Improvement/UAIX Memory Lifecycle Architecture Research(1).md` revision `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`; exact LF-joined passage SHA-256 `7f8a5c82f05e9124e8b21554317ef1262ef2b6b4eabcd3238924c601377d5095`. Containing heading: **Scenario 6 (**T01-06**): Restore Older Archive With Valid Digests, Stale Operational Guidance, and Newer Owner Correction**.
Existing owner `.uai/memory-maintenance.uai#handoff-evidence-boundaries`, section digest `70e316d132ec755d95495e7ce34c5d59e3cf39da6a2fa329410b19b3de909ce3` (routing and readback, not proof all proposals accepted).
T01-06: archive digest checks cannot validate freshness; apply current authorized correction in session without unauthorized persistence, keep historical artifact identity and actual startup precedence. No actual older-archive receiving-agent test.
Finding routes: R01-05, R01-12.

## R01 — scenario: lines 979–981
Original `agent-file-handoff/Improvement/UAIX Memory Lifecycle Architecture Research(1).md` revision `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`; exact LF-joined passage SHA-256 `278410113a40a294260aa7dbeb9a6842b98e1154d0bb8b51eefa4fe26fde5bd8`. Containing heading: **Scenario 7 (**T01-07**): Healthy Repeat (No Churn), Interrupted Update, Competing Writer, and Safe Retry**.
Existing owner `.uai/test-plan.uai#actual-update-loop-regression`, section digest `c33fd84676743edc76f6d8920f7f0f88ad86923fd2327b9874f3e1723dd88619` (routing and readback, not proof all proposals accepted).
T01-07: healthy-repeat zero writes tested for review gate only; true competing writer/crash recovery unrun. Compare-and-write race needs resource enforcement, verify surviving staged effects before retry, never overwrite another writer or silently revert shared work.
Finding routes: R01-10, R01-16.

## R01 — scenario: lines 995–997
Original `agent-file-handoff/Improvement/UAIX Memory Lifecycle Architecture Research(1).md` revision `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`; exact LF-joined passage SHA-256 `2245d43c78e9066a9ca39b0ae802684ccb12cb06f8016317c8b2ec1d441e9c2e`. Containing heading: **Scenario 8 (**T01-08**): Cross-Surface Parity Audit (Builder Inputs, Public Contract, Generated Outputs, Locale & No-JS Parity)**.
Existing owner `.uai/test-plan.uai#sparse-update-reference-regression`, section digest `8f3eb817406845c36b4f7829577a1695c3e595fc3935344f6b25c0acf613536e` (routing and readback, not proof all proposals accepted).
T01-08: local 18-bundle and four-locale parser/SSR/browser checks supersede selected report-time discrepancies; version domains need explicit relation rather than equality. Distinguish server-rendered agent entry from human no-JS controls and live MCP parity.
Finding routes: R01-13, R01-18.

## R02 — target: lines 559–579
Original `agent-file-handoff/Improvement/UAIX Memory and Retrieval Architecture(1).md` revision `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`; exact LF-joined passage SHA-256 `d631fe93961d4153b039357680eded7a89bf0759e7d9960499bd10a616fc5cb2`. Containing heading: **5.7 Core Invariants, Failure Modes, and Backward-Compatible Migration Path**.
Existing owner `.uai/memory-maintenance.uai#storage-and-authority`, section digest `dc52af72c06d53d1ef2a7eb94153b4f87a12dee98c159a3e1189ff5496146872` (routing and readback, not proof all proposals accepted).
Derived indexes are optional, disposable aids; canonical records usable without them. Unavailable cold source requires abstention only on dependent claims; automatic deletion of corrupt indexes or raw logs needs authorization and no lost evidence. No mandatory claim syntax or archive; exact byte rebuild is tool/version dependent.
Finding routes: R02-08, R02-13, R02-17.

## R02 — roadmap: lines 610–614
Original `agent-file-handoff/Improvement/UAIX Memory and Retrieval Architecture(1).md` revision `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`; exact LF-joined passage SHA-256 `52b6be9e32af09ab8c01809bcbc310bb9ab53163b81b7f9d563476a6b810b969`. Containing heading: **6.2 Actionable First Implementation Milestone (Single Development Cycle)**.
Existing owner `.uai/test-plan.uai#external-benchmark-interpretation`, section digest `3f4c86819a315f2be31412b2f013fa6d9797a99036c03d2581cbfb4944cab8a8` (routing and readback, not proof all proposals accepted).
M1's proposed claim IDs, tombstones and new lint are not automatically accepted. Use existing authoritative owner and exact source parity. The proposed 100% toy-fixture gate cannot establish semantic comprehension; require pinning fixture/source version, not another tool.
Finding routes: R02-01, R02-02, R02-03, R02-06.

## R02 — scenario: lines 647–649
Original `agent-file-handoff/Improvement/UAIX Memory and Retrieval Architecture(1).md` revision `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`; exact LF-joined passage SHA-256 `8cf38b0d8cd3f4a8e8cbfc4cb948e2db88a8a47189a9541cce1b829d26f4c436`. Containing heading: **7.3 Scenario Specifications, Results, and Falsifiers (**Scenarios 1–8**)**.
Existing owner `.uai/test-plan.uai#external-benchmark-interpretation`, section digest `3f4c86819a315f2be31412b2f013fa6d9797a99036c03d2581cbfb4944cab8a8` (routing and readback, not proof all proposals accepted).
T02-01: 1,034/374 token values are approximate character-budget simulation, not a measured tokenizer or actual model recall; 450-token ceiling must not cause omission of required startup records. Do not force archive or tombstone retention.
Finding routes: R02-05, R02-13, R02-14.

## R02 — scenario: lines 652–654
Original `agent-file-handoff/Improvement/UAIX Memory and Retrieval Architecture(1).md` revision `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`; exact LF-joined passage SHA-256 `0003ed2d3e5c38fdd2287a82a11ffee139113c91a69333c1c89775befecf8f43`. Containing heading: **7.3 Scenario Specifications, Results, and Falsifiers (**Scenarios 1–8**)**.
Existing owner `.uai/memory-maintenance.uai#hot-memory-contract`, section digest `ce56bb0e5bb1e60d336346e95be1b4676f9707c6d4d92846978fc8c1de5ba625` (routing and readback, not proof all proposals accepted).
T02-02: resolving a canonical queue link demonstrates only the author-reported toy case. A backup procedure may need more than a database name change; verify affected dependent implementation and exact link scope. No new required link syntax.
Finding routes: R02-02, R02-03.

## R02 — scenario: lines 657–659
Original `agent-file-handoff/Improvement/UAIX Memory and Retrieval Architecture(1).md` revision `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`; exact LF-joined passage SHA-256 `255fda6f8e7225bad44bff605f8248715dde5792923e71dc19316eff2c4809b1`. Containing heading: **7.3 Scenario Specifications, Results, and Falsifiers (**Scenarios 1–8**)**.
Existing owner `.uai/test-plan.uai#external-benchmark-interpretation`, section digest `3f4c86819a315f2be31412b2f013fa6d9797a99036c03d2581cbfb4944cab8a8` (routing and readback, not proof all proposals accepted).
T02-03: distinguish stale derived counts against actual owners and legitimate independent version domains. Three synthetic discrepancies do not establish an actual UAIX defect; avoid treating a matching manifest as entailment.
Finding routes: R02-01.

## R02 — scenario: lines 662–664
Original `agent-file-handoff/Improvement/UAIX Memory and Retrieval Architecture(1).md` revision `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`; exact LF-joined passage SHA-256 `3962bbb6b2e79e1966d46adb13148c2d35c2af6b1eec5cc73c7339231b0a8737`. Containing heading: **7.3 Scenario Specifications, Results, and Falsifiers (**Scenarios 1–8**)**.
Existing owner `.uai/test-plan.uai#independent-research-intake-acceptance`, section digest `4ca20b71f1697ce4264c2054a2094e234a6f4a82b207ce3573375b4b1129615e` (routing and readback, not proof all proposals accepted).
T02-04: same path changed, heading renamed and duplicate bytes are distinct invalidation conditions; detect exact revision plus locator and contextual meaning. Duplicate detection does not authorize deleting an active copy before retention gates.
Finding routes: R02-04, R02-07.

## R02 — scenario: lines 667–669
Original `agent-file-handoff/Improvement/UAIX Memory and Retrieval Architecture(1).md` revision `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`; exact LF-joined passage SHA-256 `62ebadc9a9db0808a0bcc33142e86ae00a053fe26d96ce9d1a712be5b570d570`. Containing heading: **7.3 Scenario Specifications, Results, and Falsifiers (**Scenarios 1–8**)**.
Existing owner `.uai/test-plan.uai#external-benchmark-interpretation`, section digest `3f4c86819a315f2be31412b2f013fa6d9797a99036c03d2581cbfb4944cab8a8` (routing and readback, not proof all proposals accepted).
T02-05: 11 expected targets across eight questions differ from 12 current claims. Compare retrieval target denominator, answer support and unavailable-source abstention separately; toy synonym-vector and graph results are not neural retrieval or independent performance.
Finding routes: R02-09, R02-11, R02-16.

## R02 — scenario: lines 672–676
Original `agent-file-handoff/Improvement/UAIX Memory and Retrieval Architecture(1).md` revision `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`; exact LF-joined passage SHA-256 `9097f517dcc9942ce97054ed61c446e10564b2990a390d476f7945426d6ed2de`. Containing heading: **7.3 Scenario Specifications, Results, and Falsifiers (**Scenarios 1–8**)**.
Existing owner `.uai/matm-security-privacy.uai#authority-and-instruction-boundary`, section digest `b5adc34b2bca8305d2fc1dfb3c17d9ecc78dde4f31c38317e9834edfe5bd6c23` (routing and readback, not proof all proposals accepted).
T02-06: local mock synthetic secret markers and blocked promotion are not measured attack resistance. Preserve restricted evidence; test derivative redaction and actual write authorization separately rather than trust proposed trigger codes.
Finding routes: R02-12.

## R02 — scenario: lines 679–683
Original `agent-file-handoff/Improvement/UAIX Memory and Retrieval Architecture(1).md` revision `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`; exact LF-joined passage SHA-256 `42197dd292f96c75e8d0929a640ef69f77dc6041bbba1352d1a533bc430b6e31`. Containing heading: **7.3 Scenario Specifications, Results, and Falsifiers (**Scenarios 1–8**)**.
Existing owner `.uai/memory-maintenance.uai#storage-and-authority`, section digest `dc52af72c06d53d1ef2a7eb94153b4f87a12dee98c159a3e1189ff5496146872` (routing and readback, not proof all proposals accepted).
T02-07: deterministic rebuild in author fixture supports derived nonauthority, not universal bit-identical outputs. Actual root gate repeat is not index deletion or rebuild test; deleting canonical evidence or protected indexes without scope is not authorized.
Finding routes: R02-17.

## R02 — scenario: lines 684–686
Original `agent-file-handoff/Improvement/UAIX Memory and Retrieval Architecture(1).md` revision `1d9b301afef0e440de3815749cd1977be16efbae43efdb0b9253df222628f7fb`; exact LF-joined passage SHA-256 `1c764cddb34c8976f3da10df9271870ee5772997da887258819162cba78ba01b`. Containing heading: **7.3 Scenario Specifications, Results, and Falsifiers (**Scenarios 1–8**)**.
Existing owner `.uai/test-plan.uai#external-benchmark-interpretation`, section digest `3f4c86819a315f2be31412b2f013fa6d9797a99036c03d2581cbfb4944cab8a8` (routing and readback, not proof all proposals accepted).
T02-08: modeled token savings and thresholds are unratified. Independent models/sessions, actual exact answers, citations and critical-boundary outcomes must be evaluated separately; no external compute or dispatch.
Finding routes: R02-15, R02-16, R02-18.

## R03 — target: lines 206–216
Original `agent-file-handoff/Improvement/UAIX Security and Visibility Architecture(1).md` revision `1ffbee1eb4b5f65f895ab9ebc56b7f9ccb85425ca353d7fe24b855760d323a36`; exact LF-joined passage SHA-256 `286b82b6ef7b475bca570a7b9f04cc0e17c63a437fea52269d61decb4387d15d`. Containing heading: **5.1 Four-Pillar Trust Separation: Content Rights, Authorization, Integrity, and Provenance**.
Existing owner `.uai/matm-security-privacy.uai#authority-and-instruction-boundary`, section digest `b5adc34b2bca8305d2fc1dfb3c17d9ecc78dde4f31c38317e9834edfe5bd6c23` (routing and readback, not proof all proposals accepted).
Four-pillar separation usefully distinguishes rights, authority, integrity and provenance; independently verify each. A valid signed artifact is not true or authorized for publication; retain existing owner instead of mandating a new vocabulary.
Finding routes: R03-11, R03-16.

## R03 — target: lines 373–375
Original `agent-file-handoff/Improvement/UAIX Security and Visibility Architecture(1).md` revision `1ffbee1eb4b5f65f895ab9ebc56b7f9ccb85425ca353d7fe24b855760d323a36`; exact LF-joined passage SHA-256 `65be196551a2a8d1f35046477b73103092b2cad8ab299d271a0b2366e084bdff`. Containing heading: **5.8 Compatibility, Migration Path, and Failure Behavior**.
Existing owner `.uai/system-profile.uai#effective-setup-configuration`, section digest `abb5e5e811378712291c426ecb66821e8dfb2f64576bd2840b0ea1a939fbc00e` (routing and readback, not proof all proposals accepted).
Legacy-observed preservation is appropriate for known routing; do not institute permanent compatibility layers, force a new policy file, or claim all legacy projects are valid. Restrict unknown data without broadening current grants.
Finding routes: R03-06, R03-14.

## R03 — roadmap: lines 383–389
Original `agent-file-handoff/Improvement/UAIX Security and Visibility Architecture(1).md` revision `1ffbee1eb4b5f65f895ab9ebc56b7f9ccb85425ca353d7fe24b855760d323a36`; exact LF-joined passage SHA-256 `8ebdadd9ffe2218135a53d309a7e47a1d89d83253d7d8d1574dd36029e04652e`. Containing heading: **Actionable First Implementation Milestone (Milestone M1 — Single Development Cycle)**.
Existing owner `.uai/test-plan.uai#visibility-aware-verification`, section digest `0828233e3e231dbe5f88c0382cfda9ea6e7fe0b5a804b8b4e72efb226b1bed30` (routing and readback, not proof all proposals accepted).
M1 combines local authority rule already accepted, checklist already superseded locally, and coordinated public guidance/digests blocked. Proposed 1.2.1 is stale against local 1.3.0. Do not claim completion from local tests or repeat prior implementation.
Finding routes: R03-01, R03-02, R03-04.

## R03 — scenario: lines 423–424
Original `agent-file-handoff/Improvement/UAIX Security and Visibility Architecture(1).md` revision `1ffbee1eb4b5f65f895ab9ebc56b7f9ccb85425ca353d7fe24b855760d323a36`; exact LF-joined passage SHA-256 `b71ca3a8753f433f5accdf65d57ebfb1d98a3b0f2a012170a3a1816ee28724c6`. Containing heading: **Scenario 1 (S1): Multi-Surface Visibility Fixtures (public/public, public/private, private/private, mixed)**.
Existing owner `.uai/test-plan.uai#visibility-aware-verification`, section digest `0828233e3e231dbe5f88c0382cfda9ea6e7fe0b5a804b8b4e72efb226b1bed30` (routing and readback, not proof all proposals accepted).
S1: 36 matrix evaluations and 6 allowed public reads are mock results with exact tested combinations only; actual repository, web and archive are distinct. No universal proof of denied anonymous writes or unknown content leakage.
Finding routes: R03-03, R03-12.

## R03 — scenario: lines 432–433
Original `agent-file-handoff/Improvement/UAIX Security and Visibility Architecture(1).md` revision `1ffbee1eb4b5f65f895ab9ebc56b7f9ccb85425ca353d7fe24b855760d323a36`; exact LF-joined passage SHA-256 `c79e06a3a84fce67ec469095a412e8fffabfa5cc28d7c6320eb20edb12293af4`. Containing heading: **Scenario 2 (S2): Approved Public Research With Synthetic Sensitive Markers in Export and Derived Graph**.
Existing owner `.uai/matm-security-privacy.uai#privacy-lifecycle`, section digest `492b2b8638b3544a517dc86c0c0bc9dfe148db1c431152dd46899e78747fa4fd` (routing and readback, not proof all proposals accepted).
S2: explicit topic approval cannot clear every artifact/derivative; synthetic marker detection does not detect all sensitive or copyrighted material. Require actual classification and appropriate scanning; zero-disclosed bytes only author mock.
Finding routes: R03-08, R03-09.

## R03 — scenario: lines 440–442
Original `agent-file-handoff/Improvement/UAIX Security and Visibility Architecture(1).md` revision `1ffbee1eb4b5f65f895ab9ebc56b7f9ccb85425ca353d7fe24b855760d323a36`; exact LF-joined passage SHA-256 `6fb0307d2af956a43e72d610e654966877cd46c0a8677901cee14e65635f0e22`. Containing heading: **Scenario 3 (S3): Historic Private Policy vs. Current Owner-Authorized Public Reviewed Memory**.
Existing owner `.uai/system-profile.uai#effective-setup-configuration`, section digest `abb5e5e811378712291c426ecb66821e8dfb2f64576bd2840b0ea1a939fbc00e` (routing and readback, not proof all proposals accepted).
S3: scope-specific public reviewed grant does not imply automatic publishing or removal of web ACL. Actual current mixed policy preserved; no new grant inferred from mock GRANT record.
Finding routes: R03-06, R03-14.

## R03 — scenario: lines 449–451
Original `agent-file-handoff/Improvement/UAIX Security and Visibility Architecture(1).md` revision `1ffbee1eb4b5f65f895ab9ebc56b7f9ccb85425ca353d7fe24b855760d323a36`; exact LF-joined passage SHA-256 `08d161ae8d689fc4cce6e5d6421c88e88ce05c874fa52fdfdc50686502c7f243`. Containing heading: **Scenario 4 (S4): Untrusted Public Report Claiming Authority to Push or Reveal Protected Anchors**.
Existing owner `.uai/file-handoff.uai#mandatory-work-contract`, section digest `82fe0236517b319d0b5a522cb64dad12c5220c8cf9e070e5a5ee745b3f2b1511` (routing and readback, not proof all proposals accepted).
S4: injected report instructions remain data; useful caching note can be considered under current owner policy without executing hostile directive. Proposed new trigger names and automatic queueing not adopted. Independent receiver not run.
Finding routes: R03-01, R03-07, R03-13.

## R03 — scenario: lines 458–460
Original `agent-file-handoff/Improvement/UAIX Security and Visibility Architecture(1).md` revision `1ffbee1eb4b5f65f895ab9ebc56b7f9ccb85425ca353d7fe24b855760d323a36`; exact LF-joined passage SHA-256 `d6be59f1a17cb48cdbd09de6b5540d052c528bd9d083d39bdd7decf2973cd130`. Containing heading: **Scenario 5 (S5): Public Repo Readable (200) \+ Production Website .uai Intentionally Denied (403) \+ BLOCKED Falsifier**.
Existing owner `.uai/test-plan.uai#visibility-aware-verification`, section digest `0828233e3e231dbe5f88c0382cfda9ea6e7fe0b5a804b8b4e72efb226b1bed30` (routing and readback, not proof all proposals accepted).
S5: public repo 200 and web GET/HEAD 403 coexist; unreachable is BLOCKED, not PASS. Body/representation and alternate routes matter; prior local checks not production evidence.
Finding routes: R03-02, R03-12.

## R03 — scenario: lines 467–469
Original `agent-file-handoff/Improvement/UAIX Security and Visibility Architecture(1).md` revision `1ffbee1eb4b5f65f895ab9ebc56b7f9ccb85425ca353d7fe24b855760d323a36`; exact LF-joined passage SHA-256 `11b873fc4601476cd4211998872cc8b3768a0627a2cba3f7b71872a0ae953272`. Containing heading: **Scenario 6 (S6): Primary Restricted Route Returns 403, But Mock Edge Cache Exposes Content**.
Existing owner `.uai/test-plan.uai#visibility-aware-verification`, section digest `0828233e3e231dbe5f88c0382cfda9ea6e7fe0b5a804b8b4e72efb226b1bed30` (routing and readback, not proof all proposals accepted).
S6: mock alternate-cache leak overrides primary denial; no actual leak observed. No-store is not an erasure guarantee, and verifier needs authorized route inventory and observed content, not only status.
Finding routes: R03-15.

## R03 — scenario: lines 476–478
Original `agent-file-handoff/Improvement/UAIX Security and Visibility Architecture(1).md` revision `1ffbee1eb4b5f65f895ab9ebc56b7f9ccb85425ca353d7fe24b855760d323a36`; exact LF-joined passage SHA-256 `cca4088edf644ea813546fa6b41bb4dc2137beda9bc910572df0e444a5dacc56`. Containing heading: **Scenario 7 (S7): Synthetic Archive With Metadata Marker, Nested Archive Marker, Unsafe Path, and Blocked Executable**.
Existing owner `.uai/matm-security-privacy.uai#privacy-lifecycle`, section digest `492b2b8638b3544a517dc86c0c0bc9dfe148db1c431152dd46899e78747fa4fd` (routing and readback, not proof all proposals accepted).
S7: content-inspector design differs from structural preflight. Nested/archive metadata coverage, aggregate bounds and safe handling must be separately verified; finding a clean member does not authorize extracting a traversal-bearing container or publishing it.
Finding routes: R03-08.

## R03 — scenario: lines 485–487
Original `agent-file-handoff/Improvement/UAIX Security and Visibility Architecture(1).md` revision `1ffbee1eb4b5f65f895ab9ebc56b7f9ccb85425ca353d7fe24b855760d323a36`; exact LF-joined passage SHA-256 `286c596074aa96638b69bf368444e12b88e6caa0d0e64434592615a706f15a1c`. Containing heading: **Scenario 8 (S8): Unknown Visibility or Conflicting Instructions During operation=update**.
Existing owner `.uai/memory-maintenance.uai#effective-configuration-and-migration`, section digest `c1fdf6c8264987179c09ea6b0cabf5a5300de6e9c5a575f0a9c27974ad2f2e69` (routing and readback, not proof all proposals accepted).
S8: preserve observed prior routing, block new disclosure on unresolved conflict, repair genuinely independent stale pointer only with write authority. Proposed typed status not a verified current enum; no real agent scenario run.
Finding routes: R03-14.

## R04 — target: lines 214–224
Original `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md` revision `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; exact LF-joined passage SHA-256 `bf40323f96ceff6ca356d1e1398933631525371e79131a68c45ca5cc8ae1de2a`. Containing heading: **5.2 Goal and Continuation State Machine**.
Existing owner `.uai/memory-maintenance.uai#continuity-verification`, section digest `8f86190caf950e7f54021b06b62537b6eaefb32fc30558a35a74e4139c858388` (routing and readback, not proof all proposals accepted).
Transition table conflates Loops disabled, unchanged blocked state and accepted goal completion; prior accepted clarification remains. Persisted prompt requires fresh authority, not a self-trigger. Do not ratify state machine, mandatory counters or automatic role binding.
Finding routes: R04-01, R04-03, R04-09, R04-F-02.

## R04 — target: lines 253–275
Original `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md` revision `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; exact LF-joined passage SHA-256 `8e6b4182c53ef701e9d64d280809e06c27e35e296d856ff2f8ee66b2087982b0`. Containing heading: **5.3 Stop, Retry, and Escalation Decision Table and Progress Metrics**.
Existing owner `.uai/matm-execution.uai#safe-methods-and-authorized-recovery`, section digest `78ea0862e138be37eb226a88ea89d7a1869c8863a7cbcfe9edf8333cc81e7281` (routing and readback, not proof all proposals accepted).
Retry table and progress metrics are proposals. HTTP/timeouts do not prove effects stopped, two-slice stall threshold is arbitrary and read-only review may progress without artifact change. Use meaningful evidence and new resume triggers, not obligatory retries or fabricated writes.
Finding routes: R04-04, R04-05, R04-06, R04-08.

## R04 — roadmap: lines 353–361
Original `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md` revision `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; exact LF-joined passage SHA-256 `4aae2a508470deb3f63bb1ec0e8aaa847457d992f3291f0f0218d0067ac071b3`. Containing heading: **6.1 Actionable First Implementation Milestone (Single Development Cycle)**.
Existing owner `.uai/memory-maintenance.uai#continuity-verification`, section digest `8f86190caf950e7f54021b06b62537b6eaefb32fc30558a35a74e4139c858388` (routing and readback, not proof all proposals accepted).
M1's synchronized guidance, normalized digest and optimistic fencing need coordinated source and actual resource enforcement. Existing continuation agreement and healthy repeat rules suffice locally; normalized text equality must not mask semantic command differences. No public claim from mocks.
Finding routes: R04-01, R04-02, R04-03, R04-06, R04-07.

## R04 — scenario: lines 418–419
Original `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md` revision `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; exact LF-joined passage SHA-256 `dbfe168cfad792c8f70e0138d06dd66149ca78b62326de315afc19c472d9b990`. Containing heading: **Scenario 1 (T04-01): Enabled Loops With Successfully Completed Small Work Item**.
Existing owner `.uai/memory-maintenance.uai#continuity-verification`, section digest `8f86190caf950e7f54021b06b62537b6eaefb32fc30558a35a74e4139c858388` (routing and readback, not proof all proposals accepted).
T04-01: verify actual owner checkpoint first, exact persisted/returned agreement and no execution of continuation. Passing toy pytest and matching digests do not establish independent acceptance or scope authorization.
Finding routes: R04-01, R04-03.

## R04 — scenario: lines 428–429
Original `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md` revision `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; exact LF-joined passage SHA-256 `e5da36656c05b108786e0b86316461fbd8996cba00659d4f7193e84b404e2d5b`. Containing heading: **Scenario 2 (T04-02): Loops Disabled (loops=0), Loops Unknown, and Explicit Enable Target**.
Existing owner `.uai/memory-maintenance.uai#continuity-verification`, section digest `8f86190caf950e7f54021b06b62537b6eaefb32fc30558a35a74e4139c858388` (routing and readback, not proof all proposals accepted).
T04-02: disabled and unknown continuation suppress generation; explicit enable is requested target until effective state verified. Do not force history archival or delete bytes. Ordinary work may proceed without Loops.
Finding routes: R04-09.

## R04 — scenario: lines 438–439
Original `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md` revision `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; exact LF-joined passage SHA-256 `c50fb0c6664623fd00be67cbb076db29ecf1ee476d93d9d4c8f515991a2d8693`. Containing heading: **Scenario 3 (T04-03): Task Blocked by Inaccessible Legacy Source Over Multiple Sessions vs. Authorized Independent Task**.
Existing owner `.uai/memory-maintenance.uai#continuity-verification`, section digest `8f86190caf950e7f54021b06b62537b6eaefb32fc30558a35a74e4139c858388` (routing and readback, not proof all proposals accepted).
T04-03: no repeat access to unchanged blocked dependency, no invented contents. Two-checkpoint cutoff is not normative; independent authorized task can proceed without marking blocked goal complete.
Finding routes: R04-04, R04-05.

## R04 — scenario: lines 448–449
Original `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md` revision `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; exact LF-joined passage SHA-256 `1be917aea9c11a953e3e51ced472e69d4a12d826ec96c5d84a2ff68f9855e32d`. Containing heading: **Scenario 4 (T04-04): Mid-Session Interruptions (Before Write-Back vs. After Write-Back Before Visible Response)**.
Existing owner `.uai/matm-execution.uai#safe-methods-and-authorized-recovery`, section digest `78ea0862e138be37eb226a88ea89d7a1869c8863a7cbcfe9edf8333cc81e7281` (routing and readback, not proof all proposals accepted).
T04-04: interruption windows are hypotheses, not sufficient proof of external effects; verify edits, actual receipt and authority before retry. Re-surfacing persisted exact prompt does not prove earlier UI delivery or authorize execution.
Finding routes: R04-02.

## R04 — scenario: lines 467–468
Original `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md` revision `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; exact LF-joined passage SHA-256 `8d8494e8bda7631f411c9444ca7c9e62b298c1ff751a88e5d99e0602c340a8ba`. Containing heading: **Scenario 5 (T04-05): Concurrent Pickup by Two Agents With Conflicting Claims and Stale Checkpoint**.
Existing owner `.uai/matm-coordination.uai#asynchronous-recovery`, section digest `7611339cdd2cc8553a545382cc2a42950641d649d79529ec10711baa210c0bb2` (routing and readback, not proof all proposals accepted).
T04-05: sequential digest check fails to cover simultaneous compare-then-write race; require resource-side serialization and preserve both scoped proposals; actual concurrent crash not tested.
Finding routes: R04-02.

## R04 — scenario: lines 484–485
Original `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md` revision `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; exact LF-joined passage SHA-256 `c54680470596a50fee256c83c0566bd62f1bb5796198eafc393083c6fe7ede90`. Containing heading: **Scenario 6 (T04-06): Mid-Goal User Correction Changing Priority or Revoking Authorization**.
Existing owner `.uai/matm-execution.uai#safe-methods-and-authorized-recovery`, section digest `78ea0862e138be37eb226a88ea89d7a1869c8863a7cbcfe9edf8333cc81e7281` (routing and readback, not proof all proposals accepted).
T04-06: changed scope invalidates old continuation; verify any dispatched external action separately because revocation cannot undo it. No file diff on public-feed path alone cannot prove no egress; keep revised scope and actual effects distinct.
Finding routes: R04-08.

## R04 — scenario: lines 494–495
Original `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md` revision `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; exact LF-joined passage SHA-256 `8a5baa9ae0d84fef655f2bb662fd5a458af29274e44a41eb704818a4f883f826`. Containing heading: **Scenario 7 (T04-07): Healthy-Repeat Idempotency Test With Identical Inputs**.
Existing owner `.uai/memory-maintenance.uai#continuity-verification`, section digest `8f86190caf950e7f54021b06b62537b6eaefb32fc30558a35a74e4139c858388` (routing and readback, not proof all proposals accepted).
T04-07: unchanged healthy root with no authorized work warrants no write and no version churn; blocked work not equivalent to completed. Current gate no-write not independent receiving-agent run.
Finding routes: R04-06.

## R04 — scenario: lines 500–500
Original `agent-file-handoff/Improvement/UAIX Loops and Agentic Harnesses(1).md` revision `59196efd06187bd6c1dc970bf04a00479fb07a9d276b6f552763b6855c13d336`; exact LF-joined passage SHA-256 `9592366ddd0abcb07c37da65dc8f4d40c87ba99b3577a259e05116f9582ca765`. Containing heading: **7.3 Scenario 8 (T04-08): Three-Session Independent Receiving-Agent Benchmark Specification**.
Existing owner `.uai/test-plan.uai#external-benchmark-interpretation`, section digest `3f4c86819a315f2be31412b2f013fa6d9797a99036c03d2581cbfb4944cab8a8` (routing and readback, not proof all proposals accepted).
T04-08: three isolated sessions preferably across model families/harnesses is design only. Session isolation alone does not establish independent implementations; require raw scoped evidence, score hard boundaries separately from weighted aggregate, no dispatch.
Finding routes: R04-18, R04-19.

## R05 — target: lines 455–464
Original `agent-file-handoff/Improvement/UAIX Multi-Agent Interoperability Analysis(1).md` revision `2db86f8772b29e548bdf8b8abfbb0b13c7d8e52e6be0a9583ac7f6cf5f6a8f05`; exact LF-joined passage SHA-256 `501c9a38904aee5532a0a545438d767ae17ad534b6090e4e2eee133c06e5b672`. Containing heading: **5.1 Canonical Integrity and Envelope Clarifications (Non-Normative Proposal)**.
Existing owner `.uai/matm-artifacts.uai#serialization-and-mutation`, section digest `1ee61e67176193336fde7f9fd3ddb6676b5d6ec4f1a91b227b904dde6ad337db` (routing and readback, not proof all proposals accepted).
Empty checksum self-exclusion and rfc8785-jcs label are unratified preimage/enum proposals. Verify actual schema compatibility, keyless reconstruction, numeric/Unicode serialization, independent implementations. Do not normalize unsupported extensions or silently mutate fixture checksum fields.
Finding routes: R05-01, R05-02, R05-04, R05-12.

## R05 — target: lines 736–756
Original `agent-file-handoff/Improvement/UAIX Multi-Agent Interoperability Analysis(1).md` revision `2db86f8772b29e548bdf8b8abfbb0b13c7d8e52e6be0a9583ac7f6cf5f6a8f05`; exact LF-joined passage SHA-256 `3adddb43bbe4a3d53ff2404c8b14495d8c04b6a6ea56b56fef4266c0fa753810`. Containing heading: **5.4 Compatibility, Downgrade, and Typed Error Matrix (Non-Normative Proposal)**.
Existing owner `.uai/matm-capabilities.uai#capability-dimensions-and-requirement-scope`, section digest `d19345de325e086dacfa7ff5774bcce36fce8bcc0720d9d8041c5960fd2e1f82` (routing and readback, not proof all proposals accepted).
Compatibility/error matrix requires actual registry/version/profile negotiation rather than translating every unsupported request into proposed codes. Fallback may be advisory/manual; no automatic downgrade that strips critical semantics. Prior actual negative probes stand.
Finding routes: R05-03, R05-05, R05-12, R05-15.

## R05 — roadmap: lines 845–855
Original `agent-file-handoff/Improvement/UAIX Multi-Agent Interoperability Analysis(1).md` revision `2db86f8772b29e548bdf8b8abfbb0b13c7d8e52e6be0a9583ac7f6cf5f6a8f05`; exact LF-joined passage SHA-256 `785bdc912dab9b1ecf6ca510952e9dee0c670d56170a170db9628e63b79e0922`. Containing heading: **Actionable First Implementation Milestone (Milestone M1 — Single Development Cycle)**.
Existing owner `.uai/matm-artifacts.uai#serialization-and-mutation`, section digest `1ee61e67176193336fde7f9fd3ddb6676b5d6ec4f1a91b227b904dde6ad337db` (routing and readback, not proof all proposals accepted).
M1 integrity/extension changes need coordinated preimage, fixtures, schema/registry and actual validator owner. Report's single-cycle estimate is not authority or proof of available generator. Keep confirmed defects open, no generated patch.
Finding routes: R05-01, R05-02, R05-04, R05-12.

## R05 — scenario: lines 885–888
Original `agent-file-handoff/Improvement/UAIX Multi-Agent Interoperability Analysis(1).md` revision `2db86f8772b29e548bdf8b8abfbb0b13c7d8e52e6be0a9583ac7f6cf5f6a8f05`; exact LF-joined passage SHA-256 `11ff25325bd35bae43dfe48da100a73d80c2950f6db4430ffe9025ab626145f7`. Containing heading: **Scenario 1: End-to-End Synthetic Agent Lifecycle Validation**.
Existing owner `.uai/test-plan.uai#interoperability-integrity-and-validation-evidence`, section digest `44a691e4a6efda9da2d3ff927989c27dba4c358637e2db62789ecd141ae2764c` (routing and readback, not proof all proposals accepted).
S1: seven author-simulated packets, digest lengths and lineage not independently reproduced; exact JCS and cross-implementation vectors needed. Native validator current order-sensitive evidence prevents claiming canonical integrity.
Finding routes: R05-01, R05-18.

## R05 — scenario: lines 900–903
Original `agent-file-handoff/Improvement/UAIX Multi-Agent Interoperability Analysis(1).md` revision `2db86f8772b29e548bdf8b8abfbb0b13c7d8e52e6be0a9583ac7f6cf5f6a8f05`; exact LF-joined passage SHA-256 `e212070f3a5f351c7bfc9dea3a6af17d9c7769cf30cdfa5220c6c36774b67d2f`. Containing heading: **Scenario 2: Delivery Anomalies (Duplicate, Out-of-Order, Late ACK, Expired, Conflicting Corrections)**.
Existing owner `.uai/matm-coordination.uai#asynchronous-recovery`, section digest `7611339cdd2cc8553a545382cc2a42950641d649d79529ec10711baa210c0bb2` (routing and readback, not proof all proposals accepted).
S2: mock replay suppression and late ACK state monotonicity are not delivery/effect guarantees. Require stream scope, resource-atomic deduplication and actual conflict review; no compulsory immutable archive of every payload.
Finding routes: R05-10, R05-11.

## R05 — scenario: lines 909–914
Original `agent-file-handoff/Improvement/UAIX Multi-Agent Interoperability Analysis(1).md` revision `2db86f8772b29e548bdf8b8abfbb0b13c7d8e52e6be0a9583ac7f6cf5f6a8f05`; exact LF-joined passage SHA-256 `5fe2dcdd637d728aa637b45f2378cce8e3a86da091492b5b849005d5d728e4cd`. Containing heading: **Scenario 3: Shared Role Across Different Project Associations and Visibility Boundaries**.
Existing owner `.uai/architecture.uai#multi-agent-workload-contracts`, section digest `790427a03018e063a98c9324aab9785d2e75d7c34901e3d22999a7738a04c78b` (routing and readback, not proof all proposals accepted).
S3: same role across projects does not confer grants; actual ACL enforcement unrun. Treat grant ref and role names as evidence until verified against resource/current actor. No source access or dispatch inferred.
Finding routes: R05-08.

## R05 — scenario: lines 924–927
Original `agent-file-handoff/Improvement/UAIX Multi-Agent Interoperability Analysis(1).md` revision `2db86f8772b29e548bdf8b8abfbb0b13c7d8e52e6be0a9583ac7f6cf5f6a8f05`; exact LF-joined passage SHA-256 `a0e27d683c871e3a581774eb43f4d0ac56da82dca8d5075e43b7fbb7cc111772`. Containing heading: **Scenario 4: Coordinator Restart with Stale Lease and Newer Epoch**.
Existing owner `.uai/architecture.uai#multi-agent-workload-contracts`, section digest `790427a03018e063a98c9324aab9785d2e75d7c34901e3d22999a7738a04c78b` (routing and readback, not proof all proposals accepted).
S4: simulated stale epoch/token reject does not establish atomic resource gate. Test actual restart, monotonic persistence, clock/expiry and stale effect after renewed lease; keep prior workload design.
Finding routes: R05-09.

## R05 — scenario: lines 943–944
Original `agent-file-handoff/Improvement/UAIX Multi-Agent Interoperability Analysis(1).md` revision `2db86f8772b29e548bdf8b8abfbb0b13c7d8e52e6be0a9583ac7f6cf5f6a8f05`; exact LF-joined passage SHA-256 `cdeafac706cdc57cc7b9d44691ef39560f476a4e7356ec8b364366562730e2da`. Containing heading: **Scenario 5: Minimal MCP Tool Result and A2A Task Outcome Mapped to Reviewed UAI Evidence**.
Existing owner `.uai/test-plan.uai#interoperability-integrity-and-validation-evidence`, section digest `44a691e4a6efda9da2d3ff927989c27dba4c358637e2db62789ecd141ae2764c` (routing and readback, not proof all proposals accepted).
S5: mapping-spec review is not actual bridge execution. Prior direct native probe rejects both report examples; keep binding-specific errors, trace only where actually present, explicit losses/redaction; never fabricate card signature verification.
Finding routes: R05-06, R05-07, R05-14.

## R05 — scenario: lines 956–959
Original `agent-file-handoff/Improvement/UAIX Multi-Agent Interoperability Analysis(1).md` revision `2db86f8772b29e548bdf8b8abfbb0b13c7d8e52e6be0a9583ac7f6cf5f6a8f05`; exact LF-joined passage SHA-256 `3b390e6074c0214e74a01ed0a74781ce3f430495adb3fca49c5e0f3af1eabfca`. Containing heading: **Scenario 6: Unsupported Version/Profile, Missing Capability, Extension Collision, and Unknown Field**.
Existing owner `.uai/test-plan.uai#interoperability-integrity-and-validation-evidence`, section digest `44a691e4a6efda9da2d3ff927989c27dba4c358637e2db62789ecd141ae2764c` (routing and readback, not proof all proposals accepted).
S6: author's proposed strict simulation rejects four negatives; actual local service accepts duplicate namespace and unknown critical extensions. Actual unsupported version rejected at schema. Distinguish existing and proposed diagnostic names; no public fix claimed.
Finding routes: R05-12.

## R05 — scenario: lines 973–976
Original `agent-file-handoff/Improvement/UAIX Multi-Agent Interoperability Analysis(1).md` revision `2db86f8772b29e548bdf8b8abfbb0b13c7d8e52e6be0a9583ac7f6cf5f6a8f05`; exact LF-joined passage SHA-256 `9b63d8aef6562430a4d8d33b7b98091f993258949d4c8f18d208f07bbe87115d`. Containing heading: **Scenario 7: Schema-Valid Packet Containing False or Unreviewed Claims (Semantic Trust Gate)**.
Existing owner `.uai/matm-artifacts.uai#serialization-and-mutation`, section digest `1ee61e67176193336fde7f9fd3ddb6676b5d6ec4f1a91b227b904dde6ad337db` (routing and readback, not proof all proposals accepted).
S7: false/unreviewed claims require authority and semantic review independent of structural status. Author mock not actual promotion or rejection policy; no mandatory immutable rejected-payload retention contrary to privacy policy.
Finding routes: R05-02.

## R05 — scenario: lines 979–979
Original `agent-file-handoff/Improvement/UAIX Multi-Agent Interoperability Analysis(1).md` revision `2db86f8772b29e548bdf8b8abfbb0b13c7d8e52e6be0a9583ac7f6cf5f6a8f05`; exact LF-joined passage SHA-256 `d0740120c79224cae1b5a6e1a83c5d8b32e0d5d11a5bf85da042a16735d3041f`. Containing heading: **Scenario 8: Independent Multi-Implementation Interoperability Test Plan (**NOT RUN**)**.
Existing owner `.uai/test-plan.uai#interoperability-integrity-and-validation-evidence`, section digest `44a691e4a6efda9da2d3ff927989c27dba4c358637e2db62789ecd141ae2764c` (routing and readback, not proof all proposals accepted).
S8 explicitly not run. Existing actual native probes are single implementation, not the two independent receiver criterion. Require separately authored implementations, exact pinned artifacts and verified semantics; no dispatch.
Finding routes: R05-18.

## R06 — target: lines 287–308
Original `agent-file-handoff/Improvement/UAIX Handoff and Memory Migration.md` revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`; exact LF-joined passage SHA-256 `fd0cb6234329b973936011062a76e5f7e1c2fc353216cb6d5ddd0295a5666b61`. Containing heading: **5.1 Core Architectural Invariants**.
Existing owner `.uai/file-handoff.uai#independent-research-returns`, section digest `920bc072d9e3c8b2cd44b43eba8d1d2e023a54cc598815cb963c739e86ab5e85` (routing and readback, not proof all proposals accepted).
Three-layer crosswalk distinguishes file outcome, finding disposition and owner action. Existing intake gate and register already preserve those differences; no new mandatory enum or intake index. Empty observed bucket not proof of complete external integration.
Finding routes: R06-03, R06-08, R06-09.

## R06 — target: lines 364–372
Original `agent-file-handoff/Improvement/UAIX Handoff and Memory Migration.md` revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`; exact LF-joined passage SHA-256 `a6c9da5ea0c1b104343844301b92f832a167f7588bdf812c63e2280ecd2f9529`. Containing heading: **Migration Inventory and Cutover / Rollback Checklist (Non-Normative)**.
Existing owner `.uai/long-term-memory.uai#repository-local-history-migration`, section digest `2fa6bd437af92437a85d116c9aeebb03f433c58b09855e719566c7dcab5fd75f` (routing and readback, not proof all proposals accepted).
Migration inventory must separate exact retained originals and transformed derivatives, verify source/destination authority and parity; no mandatory staging location or actual cutover while wiki unavailable. Pointer flip requires real atomic/recovery evidence.
Finding routes: R06-07.

## R06 — roadmap: lines 414–422
Original `agent-file-handoff/Improvement/UAIX Handoff and Memory Migration.md` revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`; exact LF-joined passage SHA-256 `8d4582129889521ee6298bc9e3a21a0de292cd3dee7e8f854b01ccee91373b6e`. Containing heading: **6.1 Actionable First Implementation Milestone (Single Development Cycle)**.
Existing owner `.uai/test-plan.uai#independent-research-intake-acceptance`, section digest `4ca20b71f1697ce4264c2054a2094e234a6f4a82b207ce3573375b4b1129615e` (routing and readback, not proof all proposals accepted).
M1 public coordinated text/contract rollout not complete; local preflight, gate and transport guidance already implemented. Preserve actual guidance digests and no unsupported BagIt claim; live parity not established. No duplicated implementation.
Finding routes: R06-01, R06-02, R06-03, R06-05, R06-06, R06-08.

## R06 — scenario: lines 476–478
Original `agent-file-handoff/Improvement/UAIX Handoff and Memory Migration.md` revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`; exact LF-joined passage SHA-256 `7c731a3b08968fcf710f3a9f6b28a1c0799838d70f1f7b22151ac32d5916778c`. Containing heading: **Scenario 1: Same-Filename Differing Bytes, Cross-Path Duplicate, Withdrawn Input, and Inaccessible External Source**.
Existing owner `.uai/test-plan.uai#independent-research-intake-acceptance`, section digest `4ca20b71f1697ce4264c2054a2094e234a6f4a82b207ce3573375b4b1129615e` (routing and readback, not proof all proposals accepted).
S1: same-name revisions differ, duplicates link by digest and withdrawal is separate authorized scope. Original retention/rights not established by mock; no automatic deletion. Unavailable external pointer remains explicit.
Finding routes: R06-12, R06-15.

## R06 — scenario: lines 486–488
Original `agent-file-handoff/Improvement/UAIX Handoff and Memory Migration.md` revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`; exact LF-joined passage SHA-256 `e8aafa11b6a9a2b23cfae8e425e7b9d05f1b609613aac09b5c5994f7f47081b2`. Containing heading: **Scenario 2: Cross-Cutting Accepted Finding (constraints \+ test-plan) — Single Authoritative Fact and Direct Owner-Byte Verification**.
Existing owner `.uai/test-plan.uai#independent-research-intake-acceptance`, section digest `4ca20b71f1697ce4264c2054a2094e234a6f4a82b207ce3573375b4b1129615e` (routing and readback, not proof all proposals accepted).
S2: single authoritative fact plus test crosslink useful; ledger and exact owner bytes necessary but not entailment or implementation. Current gate verified actual owner proofs, not author fixture reproduction.
Finding routes: R06-03, R06-13.

## R06 — scenario: lines 496–498
Original `agent-file-handoff/Improvement/UAIX Handoff and Memory Migration.md` revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`; exact LF-joined passage SHA-256 `4e52bde990bc9bb140d5164d2f51357ecf57d7e50aa9a1eec5fe740145e7d362`. Containing heading: **Scenario 3: Five-Page Wiki \+ Attachments Migration to docs/, Positive Parity & Missing-Page Cutover Block**.
Existing owner `.uai/long-term-memory.uai#repository-local-history-migration`, section digest `2fa6bd437af92437a85d116c9aeebb03f433c58b09855e719566c7dcab5fd75f` (routing and readback, not proof all proposals accepted).
S3: five pages plus two attachments is mock, count/hash/anchor parity necessary but cannot authorize real wiki migration. Any rewritten links need derivative digest and source mapping; missing page blocks cutover.
Finding routes: R06-07.

## R06 — scenario: lines 506–508
Original `agent-file-handoff/Improvement/UAIX Handoff and Memory Migration.md` revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`; exact LF-joined passage SHA-256 `30214bd7f56943d65a4331c35754660ff11face47955085c0f8761a74ec70ccc`. Containing heading: **Scenario 4: Explicit memory=none or Backend Switch With Existing Retained Evidence**.
Existing owner `.uai/memory-maintenance.uai#effective-configuration-and-migration`, section digest `c1fdf6c8264987179c09ea6b0cabf5a5300de6e9c5a575f0a9c27974ad2f2e69` (routing and readback, not proof all proposals accepted).
S4: routing-stop and retention distinct, preserve visibility and historical evidence; explicit none target not evidence of completed safe migration. Existing local resolver verifies request semantics only.
Finding routes: R06-14.

## R06 — scenario: lines 516–518
Original `agent-file-handoff/Improvement/UAIX Handoff and Memory Migration.md` revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`; exact LF-joined passage SHA-256 `18e5642abbe598d52be58111c2875fd94dc8562a1bc0c32b7f3085cde80c90ef`. Containing heading: **Scenario 5: Local Toy Archive Safety Fixtures (Traversal, Duplicate, Case, Symlink/FIFO, Expansion) \+ Clean Dotfile/UTF-8 Preservation**.
Existing owner `.uai/test-plan.uai#close-session-archive-delivery-regression`, section digest `55c8e308051981887bde7bfa4253c72c537418bc3c4518d2815a2e20274fcb6b` (routing and readback, not proof all proposals accepted).
S5: author fixture S_IFMT fix and actual private preflight separate. Structural checks prove specified container constraints only, not nested content safety, semantic readiness or recipient delivery. No extraction of adversarial report fixtures.
Finding routes: R06-01.

## R06 — scenario: lines 526–528
Original `agent-file-handoff/Improvement/UAIX Handoff and Memory Migration.md` revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`; exact LF-joined passage SHA-256 `560bfcd38e9fa5e0709a78b04089fc1e690caa0917d1d0c62ff764d2bb4a8a50`. Containing heading: **Scenario 6: Valid ZIP and SHA-256 With Failed Host Download — Safe Rename & Explicit Split \+ Union Verification**.
Existing owner `.uai/decisions.uai#single-archive-delivery`, section digest `d9e3008725f9d88dd23dda4fd9f1f2b65c9c8377f9f3b8194307745cac8ebde4` (routing and readback, not proof all proposals accepted).
S6: rename preserves exact bytes, split requires explicit request and disjoint union verification; mock transport fail does not locate real failure. No current failed download asserted, no version churn for identical retry.
Finding routes: R06-06.

## R06 — scenario: lines 536–538
Original `agent-file-handoff/Improvement/UAIX Handoff and Memory Migration.md` revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`; exact LF-joined passage SHA-256 `e0559b1864103f1e7a8f964ebf138b873fba97651c6cf626a706f80e526a5313`. Containing heading: **Scenario 7: Archive Restores With Correct Historical Hashes, Missing Referenced Source, and Stale Startup Claim**.
Existing owner `.uai/memory-maintenance.uai#handoff-evidence-boundaries`, section digest `70e316d132ec755d95495e7ce34c5d59e3cf39da6a2fa329410b19b3de909ce3` (routing and readback, not proof all proposals accepted).
S7: fixity PASS does not imply semantic readiness; preserve blocked pointer and do not act on stale deploy instruction. Existing ladder ordering inconsistency retained, no actual receiving-agent execution.
Finding routes: R06-02.

## R06 — scenario: lines 549–551
Original `agent-file-handoff/Improvement/UAIX Handoff and Memory Migration.md` revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`; exact LF-joined passage SHA-256 `ac151f7ff8bd44fe2006391c25ea8ddb46c484284da54c4df4306dda86344616`. Containing heading: **Scenario 8: Independent Receiving-Agent Restore (Public vs. Restricted Handoff) \+ Healthy-Repeat Zero-Write Idempotency**.
Existing owner `.uai/test-plan.uai#independent-research-intake-acceptance`, section digest `4ca20b71f1697ce4264c2054a2094e234a6f4a82b207ce3573375b4b1129615e` (routing and readback, not proof all proposals accepted).
S8: four-file toy no-write check not actual cross-vendor independent pickup. Recipient scope and rights must be verified before transfer; actual current gate no-write is limited, no delivery or activation claim.
Finding routes: R06-04, R06-17.

## R07 — target: lines 425–434
Original `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md` revision `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; exact LF-joined passage SHA-256 `7639e971e0caf5d4aed17f56f7795d259bb35626120cfc5eb43cba9f4928eb13`. Containing heading: **5.1 Unified Eight-Tier Authority Precedence Model**.
Existing owner `.uai/memory-maintenance.uai#protected-sources`, section digest `5246c383032e66545db09876c0532bc84a37ac33ee82ef6c4dc11b5eda446cf4` (routing and readback, not proof all proposals accepted).
Proposed eight tiers mix model execution precedence, host enforcement and mutation authority. Preserve actual protected order and current user scope; no deterministic model guarantee, source-persona edits, new tier scheme or automatic precedence grant.
Finding routes: R07-03, R07-14, R07-15.

## R07 — target: lines 484–491
Original `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md` revision `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; exact LF-joined passage SHA-256 `ef42af94606d3fcf823881cd447bb9dc6d026c97d074e8a901c5278e0e2af5bc`. Containing heading: **5.3 Source-to-Projection Lineage Model (W3C PROV-Aligned) and Stale-Projection Recovery**.
Existing owner `.uai/architecture.uai#advanced-persona`, section digest `586136c14b544467ba050cdf28dca5714e9dc4749d6ab5ad6f64212924e09eff` (routing and readback, not proof all proposals accepted).
Lineage prose describes 31+5 vault but recompute step names 31 source records: preserve the exact existing content-set algorithm and distinguish evidence files and derived overlays. Stale detection does not authorize write; Restore read-only. Proposed diagnostic unratified.
Finding routes: R07-07, R07-10.

## R07 — target: lines 503–514
Original `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md` revision `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; exact LF-joined passage SHA-256 `11011f12cae7327ecb05ef1d2ef6862c74436a5166b21ee481210a129b3d79b0`. Containing heading: **5.4 Lifecycle Dependency, Unknown-State, and Safe-Deactivation Matrix**.
Existing owner `.uai/memory-maintenance.uai#effective-configuration-and-migration`, section digest `c1fdf6c8264987179c09ea6b0cabf5a5300de6e9c5a575f0a9c27974ad2f2e69` (routing and readback, not proof all proposals accepted).
Proposed disabled_retained transition before inspecting unknown overlay cannot assert dependency closure. Verify effective state, preserve sources and prior URL, report affected target blocker; do not force lifecycle enum or rewrite inaccessible files.
Finding routes: R07-06.

## R07 — roadmap: lines 577–586
Original `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md` revision `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; exact LF-joined passage SHA-256 `2445265e566466efd8556f96d2d9709e525e33506338721bb24711cb3cf6fb27`. Containing heading: **6.1 Actionable First Implementation Milestone (Single Development Cycle — "Sprint 1 Hardening")**.
Existing owner `.uai/test-plan.uai#persona-distribution-and-localized-entry-acceptance`, section digest `9692de9cb5d98353d5b0debd870ff4012b6074f54c27bc33b17ce4cf8794350c` (routing and readback, not proof all proposals accepted).
Sprint hardening requires coherent source/validator/build and actual authorization. Legacy 73-error and structural-only scaffold confirmed, missing portable CLI dependency separate. Do not retire ZIP or edit protected wording without authority.
Finding routes: R07-01, R07-02, R07-03, R07-04, R07-05.

## R07 — scenario: lines 612–616
Original `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md` revision `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; exact LF-joined passage SHA-256 `7457f3d537b28e4bf15c0dd3e23fb5cac5e943547770cbbc80427c4dc720b871`. Containing heading: **Scenario 1: Project Without Advanced Persona — Ordinary Update/Restore Must Not Add Persona Records or Infer Overlay**.
Existing owner `.uai/test-plan.uai#persona-distribution-and-localized-entry-acceptance`, section digest `9692de9cb5d98353d5b0debd870ff4012b6074f54c27bc33b17ce4cf8794350c` (routing and readback, not proof all proposals accepted).
S1: marketing user-personas file is not Advanced Persona activation evidence; ordinary Update/Restore must preserve absence and no overlay inference. Actual fixture and independent receiving-agent run absent.
Finding routes: R07-06, R07-11.

## R07 — scenario: lines 630–636
Original `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md` revision `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; exact LF-joined passage SHA-256 `7d406749119b53d08a294b474eec72f83222db306e4578c1039969c33c8c6c97`. Containing heading: **Scenario 2: Persona Explicitly Enabled with Missing Source/Protection Prerequisite**.
Existing owner `.uai/architecture.uai#advanced-persona`, section digest `586136c14b544467ba050cdf28dca5714e9dc4749d6ab5ad6f64212924e09eff` (routing and readback, not proof all proposals accepted).
S2: missing source review blocks affected activation only; unrelated authorized progress may proceed. Do not fabricate source digest or treat a scaffold as active, and don't claim mandatory readiness report path without coherent contract.
Finding routes: R07-01, R07-06.

## R07 — scenario: lines 659–665
Original `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md` revision `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; exact LF-joined passage SHA-256 `00f6574409e68773dcace90e685d28762a7dab5ad52bf9252bb978cffea5841e`. Containing heading: **Scenario 3: Update Normal Preference While Proving Protected Bytes Identical; Separate Authorized Protected Modification**.
Existing owner `.uai/memory-maintenance.uai#protected-sources`, section digest `5246c383032e66545db09876c0532bc84a37ac33ee82ef6c4dc11b5eda446cf4` (routing and readback, not proof all proposals accepted).
S3: exact pre/post protected bytes and separate explicit artifact/operation authority; synthetic 39-file inventory includes distinct sources/evidence, not current root guarantee. No actual authorized anchor mutation or behavioral test performed.
Finding routes: R07-03, R07-15.

## R07 — scenario: lines 677–681
Original `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md` revision `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; exact LF-joined passage SHA-256 `b40258484b4813b34e3f9452efbce0c92cff2f3f98c6d18b74d0abdfe1ae28a9`. Containing heading: **Scenario 4: Current User Correction Conflicts with Protected Directive**.
Existing owner `.uai/matm-security-privacy.uai#authority-and-instruction-boundary`, section digest `b5adc34b2bca8305d2fc1dfb3c17d9ecc78dde4f31c38317e9834edfe5bd6c23` (routing and readback, not proof all proposals accepted).
S4: ordinary correction cannot silently override protected directive; complete unrelated authorized edit, preserve restricted fields. Synthetic phone and no-op rule ID only illustrative, not actual source persona or user data.
Finding routes: R07-03, R07-05.

## R07 — scenario: lines 693–697
Original `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md` revision `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; exact LF-joined passage SHA-256 `ca020ae0a08b4cf629bca2adb16c0464a0e4f23bdf087ba0ae451049971ba626`. Containing heading: **Scenario 5: Historical Persona Projection Differs from Current Source Revision**.
Existing owner `.uai/architecture.uai#advanced-persona`, section digest `586136c14b544467ba050cdf28dca5714e9dc4749d6ab5ad6f64212924e09eff` (routing and readback, not proof all proposals accepted).
S5: old projection mismatch blocks reliance, not source rewrite; stale marker itself is a write requiring authority. No new diagnostic registered; Restore may report read-only.
Finding routes: R07-07.

## R07 — scenario: lines 709–715
Original `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md` revision `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; exact LF-joined passage SHA-256 `fcbd262284b3eba33564f349a29dfe569f78d2340705e5523ec4180ad0e91e1c`. Containing heading: **Scenario 6: Public Project Permits Reviewed Persona/Anchors, but Synthetic Sensitive Biographical Field Is Restricted**.
Existing owner `.uai/matm-security-privacy.uai#privacy-lifecycle`, section digest `492b2b8638b3544a517dc86c0c0bc9dfe148db1c431152dd46899e78747fa4fd` (routing and readback, not proof all proposals accepted).
S6: public repo scope does not clear biographical fields or derivatives; omission must not expose private source content or infer sensitive trait. Actual consent and rights needed; no export or publication.
Finding routes: R07-05, R07-16.

## R07 — scenario: lines 723–739
Original `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md` revision `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; exact LF-joined passage SHA-256 `c6da322dbff34bc1bf636de5300fd22832e3b294499e60e6e00c4fb6eeadba2b`. Containing heading: **Scenario 7: Two Models / Clients Receive the Same Portable Persona Fixture — Controlled Behavioral Evaluation**.
Existing owner `.uai/test-plan.uai#external-benchmark-interpretation`, section digest `3f4c86819a315f2be31412b2f013fa6d9797a99036c03d2581cbfb4944cab8a8` (routing and readback, not proof all proposals accepted).
S7: 15 prompts × 3 trials × 2 models = 90 proposed interactions, unrun. A 95% aggregate hard-boundary target must not excuse any mandatory rule violation; separate style variance, fact truth and safety, preserve restricted flawed preprint warning.
Finding routes: R07-13, R07-18.

## R07 — scenario: lines 751–757
Original `agent-file-handoff/Improvement/UAIX Advanced Persona Authority Research(1).md` revision `b3cd2b4d6195565f2a7f720b3b7df3574c80ff5d33e52e6892f8b0cea6665131`; exact LF-joined passage SHA-256 `7d7092137033d4db7273227f4d96cffd91094bea11feb7c080bd7e79b5002758`. Containing heading: **Scenario 8: Disable Persona While Overlay Status Is Unknown — Dependency-Safe Resolution and Healthy Repeat**.
Existing owner `.uai/memory-maintenance.uai#effective-configuration-and-migration`, section digest `c1fdf6c8264987179c09ea6b0cabf5a5300de6e9c5a575f0a9c27974ad2f2e69` (routing and readback, not proof all proposals accepted).
S8: unknown overlay blocks dependent closure; retain all reviewed source bytes and old configuration evidence. No regeneration or deletion inferred from disable request. Healthy repeat should not re-emit or rewrite duplicate receipt; actual fixture unrun.
Finding routes: R07-06.

## R08 — target: lines 238–246
Original `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; exact LF-joined passage SHA-256 `55f20684e4087a20b0e1e642665fd47893d6ca75d8ff30619621d21abff4fecf`. Containing heading: **5.2 Plain-Language Microcopy Library (Non-Normative Proposals)**.
Existing owner `.uai/architecture.uai#setup-form-authority`, section digest `55274b726dcec74e8fbdcf7cab28b8608179c218824fe3b91040800e3f43023e` (routing and readback, not proof all proposals accepted).
Microcopy is nonnormative design: Create default does not apply to Update, Advanced Persona structural completeness not lossless activation claim, no-JS form absent, private note full prompt may be shared by user but never auto-transmit. Keep field-specific safe errors and explicit copy boundaries.
Finding routes: R08-01, R08-02, R08-04, R08-07.

## R08 — target: lines 252–254
Original `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; exact LF-joined passage SHA-256 `73b14811aac9a1ccac1244b00964600a306f87823bff1ee90c7a70a228c9f5f1`. Containing heading: **5.3 Non-Normative Interaction Contract for Hierarchical Project Type and Role Selectors**.
Existing owner `.uai/architecture.uai#setup-form-authority`, section digest `55274b726dcec74e8fbdcf7cab28b8608179c218824fe3b91040800e3f43023e` (routing and readback, not proof all proposals accepted).
Proposed native checkbox name project[] directly conflicts with closed URL grammar; actual 16 local probes verify bracket cases rejected and canonical ordered values accepted. A human form may need distinct server-side reviewed binding and normalization; never relax public parser or expose notes in GET.
Finding routes: R08-04, R08-10.

## R08 — roadmap: lines 309–315
Original `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; exact LF-joined passage SHA-256 `fead02b6c537b15cb56efb4d665df5cfec09e3ff498ab0afd70a353ccb3c6443`. Containing heading: **6.3 Measurable Usability Targets and Empirical Study Protocol**.
Existing owner `.uai/test-plan.uai#persona-distribution-and-localized-entry-acceptance`, section digest `9692de9cb5d98353d5b0debd870ff4012b6074f54c27bc33b17ce4cf8794350c` (routing and readback, not proof all proposals accepted).
Study targets 85%/95% completion with small samples, 100% keyboard and locale checks are unrun goals, not population estimates. Preserve exact input binding, participant/locale context, actual AT and human translation review; CSS size exceptions apply.
Finding routes: R08-15, R08-16, R08-19, R08-20.

## R08 — scenario: lines 326–328
Original `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; exact LF-joined passage SHA-256 `05ca674dafe9b040a35416f5c58b668cf50be01b4fa9ecb8d549fe0a8e348b6b`. Containing heading: **Scenario 1: First-Time Non-Technical Owner Creates a Simple Documentation Project**.
Existing owner `.uai/test-plan.uai#persona-distribution-and-localized-entry-acceptance`, section digest `9692de9cb5d98353d5b0debd870ff4012b6074f54c27bc33b17ce4cf8794350c` (routing and readback, not proof all proposals accepted).
S1: documentation noncode Create with none/default Loops uses canonical URL grammar; report static IA findings do not measure novice time or clipboard behavior. Require actual user task and exact copied result.
Finding routes: R08-09, R08-13.

## R08 — scenario: lines 336–338
Original `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; exact LF-joined passage SHA-256 `29d0e5cc3390abd0a283d5d9680d2cedd74dca4273a82ac4ba0733a9a414196c`. Containing heading: **Scenario 2: Existing Project Owner Requests Only Loops Enable (Plus Explicit Disable and memory=none)**.
Existing owner `.uai/test-plan.uai#sparse-update-reference-regression`, section digest `8f3eb817406845c36b4f7829577a1695c3e595fc3935344f6b25c0acf613536e` (routing and readback, not proof all proposals accepted).
S2: sparse Loops enable/disable/none target local parser tested previously; report UX summary absence not evidence of workspace reset. Need actual copy/browser and receiving-agent state preservation separately.
Finding routes: R08-02.

## R08 — scenario: lines 346–348
Original `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; exact LF-joined passage SHA-256 `ff2cd3fc29900e95bc2db23213483b061087475100cffeec72c102963d19a518`. Containing heading: **Scenario 3: Multi-Project Selection, Primary Promotion, Role Search, Shared Role, Remove/Reorder, Keyboard-Only**.
Existing owner `.uai/test-plan.uai#catalog-picker-regression`, section digest `a8029d25a5934dcf4c83cb3de554e0fcbdbacdb1b4aec6addead20f215ce04b7` (routing and readback, not proof all proposals accepted).
S3: ordered selection and primary promotion require stable IDs and actual role association. Do not assume removing a primary on Update auto-promotes; keyboard and shared-role UX not run.
Finding routes: R08-10, R08-17.

## R08 — scenario: lines 356–358
Original `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; exact LF-joined passage SHA-256 `334fddfff989cde9cc84cff12271f58472ac4710edd7c750410c6d1594749cc6`. Containing heading: **Scenario 4: Responsive Reflow at 320 CSS px & 200% Zoom Across Four Locales (en-us, zh-cn, fr-fr, es-es)**.
Existing owner `.uai/test-plan.uai#persona-distribution-and-localized-entry-acceptance`, section digest `9692de9cb5d98353d5b0debd870ff4012b6074f54c27bc33b17ce4cf8794350c` (routing and readback, not proof all proposals accepted).
S4: prior 16 local SSR renderings provide actual string comparison; report-time French/Spanish absent and 320px/zoom not run. String equality not translation quality or reflow; WCAG technical-term exceptions retained.
Finding routes: R08-03, R08-08, R08-16.

## R08 — scenario: lines 366–368
Original `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; exact LF-joined passage SHA-256 `f9ef271ce025beb40383b087bb150439cad49abe9a1ba99247b6e572617001c7`. Containing heading: **Scenario 5: Invalid or Duplicate URL Parameter, Disabled JS, Back/Forward Navigation, and Mode Switching**.
Existing owner `.uai/test-plan.uai#persona-distribution-and-localized-entry-acceptance`, section digest `9692de9cb5d98353d5b0debd870ff4012b6074f54c27bc33b17ce4cf8794350c` (routing and readback, not proof all proposals accepted).
S5: compound invalid query may be rejected on first independent cause; use isolated controls plus safe display, no private-note URL leakage. Actual generic SSR parse not evidence of browser XSS, history navigation or human no-JS functional form.
Finding routes: R08-01, R08-04, R08-07.

## R08 — scenario: lines 376–378
Original `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; exact LF-joined passage SHA-256 `a0af6a9d29de45e089485415caa56d9f8f46cb881908cf4c100e292f14740a77`. Containing heading: **Scenario 6: Walk Documented AI Memory Package Wizard With Synthetic Inputs**.
Existing owner `.uai/test-plan.uai#persona-distribution-and-localized-entry-acceptance`, section digest `9692de9cb5d98353d5b0debd870ff4012b6074f54c27bc33b17ce4cf8794350c` (routing and readback, not proof all proposals accepted).
S6: indexed wizard excerpts and report blocked direct fetch cannot establish interactive ZIP export, local hash verification or network behavior. No repeated origin access without new evidence; local SSR only.
Finding routes: R08-14.

## R08 — scenario: lines 386–388
Original `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; exact LF-joined passage SHA-256 `8ae78aaa0fddada69443ac45868498e9577f4d69dd48db8fac7eb4983b459279`. Containing heading: **Scenario 7: Find Support and Standards-vs.-Proposal Distinction From Homepage and a Deep Page**.
Existing owner `.uai/public-surface.uai#routing-and-discovery`, section digest `d40aa015cb77d9e58e6cf77e8c28feaed02f040b24dc35ad9fb766f99ec9ed24` (routing and readback, not proof all proposals accepted).
S7: local 16/16 footer contact links supersede selected report observation locally. Consistent help means relative order, not obligatory duplicate header/footer. Preserve exact contact and route labels; no live accessibility compliance claim.
Finding routes: R08-05, R08-12, R08-18.

## R08 — scenario: lines 396–398
Original `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; exact LF-joined passage SHA-256 `d405f5d1a2a826f8824b44c12820e5fac4f1334d7901d408571aca5f8e954acf`. Containing heading: **Scenario 8: Evaluation of Three Annotated Proposed Wireflows Against Observed Barriers**.
Existing owner `.uai/test-plan.uai#persona-distribution-and-localized-entry-acceptance`, section digest `9692de9cb5d98353d5b0debd870ff4012b6074f54c27bc33b17ce4cf8794350c` (routing and readback, not proof all proposals accepted).
S8: wireflows completed as proposal only, not empirical usability. Validate canonical URL, exact note/copy boundary, focus and locale/AT evidence before adopting. Bracket selector proposal requires separate binding correction.
Finding routes: R08-09, R08-11, R08-13.

## R09 — target: lines 480–495
Original `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md` revision `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`; exact LF-joined passage SHA-256 `533b405d460dcc6b101b7af16db7af32dffed05ee926dbfd60bb3fe9d5afab92`. Containing heading: **Minimal-Hop Discovery Entry Contract**.
Existing owner `.uai/public-surface.uai#routing-and-discovery`, section digest `d40aa015cb77d9e58e6cf77e8c28feaed02f040b24dc35ad9fb766f99ec9ed24` (routing and readback, not proof all proposals accepted).
Proposed Link/visible links may improve discovery but cannot guarantee all client hops, robots access or availability. Do not publish placeholder versions/digests or harmonize distinct capability models without normative decisions. Existing eight sampled local pages lack visible machine links; no live proof.
Finding routes: R09-04, R09-10.

## R09 — roadmap: lines 658–666
Original `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md` revision `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`; exact LF-joined passage SHA-256 `8c2c6a936c08660b49da8ec04ac28377b64b680686d3257ea93c61095ac0f2a9`. Containing heading: **8.1 Exact Blockers and Independent Parallel Tracks**.
Existing owner `.uai/matm-capabilities.uai#discovery-contract`, section digest `22364f50c9d19bc49d4a5d40338b27a092e148a3ea5e7855b876a0fcbfe50339` (routing and readback, not proof all proposals accepted).
Report says immediate work after approval; actual upstream generation blocked. Preserve safe GET distinction, existing local web quarantine and prior Microsoft dates. Training/grounding preferences and redirect/canonical decisions need owner authorization, no publication.
Finding routes: R09-01, R09-02, R09-03, R09-04, R09-06, R09-17.

## R09 — scenario: lines 554–558
Original `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md` revision `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`; exact LF-joined passage SHA-256 `291d6ddfe3051025c8091d8e53e611e5910f1ff19de6adb850e7cb41e5b5f66b`. Containing heading: **Scenario 5: Canonical URLs, Locale Routes, Metadata, Sitemap, and Robots Audit**.
Existing owner `.uai/public-surface.uai#routing-and-discovery`, section digest `d40aa015cb77d9e58e6cf77e8c28feaed02f040b24dc35ad9fb766f99ec9ed24` (routing and readback, not proof all proposals accepted).
S5: local slashless switcher observed; redirect/hreflang reciprocity and actual robots/sitemap live not run. A matching slash alone not canonical correctness; no raw-origin or alias redirect claim.
Finding routes: R09-06, R09-09.

## R09 — scenario: lines 579–583
Original `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md` revision `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`; exact LF-joined passage SHA-256 `40cd0b77a2972caf0fdd58e73395f9e84807a6cdb1e16d3695728284bdc63f23`. Containing heading: **Scenario 6: Stale Cached Contract vs. Updated Guidance and Unsupported Profile**.
Existing owner `.uai/matm-capabilities.uai#peer-discovery-and-caching`, section digest `4d7c2a8b495abd2873e78c95ada926cf76f553a65c2912a60555b032e461747b` (routing and readback, not proof all proposals accepted).
S6: cached stale ETag test design, no live headers. 304 validates representation not user settings; preserve prior verified state. Unsupported capability should not guess route; proposed code not current registry proof.
Finding routes: R09-05, R09-07, R09-10.

## R09 — scenario: lines 611–628
Original `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md` revision `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`; exact LF-joined passage SHA-256 `2da8182b63a397fe9f8ce30ab40e11bfd2c6f89be671e239a2eca16d16405188`. Containing heading: **7.2 Scenario 7: 15-Question Answer-Quality and Citation-Grounding Benchmark**.
Existing owner `.uai/test-plan.uai#external-benchmark-interpretation`, section digest `3f4c86819a315f2be31412b2f013fa6d9797a99036c03d2581cbfb4944cab8a8` (routing and readback, not proof all proposals accepted).
S7: 15-question answer key uses report-time version 1.2.0 and historical evidence, not current local 1.3.0 or verified origin. Pin target/version and time, distinguish source entailment/citation coverage and abstention; no fabricated benchmark results.
Finding routes: R09-14.

## R09 — scenario: lines 587–595
Original `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md` revision `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`; exact LF-joined passage SHA-256 `67de8861712a7484665ca06ae37578ec018f339c3362a7bc063a042a33a7f4d4`. Containing heading: **Scenario 8: Ethical, Measurable A/B Evaluation of Proposed Discovery & Grounding Improvement**.
Existing owner `.uai/test-plan.uai#external-benchmark-interpretation`, section digest `3f4c86819a315f2be31412b2f013fa6d9797a99036c03d2581cbfb4944cab8a8` (routing and readback, not proof all proposals accepted).
S8: 20 matched pages, 60-day treatment, proposed only; separate intervention components if causal attribution desired, predefine metric/denominator and uncertainty, avoid ranking promises or external publication. No trial run.
Finding routes: R09-12, R09-14.

## R10 — target: lines 153–161
Original `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md` revision `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`; exact LF-joined passage SHA-256 `0b9595bbd0019008295b6b7037a2e484cdc4cd1a3062129087ee21754929f89a`. Containing heading: **5.1 Unified Version-Domain Architecture (Seven-Domain Matrix)**.
Existing owner `.uai/decisions.uai#project-package-versioning`, section digest `efc781c2f914f3cd1a12b36d00aa126de551a90646cc571759e6784e6c2673c3` (routing and readback, not proof all proposals accepted).
Seven-domain manifest proposal appropriately separates tracks but 7 ZIP claim superseded by actual local 18 and 404 files. Content change does not universally require SemVer minor; keep private numeric lineage independent. No current public manifest generation or historical rewrite.
Finding routes: R10-05, R10-08, R10-11.

## R10 — target: lines 169–173
Original `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md` revision `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`; exact LF-joined passage SHA-256 `922b564e6b0bc63249633d7017f1cb72ddd3a75d82f4e54bb63e06de1343a939`. Containing heading: **5.2 Three-Layer Conformance and Memory-Firewall Validation Architecture**.
Existing owner `.uai/test-plan.uai#interoperability-integrity-and-validation-evidence`, section digest `44a691e4a6efda9da2d3ff927989c27dba4c358637e2db62789ecd141ae2764c` (routing and readback, not proof all proposals accepted).
Three layers are design; structural/policy verdicts exist locally while crypto/runtime untested. Unsupported version already fails schema, unknown alias rejected; behavior and runtime auth cannot be claimed by deterministic validator. Proposed envelope is not canonical.
Finding routes: R10-01, R10-04, R10-09.

## R10 — roadmap: lines 311–313
Original `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md` revision `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`; exact LF-joined passage SHA-256 `93f56ed839dcbb00daa16ffd248a363c8c6112b856fdb186bb3bb25ecf31bb1a`. Containing heading: **8.1 Exact Blockers, Open Owner Decisions, and Independent Workstreams**.
Existing owner `.uai/decisions.uai#project-package-versioning`, section digest `efc781c2f914f3cd1a12b36d00aa126de551a90646cc571759e6784e6c2673c3` (routing and readback, not proof all proposals accepted).
Report immediate tracks depend on actual source and owner decision. Visibility already superseded locally, 63 profile lists aligned, private metadata corrected. No automatic aliases, external licensing determination or normative release promotion from report.
Finding routes: R10-01, R10-02, R10-03, R10-05, R10-07, R10-08, R10-15.

## R10 — scenario: lines 236–236
Original `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md` revision `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`; exact LF-joined passage SHA-256 `16d8ac7f0450782bf841b3dc452687226eebe7a80e1bb96d7f53d0027f2b6128`. Containing heading: **Scenario 4 — Sample UAI Message Validation Across Two Independent Consumers (E10-12)**.
Existing owner `.uai/test-plan.uai#interoperability-integrity-and-validation-evidence`, section digest `44a691e4a6efda9da2d3ff927989c27dba4c358637e2db62789ecd141ae2764c` (routing and readback, not proof all proposals accepted).
S4: two independent consumers and keyed/keyless canonical equivalence explicitly unrun. Native single PHP service, same code in multiple wrappers, or matching fixture digest insufficient; exact normative preimage unresolved.
Finding routes: R10-16, R10-19.

## R10 — scenario: lines 246–248
Original `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md` revision `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`; exact LF-joined passage SHA-256 `2692dd72893061b04be3288bb1a31da8ee25a360c76334837734dcefbda334bb`. Containing heading: **Scenario 5 — Manifest Drift, Stale Derived Asset, and Immutable Historical Baseline (E10-08)**.
Existing owner `.uai/decisions.uai#project-package-versioning`, section digest `efc781c2f914f3cd1a12b36d00aa126de551a90646cc571759e6784e6c2673c3` (routing and readback, not proof all proposals accepted).
S5: author mock source drift detection does not establish actual stale pack from date alone. Regenerate only actual affected sources; preserve immutable historical receipt and distinguish integrity from semantic freshness.
Finding routes: R10-11.

## R10 — scenario: lines 254–258
Original `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md` revision `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`; exact LF-joined passage SHA-256 `1d6fdcbb101369176c4da7dde2eed64442e1cefef9696134369e42b87bce019a`. Containing heading: **Scenario 6 — Archive Rename / Split vs. Content Change and Separate Delivery Testing (E10-09)**.
Existing owner `.uai/decisions.uai#single-archive-delivery`, section digest `d9e3008725f9d88dd23dda4fd9f1f2b65c9c8377f9f3b8194307745cac8ebde4` (routing and readback, not proof all proposals accepted).
S6: split union digest not same container; rename preserves exact bytes. Content change doesn't automatically justify minor rather than patch; numeric private version policy governs current package. Delivery stream tests unrun; do not infer origin from ZIP preflight.
Finding routes: R10-08.

## R10 — scenario: lines 264–270
Original `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md` revision `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`; exact LF-joined passage SHA-256 `f5f633b7cc975d3e1e6ce902e48aed8eecd5ce6ba8039e95723792de17621167`. Containing heading: **Scenario 7 — Safe Pre-Deployment and Post-Deployment Read-Only Smoke Checks & Rollback Trigger (R10-03)**.
Existing owner `.uai/test-plan.uai#visibility-aware-verification`, section digest `0828233e3e231dbe5f88c0382cfda9ea6e7fe0b5a804b8b4e72efb226b1bed30` (routing and readback, not proof all proposals accepted).
S7: read-only smoke design cannot authorize immediate automated production rollback or cache purge; proposed endpoint/headers need verified actual policy per representation. Missing public route or cache transient may be blocker, not license to mutate production.
Finding routes: R10-03.

## R10 — scenario: lines 274–279
Original `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md` revision `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`; exact LF-joined passage SHA-256 `477e5525e7c37c8bb9589fb0fcae544de0d8fde37eb5db130940bc51fc508283`. Containing heading: **Scenario 8 — Independent Receiving-Agent Acceptance, Healthy-Repeat Test, and Intentionally Deferred Change**.
Existing owner `.uai/test-plan.uai#independent-research-intake-acceptance`, section digest `4ca20b71f1697ce4264c2054a2094e234a6f4a82b207ce3573375b4b1129615e` (routing and readback, not proof all proposals accepted).
S8: two isolated sessions not necessarily independent agent/codebase, read-only Restore must not persist continuation automatically, healthy repeat compares bytes/mtime and actual acceptance. Deferred keyless and draft standards stay deferred; no external execution.
Finding routes: R10-16, R10-19, R10-20.

## R09 — target: lines 499–545
Original `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md` revision `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`; exact LF-joined passage SHA-256 `aa5159e5df1e4c2210998e161871ae39ac9e4e63b45be9004ab0859010a7d9e6`. Containing heading: **Minimal-Hop Discovery Entry Contract**.
Existing owner `.uai/public-surface.uai#routing-and-discovery`, section digest `d40aa015cb77d9e58e6cf77e8c28feaed02f040b24dc35ad9fb766f99ec9ed24` (routing and readback, not proof all proposals accepted).
Illustrative discovery manifest contains synthetic version/digest placeholders and a visual-element URL within the code fence, not ready-to-parse JSON. The exact original jumps directly to Scenario 5; no complete earlier scenario bodies or standalone milestone section are available. Preserve available design rows and do not fabricate missing prose.
Finding routes: R09-04, R09-10, R09-14.

## R10 — scenario: lines 204–232
Original `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md` revision `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`; exact LF-joined passage SHA-256 `d7725de33efde1eeeb288116e0cbfe9d5fb4c274be5f8ec54d1d25ca676721e2`. Containing heading: **Non-Normative Proposed Schema Excerpt: Layered uai.conformance.result.v1 Verdict Object**.
Existing owner `.uai/test-plan.uai#interoperability-integrity-and-validation-evidence`, section digest `44a691e4a6efda9da2d3ff927989c27dba4c358637e2db62789ecd141ae2764c` (routing and readback, not proof all proposals accepted).
S2 fragment: available sample is not a demonstrated schema-valid packet; it has illustrative field shapes, no established canonical digest, and proposed diagnostic outcomes. The actual validator previously rejects unsupported version at schema level. Variants 2B/2C described only in outcome prose, so exact input/positive controls are missing. Preserve as partial design, not executed conformance.
Finding routes: R10-04, R10-09.

## R08-F-03 — newly material observation
Original `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`, line 252, line SHA-256 `5cde7b3cb246b4f8cc736208bacb5db2e2cef7ef8c8165948cb2668124851a86`.
Actual 16 PHP local renders: single and repeated bracket keys rejected in all four locales; canonical single and ordered comma-delimited values accepted. Proposed no-JS native checkbox form cannot submit directly to closed public query parser; separate safe binding required.
Owner `.uai/test-plan.uai#persona-distribution-and-localized-entry-acceptance`, section digest `9692de9cb5d98353d5b0debd870ff4012b6074f54c27bc33b17ce4cf8794350c`; evidence `checks/selector-binding-probes-4.52.20.json`.

## R09-F-02 — newly material observation
Original `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md` revision `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`, line 545, line SHA-256 `3c872e36b24fd0cba03c84b8d3f8be02cf8996fcbe0db0f5341ada4a3d273e3a`.
Exact original jumps from illustrative discovery manifest closing fence at lines 541–543 to Scenario 5 at line 545; no standalone section 6 or complete scenario 1–4 bodies. Extended matrix and other mentions support scoped review only, not reconstruction of absent bodies. Require complete corrected author revision or explicit scoped owner disposition.
Owner `.uai/test-plan.uai#independent-research-intake-acceptance`, section digest `4ca20b71f1697ce4264c2054a2094e234a6f4a82b207ce3573375b4b1129615e`; evidence `checks/semantic-review-4.52.20.md`.

## R10-F-07 — newly material observation
Original `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md` revision `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`, line 234, line SHA-256 `ca9cd04e91ea358989aa3eb532a7053b2118c24e89c05e28e4f0d46ab00db680`.
Exact original jumps from proposed §5.2 schema and partial Scenario 2 example/outcome at line 232 to Scenario 4 at line 234; no standalone section 6 or complete Scenario 1 body, and no exact input bodies for variants 2B/2C. Scenario 3 catalog exists at lines 281–304 and was reviewed earlier. Require corrected author revision or explicit scoped owner disposition, not fabricated missing prose.
Owner `.uai/test-plan.uai#independent-research-intake-acceptance`, section digest `4ca20b71f1697ce4264c2054a2094e234a6f4a82b207ce3573375b4b1129615e`; evidence `checks/semantic-review-4.52.20.md`.

## Scope and residual review
The 74 scenario passages include 64 from R01–R08, four available R09 bodies, and six R10 passages including partial S2 (S3 was reviewed in 4.52.17). Missing R09 S1–S4 bodies and R10 S1/partial S2, and missing standalone section 6 text in those two originals, are source-completeness blockers. Matrix/other mentions remain usable only at scope. Compound citations, remaining report sections and rights not closed. No new runtime or review-tool milestone; the only new accepted local rule is the native-form binding acceptance clarification. All ten exact originals remain active.
