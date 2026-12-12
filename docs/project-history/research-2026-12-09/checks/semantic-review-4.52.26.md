# Scoped localization evidence and compound-source reconciliation — 4.52.26

Parent 4.52.25 selected over the stale 4.52.13 prompt. No runtime source changes this pass. Ten exact originals remain protected. This receipt integrates new 4.52.25 evidence and four actual native PHP Builder renders, plus a derived edge analysis of the prior 872 captured route records; not a repeat of full route probes. Full review, rights, upstream, browser/AT, CI and production holds remain.

## Primary compound citations (R06)

- **S06-20** — original line 648, revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`, line SHA-256 `1765d2f22afcffeaa489fc31fb59c1aebaa6f8253580242cb6c6ae72f4e599c2`. LoC format registry FDD000354 (https://www.loc.gov/preservation/digital/formats/fdd/fdd000354.shtml), Format Description Properties, Identification and Description, Local use and Sustainability factors. Last significant update 2020-05-28; ZIP_PK is a family with variants and header/central-directory metadata. LoC describes use for transmission and discarding its wrappers in its workflows; not UAIX policy or evidence for APPNOTE 6.3.10. Previously established preliminary 6.3.11 distinction remains.
- **S06-21** — original line 649, revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`, line SHA-256 `9ee9485498d0ac73db9e5c554b93c5b0715268d10310cfe3f0c9d3a156325bf5`. NVD exact URL returned no readable body; new accessible published advisory GHSA-4ph2-f6pf-79wv at https://github.com/advisories/ghsa-4ph2-f6pf-79wv identifies PraisonAI template extraction, affected <=4.5.112 and patched 4.5.113, published April 5, 2026; CWE-22/23. This corroborates third-party containment risk, not UAIX dependency, vulnerability, exploit reproduction or all secondary claims. CVE search record snippet used inconsistent patched version; use explicit advisory package version, do not infer NVD text verified.
- **S06-22** — original line 650, revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`, line SHA-256 `223ff68560a764d9e83afdb29d63690c85ce0f5c00d65047a8ea1c10b027a9bd`. https://reproducible-builds.org/docs/archives/ (file ordering, permissions, Zip files) and https://reproducible-builds.org/docs/env-variations/ (Archive Metadata, Build Timestamp, File Encoding) qualify archive repeatability beyond timestamps. ZIP extra metadata and locale-independent order matter. Author manuscript https://arxiv.org/abs/2104.06020 (Lamb and Zacchiroli, April 13 2021; cited journal IEEE Software 39(2), 62–70, 2022) Definition 1 and Reproducibility in the Small distinguish reproducible independent builds from repeating one fixed producer; author manuscript checked, not exact final typeset journal bytes. Prior 4.52.24 synthetic-state native ZIP equality is insufficient for root or upstream reproducibility.

## Individual finding updates

### R01-15 — accepted direction → accepted direction
Source `agent-file-handoff/Improvement/UAIX Memory Lifecycle Architecture Research(1).md` line 863; revision `319e60045f4e2fdd6b2e174fde3dfc73092cecd0744f5ded572504a22530489a`; line SHA-256 `e527638f80bc890177262acdaab18081d1b848765b987b61c32e8206d26c1867`.
Current 4.52.25 evidence includes 56 local query render comparisons (14 per locale) and 24 exact resolver response comparisons (six operations per locale); public contract bytes unchanged. These are distinct from the proposed same-revision CI corpus, hydrated JS and native MCP transport. **Residual:** Full browser/MCP transport, CI and origin parity remain unrun.
Owner `.uai/test-plan.uai#localized-public-surface-acceptance`, section digest `fc35b4820746808a4b0a1ab6f31ce41059d4e7f3e8452c3be9464fe04f096b02`, exact supporting text: `Compare every ID before testing its display text.`.

### R03-08 — accepted direction → accepted direction
Source `agent-file-handoff/Improvement/UAIX Security and Visibility Architecture(1).md` line 609; revision `1ffbee1eb4b5f65f895ab9ebc56b7f9ccb85425ca353d7fe24b855760d323a36`; line SHA-256 `d02a9335c9f12610204372dda7b01f2c5ddcc977cfb8d44a686945230527accc`.
S06-21 compound reference now includes published PraisonAI advisory GHSA-4ph2-f6pf-79wv / CVE-2026-39307. It corroborates containment risk for that third-party product and version; it neither proves UAIX dependency or vulnerability nor extends existing structural preflight to nested content. **Residual:** Keep structural and content/authorization gates distinct; no nested-content acceptance.
Owner `.uai/constraints.uai#private-archive-handoff`, section digest `5a120f9e8697abd8e03611724d7dcdff728d5069226925ea9ac002fe407a59d6`, exact supporting text: `permission-only ZIP modes are not special files.`.

### R06-01 — accepted direction → accepted direction
Source `agent-file-handoff/Improvement/UAIX Handoff and Memory Migration.md` line 674; revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`; line SHA-256 `4f09b159fb6370cc902831ab84041a80243cb45ec9b9e6ada1359df010a435be`.
New LoC FDD000354 and published PraisonAI advisory support distinguishing container metadata, transfer and contained-file acceptance; no actual new UAIX vulnerability or comprehensive safe extraction claim. Existing local preflight remains unchanged. **Residual:** No nested-content or independent recipient acceptance; trusted preflight remains bounded.
Owner `.uai/constraints.uai#private-archive-handoff`, section digest `5a120f9e8697abd8e03611724d7dcdff728d5069226925ea9ac002fe407a59d6`, exact supporting text: `permission-only ZIP modes are not special files.`.

### R06-10 — proposed → proposed
Source `agent-file-handoff/Improvement/UAIX Handoff and Memory Migration.md` line 683; revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`; line SHA-256 `681a25bb9e7c94bdc91e46d3e8f5b1fe28a94d10cfb7427a5f98b01664f41e92`.
Reproducible-builds archive and environment guidance plus Lamb/Zacchiroli arXiv author manuscript Definition 1 and Reproducibility in the Small support pinning build inputs/toolchain and controlling nondeterminism; ZIP extra fields and timestamps also matter. Prior fixed-state native repeat is not an independent root rebuild. **Residual:** Root reproducibility proposal remains unratified; approved toolchain/build scope and independent repeat required. Do not rebuild healthy handoff.
Owner `.uai/decisions.uai#single-archive-delivery`, section digest `d9e3008725f9d88dd23dda4fd9f1f2b65c9c8377f9f3b8194307745cac8ebde4`, exact supporting text: `Prefer a byte-identical retry`.

### R06-F-09 — accepted direction → accepted direction
Source `agent-file-handoff/Improvement/UAIX Handoff and Memory Migration.md` line 648; revision `a1ad8a801efccb9da81c8cfa6021e3450334b1b79dc6bd631c24a1a3b6dab352`; line SHA-256 `1765d2f22afcffeaa489fc31fb59c1aebaa6f8253580242cb6c6ae72f4e599c2`.
LoC FDD000354 last significant update 2020-05-28 describes ZIP_PK as a format family with variants, not the exact 2022 APPNOTE revision. Its described LC transfer workflows discard ZIP wrappers after extraction, which is not UAIX retention authority. Preserve preliminary 6.3.11 distinction. **Residual:** Exact cited 6.3.10 bytes remain unavailable; no historical spec substitution.
Owner `.uai/matm-artifacts.uai#exact-preimages-and-transfer-bindings`, section digest `fbea52d134688159df333cc849758165f42f68db6b118fffdf08d47a6f3d8304`, exact supporting text: `Record algorithm, representation, size and trusted expected digest.`.

### R08-03 — blocked → accepted direction
Source `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` line 512; revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; line SHA-256 `90b519f35cbcc2acf2272340628dc6eeca33b7a65871fa9501a79890fb4af9bd`.
4.52.25 locally translated all 42 canonical project and 36 canonical role display labels, groups, all six operation labels/descriptions and visible controls; current four PHP readbacks match machine option ID sets. Prior equal-label counts now superseded at local scope, not report-time/public history. **Residual:** Coordinated upstream generation, complete content/dynamic localization, native-language review and hydrated controls/AT remain pending.
Owner `.uai/public-surface.uai#current-localization-candidate`, section digest `82539a99d3f29d6025999dc82e420326dfd4978538091ec388f0b95239aa5407`, exact supporting text: `Derived analysis of the retained 872-route receipt`.

### R08-F-01 — accepted direction → accepted direction
Source `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` line 57; revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; line SHA-256 `3cd8b5d1b34cf761f29684e4af227cd1d196b504bcde1aea40638fd91f178eb4`.
Prior English-equality observation superseded at the current local candidate scope: 44 project options including discovery/custom and 37 nonempty role options including custom; zh 0/44 project and 0/37 role equality, fr 4/44 and 0/37, es 1/44 and 2/37. Same-word translations are not necessarily fallback. All six operation texts differ in each non-English locale. **Residual:** Native-language, dynamic, browser/AT and origin verification still needed; do not infer complete translation from text inequality.
Owner `.uai/public-surface.uai#current-localization-candidate`, section digest `82539a99d3f29d6025999dc82e420326dfd4978538091ec388f0b95239aa5407`, exact supporting text: `Derived analysis of the retained 872-route receipt`.

### R08-17 — accepted direction → accepted direction
Source `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` line 526; revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; line SHA-256 `7bc2f4842d0d88f154bce0c3fcdc23f052c29054785bcc84e7b83a8510616612`.
4.52.25 tested Builder and Wizard role projections: all 36 canonical role IDs and role metadata unchanged apart from display label, projectRoleIds unchanged; current four readbacks preserve the role option sets. Existing companion mapping retained. **Residual:** Actual hydrated filtering and shared-role association behavior remain open; no new schema or grant.
Owner `.uai/test-plan.uai#localized-public-surface-acceptance`, section digest `fc35b4820746808a4b0a1ab6f31ce41059d4e7f3e8452c3be9464fe04f096b02`, exact supporting text: `Compare every ID before testing its display text.`.

### R08-19 — accepted direction → accepted direction
Source `agent-file-handoff/Improvement/UAIX Usability and Accessibility Audit(1).md` line 528; revision `da4d25223933b0cc0b36d80f8d0a4feaef79e407699d7da4b2e34728f8177ebf`; line SHA-256 `b57cf75be86003e5425300fd12284ab0a50a990ed9c12362653c91c8d2690a67`.
4.52.25 introduced reusable local route and localization regression suite (234 checks, 872 native renders); new exact Builder readback and indexable alternate analysis supplement the suite. No independent CI, axe, reflow or performance result. **Residual:** Obtain upstream CI and browser/AT/native-language coverage before release acceptance; preserve draft-only UI.
Owner `.uai/test-plan.uai#localized-public-surface-acceptance`, section digest `fc35b4820746808a4b0a1ab6f31ce41059d4e7f3e8452c3be9464fe04f096b02`, exact supporting text: `Compare every ID before testing its display text.`.

### R09-06 — blocked → accepted direction
Source `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md` line 762; revision `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`; line SHA-256 `098e83683cdd3f5a460625d8842f0875b6e11c7501e652c447dcecc330ac77d2`.
Actual 4.52.25 coordinated local layout repair normalizes all 872 captured select and noscript switcher paths to canonical slash form; 56 query cases verify public query preservation and unsupported/private key exclusion for tested no-JS links. No HTTP redirect test or hydrated fragment/query behavior. **Residual:** Alias HTTP redirects, hydrated switcher and origin parity remain unverified; coherent upstream source generation required.
Owner `.uai/public-surface.uai#current-localization-candidate`, section digest `82539a99d3f29d6025999dc82e420326dfd4978538091ec388f0b95239aa5407`, exact supporting text: `Derived analysis of the retained 872-route receipt`.

### R09-09 — accepted direction → accepted direction
Source `agent-file-handoff/Improvement/UAIX AI-Ready Web Audit(1).md` line 765; revision `6ec0dec170a1d9f844a16c84109f15eb344316450ea04fb722e2f9ee6951bc99`; line SHA-256 `b338273ab5d7ceedcdaab00ce81c624a0e16bcc8d70b5b0b79232f73903bde7a`.
Derived readback of 872 captured pages: 669 indexable, 203 noindex including 200 availability notices, 3,074 indexable non-x-default alternate edges including self-links all reciprocal; zero point to noindex; x-default targets English. No full sitemap or translated-from-version metadata review. **Residual:** Actual sitemap/origin/native-language and freshness metadata remain open. Do not clear notices.
Owner `.uai/public-surface.uai#current-localization-candidate`, section digest `82539a99d3f29d6025999dc82e420326dfd4978538091ec388f0b95239aa5407`, exact supporting text: `Derived analysis of the retained 872-route receipt`.

### R10-18 — proposed → proposed
Source `agent-file-handoff/Improvement/UAIX Conformance and Governance Strategy(1).md` line 410; revision `1b0dc503a708a3fd5df42aa21a714f883a174e2ed8cebfb26ef7ebf83d911a6d`; line SHA-256 `af1568c93557241a95f34b17bd1ea2e4f5d7629159fc2f039e0aea34fef426ee`.
Author manuscript Definition 1 and reproducible-builds archive/environment guidance distinguish pinned inputs and independent build reproducibility from fixed-state repeated native ZIP creation. Prior 4.52.24 repeat is scoped, root build remains untested. **Residual:** Approved root toolchain, controlled variation and independent rebuild remain prerequisites. No new build harness or attestation.
Owner `.uai/decisions.uai#single-archive-delivery`, section digest `d9e3008725f9d88dd23dda4fd9f1f2b65c9c8377f9f3b8194307745cac8ebde4`, exact supporting text: `Prefer a byte-identical retry`.

