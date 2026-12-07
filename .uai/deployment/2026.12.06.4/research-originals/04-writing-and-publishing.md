# **Agent 04 Report — Writing, Books, Publishing, and Translation Profiles**

This report delivers the complete **Agent 04 (AGENT-04-REPORT.md)** writing and publishing specification, the **AGENT-04-INTEGRATION.json** integration contract, provisional domain module definitions for all seven writing/publishing types (book, publishing, fiction, article, documentation, journalism, translation), editorial memory schemas, print and EPUB quality assurance rules, guided walkthroughs, and synthetic verification results. Because the private native PHP deployment baseline (UAIX.org-v2026.12.06.3-root-deployment-PRIVATE.zip) and editable source repository are absent from the execution environment—workspace inspection confirmed an empty /home/bard directory1—no existing pilot files were modified directly.  
Accordingly, the overall status of this return package is **proposal** (prototype for deterministic print/EPUB/editorial QA logic; **blocked** for live repository patching). All UAIX architectural contracts in this deliverable are grounded directly in public canonical UAIX.org documentation2, print and ebook specifications derive from W3C EPUB 3.3, Amazon KDP, and IngramSpark standards7, and all eight synthetic editorial QA fixtures were verified deterministically in Python1. Live browser interaction, PHP wizard rendering, EPUBCheck CLI execution, and retailer ingestion remain explicitly marked **not verifiable here**.

## **1\. Baseline Inspection, Modified-File Inventory, and Current Defects**

Environment inspection confirmed that /home/bard contains no source checkout, deployment archive, or .uai/ directory1. As a result, exact commit hashes and file contents for assets/project-types/project-types.json, project-profile.js, registry.js, native-interface.js, profile.css, assets/js/ai-memory-setup-url-builder.js, ai-memory-wizard\*.js, .uaix-runtime/data/wizard/, .uaix-runtime/data/api/prebuilt/, uaix-project-types.html, uaix-release.json, and .uai/startup-packet.uai could not be inspected or hashed locally.

| Surface or Artifact | Inspection Status | Verified Baseline Facts | Identified Gap or Blocker |
| :---- | :---- | :---- | :---- |
| Native PHP deployment ZIP (UAIX.org-v2026.12.06.3-root-deployment-PRIVATE.zip) | Missing in /home/bard1 | Pilot native PHP deployment; UAI-1 v1.0 unchanged5 | **Blocker:** Cannot inspect PHP/JS diffs or compute file SHA-256 hashes |
| Pilot registry (assets/project-types/project-types.json) | Missing in /home/bard1 | Public contract defines 7 writing/publishing IDs within the 43-ID pilot set | **Blocker:** Exact local JSON field keys unverified; modules aligned to public option contracts6 |
| Setup URL Builder (/en-us/tools/ai-memory-setup-url-builder/) | Verified via public record6 | Supports Create/Update intent (excluded from URL), explicit loops=0, script\[data-ai-digest\], and long-term memory options6 | **Defect:** Create prompt assumes a software codebase ("infer the actual tech stack")6 |
| .uai File Taxonomy (/en-us/ai-memory/uai-files/) | Verified via public record3 | 8 universal required files; conditional developer files (coding-standards.uai, stack.uai, architecture.uai); .uai/style.uai for design/editorial style3 | **Defect:** Lacks typed separation for external manuscript manifests, story bibles, citations, and bilingual glossaries3 |
| .uaix Package Format (/en-us/ai-memory/uaix-package-format/) | Verified via public record4 | Draft v0.1 closed required file sets, .uai/manifest.uaix.json files inventory, and Totem/Taboo/Talisman immutability4 | **Constraint:** Undeclared files fail package lint; new .uai records require schema approval4 |
| Public Get Started (/en-us/get-started/) | Verified via public record10 | Public docs still display /wp-json/uaix/v1/... sample routes and a "WordPress Publication Track"10 | **Legacy Inventory:** Public documentation retains retired /wp-json/ route examples alongside the native PHP pilot |

### **Implemented vs. Proposed Changes and File Inventory**

Because editable repository files are absent, **zero shared repository files were modified** (changed\_paths: \[\]). All Agent 04 artifacts reside as proposed domain deliverables under an isolated namespace (proposals/agent-04/): AGENT-04-REPORT.md (this specification), AGENT-04-INTEGRATION.json (integration contract), domain-modules.writing-publishing.v0.1.json (provisional module schemas), and fixtures/eviulon-and-editorial-qa-fixtures.json (the eight deterministic QA test fixtures). Changes required in shared registry, JavaScript prompt builders, or wizard HTML/JSON generators are logged strictly as integration\_requests for the integration owner.

### **Structural Defects in the Current Baseline**

Comparing public UAIX AI Memory and Setup URL Builder behavior against author, editor, translator, and publisher workflows exposes four concrete defects. First, the Setup URL Builder's Create prompt template instructs receiving agents to *"inspect the codebase deeply, infer the actual tech stack, populate architecture and coding standards from repository evidence"*6. On a prose-only project (?project=book\&code=no), this contradicts .uai/coding-standards.uai itself, which defines a no-op trigger against applying code rules to no-code packages before code-like artifacts are declared or detected3. Second, .uai/style.uai currently bears visual design, UI conventions, brand rules, and editorial voice in one file3, leaving no typed record for authoritative manuscript paths, edition locks, story bibles, or translation termbases. Third, current memory files do not enforce explicit state separation between active drafts, print/EPUB proof candidates, and verified publication-ready packages, creating risk of conflating prose with cover artwork or unverified PDFs. Fourth, publishing pipelines that rely on build scripts (such as Pandoc or EPUB packers) lack a conditional code boundary that governs automation scripts without misclassifying the underlying prose as software.

## **2\. Registry Review, Design Decisions, and Seven Domain Modules**

### **2.1 Review of Existing Types and Missing Subtype Decisions**

The seven pilot IDs (book, publishing, fiction, article, documentation, journalism, translation) span long-form volumes, production, narrative craft, essays, structured reference docs, reporting, and cross-lingual rendering. Five common specialties—**nonfiction** (scholarly, philosophical, historical monographs), **poetry**, **scriptwriting**, **technical writing**, and **editing**—are not named as top-level IDs.  
Rather than unilaterally adding five new top-level IDs (which would break closed-set parity and risk client/URL fragmentation), the recommended design preserves all 43 stable IDs and models missing subtypes via **subprofile options** (genre\_mode, format\_mode, doc\_mode, editorial\_role) and **type combinations**. The alternative—minting new top-level IDs immediately—was rejected because nonfiction, technical writing, and editing share core artifact lifecycles with book, article, documentation, and publishing.

| Missing Subtype | Design Decision | Canonical Primary \+ Combination Mapping | Rationale |
| :---- | :---- | :---- | :---- |
| Nonfiction (philosophical, historical, essay) | **Subprofile option** (genre\_mode=nonfiction) | book or article \+ research, philosophy, or history | Activates citation and evidence verification without duplicating book |
| Technical writing | **Alias / subprofile** (doc\_mode=technical) | documentation (optionally \+ software or engineering) | documentation already covers versioned instructional and reference writing |
| Editing (developmental, line, copy, proof) | **Role & workflow phase option** (editorial\_role=editor) | Any of the 7 writing IDs \+ publishing | Editing is a collaborative role governed by .uai/owners.uai and .uai/decisions.uai3 |
| Poetry | **Subprofile option** (format\_mode=poetry) | book or fiction (code=no) | Requires strict line-break and stanza-wrap QA in EPUB/print without altering top-level taxonomy |
| Scriptwriting (screen, stage, audio) | **Subprofile now; candidate future ID** (format\_mode=scriptwriting) | fiction \+ film, video, or audio | Specialized script syntax (scene headings, cue sheets) differs from prose, but fiction \+ media IDs covers the pilot safely |

### **2.2 Complete Domain Module Specifications**

Every module below maintains UAIX's shared design invariants: project purpose is decoupled from code scope (code=no by default; code=conditional only when build scripts exist), unresolved fields use UAIX's explicit unknown semantics (explicit\_unknown or explicit\_unknown\_pending\_source\_review)6 instead of guessing authorial voice, beliefs, platform, or publication venue, and full manuscripts remain external to compact .uai memory2.

#### **Module 1: book — Long-Form Volume and Series Authoring**

**Label, Audience, and Fit:** **Book** supports single-volume or multi-volume manuscript planning, drafting, structural revision, and edition continuity for novelists, philosophers, historians, biographers, monograph authors, and series editors. Choose book whenever a work spans multiple chapters, parts, or volumes requiring persistent structural outlines and revision-scope locks.  
**Workflow Phases and Setup Questions:** Work progresses through five phases: (1) Concept & Outline, (2) Source & Continuity Setup, (3) Chapter Drafting, (4) Structural & Line Revision, and (5) Edition Freeze & Handoff. Setup asks work\_scope (required: single volume, series, revised edition, or explicit\_unknown), authoritative\_manuscript\_path (required: external path \+ hash, or explicit\_unknown\_pending\_source\_review for a blank book), rights\_and\_ownership (required: author-owned, co-authored, estate, publisher-commissioned, or explicit\_private / explicit\_unknown), genre\_subprofile (optional: fiction, philosophical nonfiction, history, poetry, anthology), and build\_automation\_present (required: no by default; yes sets code=conditional).  
**Authority, Continuity, Verification, and Combinations:** External manuscript files (.md, .docx, .tex, .scriv) hold sole prose authority; .uai/style.uai and .uai/context.uai hold house style, volume/edition IDs, chapter lock states, and rights holders (.uai/owners.uai)3. Desired outputs include outlines, continuity audits, revision plans, and frozen manuscript exports. Verification checks that all external pointers resolve, locked chapters retain unchanged hashes across revision passes, and unreviewed facts are not promoted into .uai/memory.uai3. book combines cleanly with fiction, philosophy, research, history, publishing, and translation.  
**Public Landing Copy & CTA:** *"Write a single volume or a twelve-book library without losing your outline, voice, or revision history. UAIX keeps your manuscript authoritative, your style rules intact, and your AI collaborator focused on prose—not software."* **CTA:** Start a Book Workspace (?project=book\&code=no)  
**Agent Prompt Fragment:** *"Treat external manuscript files as the sole prose authority. Do not invent plot, arguments, citations, or authorial voice preferences absent from .uai/style.uai or .uai/context.uai. Confirm exact chapter scope before proposing edits, preserve locked chapters byte-for-byte, and treat code=no as prose-only unless build scripts are explicitly inspected."*  
**Create / Update / Handoff Examples:** Under *Create*, a blank *Book I* workspace marks authoritative\_manuscript\_path as explicit\_unknown\_pending\_source\_review and initializes .uai/style.uai with unresolved voice fields set to explicit\_unknown6. Under *Update*, an agent reads the existing *Book XII* outline and .uai/decisions.uai, verifies hashes on Chapters 1–8, and adds structural notes for Chapter 9 without altering locked prose. Under *Handoff*, the package transfers .uai/startup-packet.uai, .uai/receiver-brief.uai, .uai/style.uai, and file hashes to a developmental editor with write scope restricted to editorial notes3.

#### **Module 2: publishing — Print and Ebook Production, Metadata, and Release QA**

**Label, Audience, and Fit:** **Publishing** governs typesetting, cover/spine production, edition metadata, print/EPUB QA, and release packaging for independent authors, small presses, production editors, book designers, and literary estates. Choose publishing when preparing finished or near-finished manuscripts for physical print, EPUB, or distributor ingestion.  
**Workflow Phases and Setup Questions:** Workflow follows five phases: (1) Edition & Retailer Spec Selection, (2) Interior Typesetting, (3) Cover & Spine Geometry, (4) Pre-Flight & EPUB/PDF Validation, and (5) Proof Approval & Release Archival. Setup asks target\_formats (required: paperback, hardcover, reflowable EPUB 3.3, fixed-layout EPUB, or explicit\_unknown), target\_retailer\_specs (required: explicit distributor spec profiles such as KDP, IngramSpark, or W3C EPUB 3.3 rather than global defaults8), isbn\_and\_imprint\_map (required for release; explicit\_unknown during planning), and export\_scripts\_present (required: no for GUI layout tools; yes activates code=conditional).  
**Authority, Continuity, Verification, and Combinations:** The frozen editorial manuscript is read-only text authority; layout files, print interior PDFs, wrap covers, .epub packages, and ONIX/retailer metadata sheets hold production roles. Continuity tracks edition IDs, ISBN-to-format mappings, trim size, paper thickness factor, bleed flags, font licenses, cover clearances, and proof sign-off owners. Verification checks cover-to-spine geometry, margin/bleed compliance against the selected retailer spec, EPUBCheck conformance against W3C EPUB 3.311, text-hash parity with the frozen manuscript, and explicit proof approval (never implying retailer acceptance without evidence). Combines with book, fiction, translation, and documentation.  
**Public Landing Copy & CTA:** *"Turn a finished manuscript into verified print PDFs, valid EPUB 3.3 editions, and consistent series metadata. UAIX tracks trim sizes, spine math, font rights, and proof approvals without mixing layout work into your prose."* **CTA:** Set Up a Publishing Edition (?project=publishing\&code=no)  
**Agent Prompt Fragment:** *"Keep frozen manuscript prose strictly separate from layout, cover, and metadata artifacts. Select all trim, margin, bleed, and spine thresholds from the declared edition/retailer specification rather than hardcoded limits. Never claim EPUBCheck compliance or retailer acceptance without verified tool output and human proof approval."*  
**Create / Update / Handoff Examples:** Under *Create*, a KDP 6 x 9 in cream-paper paperback edition (420 pages) records KDP's 0.0025 in/page cream factor (1.05 in spine) and 0.625 in gutter floor1. Under *Update*, adding 12 index pages triggers a cover spine recalculation to 1.08 in in .uai/constraints.uai without touching manuscript text. Under *Handoff*, an interior PDF failing bottom footer clearance is handed to a typesetter strictly to adjust page margins while preserving exact prose hashes1.

#### **Module 3: fiction — Narrative Continuity, Story Bible, and Creative Drafting**

**Label, Audience, and Fit:** **Fiction** manages narrative world-building, character and timeline continuity, POV/tense discipline, and draft progression for novelists, short-story authors, serial writers, and dramatists. Choose fiction whenever story canon must remain consistent across scenes, chapters, or installments.  
**Workflow Phases and Setup Questions:** Phases run (1) Premise & Story Bible, (2) Scene/Beat Structuring, (3) Drafting, (4) Continuity & Voice Audit, and (5) Beta/Editorial Revision. Setup asks narrative\_format (required: novel, novella, short story collection, serial, poetry, or scriptwriting), pov\_and\_tense (optional, explicit\_unknown permitted), story\_bible\_location (required: pointer to canon ledger or explicit\_unknown\_pending\_source\_review6), and canon\_vs\_retcon\_policy (required: flag contradictions vs. update canon deliberately).  
**Authority, Continuity, Verification, and Combinations:** Draft scenes are prose authority and the story bible is canon authority; desired outputs include scene outlines, canon ledgers, and contradiction reports. Continuity fields cover character traits, chronology, world rules, POV/tense rules, unresolved arcs, and co-author/adaptation rights. Verification flags contradictions between new drafts and locked canon (e.g., conflicting character attributes across chapters1) and keeps AI rewrites strictly labeled as proposals. Combines with book, article, translation, and publishing; stays code=no unless interactive-fiction tooling is declared.  
**Public Landing Copy & CTA:** *"Keep track of every character, timeline, and world rule without letting AI flatten your voice. UAIX organizes your story bible and draft status while leaving every creative choice in your hands."* **CTA:** Start a Fiction Project (?project=fiction\&code=no)  
**Agent Prompt Fragment:** *"Preserve the author's recorded voice, POV, and stylistic choices in .uai/style.uai. Cross-check proposed scenes against the story bible for timeline, character, and world-rule consistency, report conflicts explicitly, and never invent canon or overwrite author-locked prose unasked."*  
**Create / Update / Handoff Examples:** Under *Create*, a new novel sets POV/tense to explicit\_unknown until Chapter 1 is drafted and creates an empty story bible. Under *Update*, scanning Chapters 1–11 flags that a character's eye color changed from brown in Chapter 3 to green in Chapter 111. Under *Handoff*, Chapters 1–15 and the story bible transfer to a line editor instructed to note voice drift without altering plot canon.

#### **Module 4: article — Essays, Analytical Briefs, and Evidence-Bound Prose**

**Label, Audience, and Fit:** **Article** supports essays, whitepapers, scholarly papers, and long-form articles requiring transparent argument structure and verifiable attribution for essayists, researchers, columnists, and subject-matter experts. Choose article for standalone or serialized prose centered on an argument, analysis, or critique.  
**Workflow Phases and Setup Questions:** Phases cover (1) Thesis & Audience, (2) Source Gathering & Citation Mapping, (3) Drafting, (4) Fact & Attribution Audit, and (5) Copyedit & Submission Prep. Setup asks thesis\_and\_scope (required, or explicit\_unknown while exploring), citation\_standard (required: Chicago, APA, MLA, inline links, or reviewed\_absent for un-cited personal essays6), target\_venue\_or\_length (optional, explicit\_unknown if unplaced), and claim\_verification\_mode (required: strict source binding for factual claims).  
**Authority, Continuity, Verification, and Combinations:** Primary source records hold evidentiary authority and draft prose holds compositional authority; outputs include source logs, claim-audit tables, and clean submission copy. Continuity tracks claim IDs, DOIs/URLs/archive refs, verbatim quote verification status, syndication rights, and conflict-of-interest disclosures. Verification blocks release on unsupported factual claims or unverified quotes1. Combines with research, philosophy, history, journalism, and translation (code=no by default).  
**Public Landing Copy & CTA:** *"Draft essays, briefs, and papers where every claim traces back to a real source. UAIX separates your outline, evidence log, and finished prose so nothing gets misquoted or fabricated."* **CTA:** Start an Article Workspace (?project=article\&code=no)  
**Agent Prompt Fragment:** *"Never fabricate citations, statistics, quotes, or attributions. Map every factual claim to a verified primary source pointer or mark it explicitly as UNVERIFIED. Do not assume a publication venue or ideological stance unless documented in .uai/context.uai."*  
**Create / Update / Handoff Examples:** Under *Create*, a philosophical essay workspace sets Chicago Notes-Bibliography style and opens an empty claim-to-source ledger. Under *Update*, auditing a 3,500-word draft halts release readiness on Quote \#4 because no verified source pointer is attached1. Under *Handoff*, verified copy and the source ledger go to a copyeditor with .uai/constraints.uai prohibiting edits inside verbatim quotations.

#### **Module 5: documentation — Manuals, SOPs, and Version-Synchronized Guides**

**Label, Audience, and Fit:** **Documentation** delivers accurate manuals, user guides, standard operating procedures (SOPs), and technical references synchronized with real products, policies, or specifications for technical writers, operations leads, educators, and standards authors. Choose documentation when prose accuracy depends on verifying instructions against an external system or rulebook.  
**Workflow Phases and Setup Questions:** Phases comprise (1) Information Architecture, (2) Subject-Matter Inspection, (3) Drafting & Examples, (4) Accuracy & Link Verification, and (5) Version Sync. Setup asks documented\_subject\_authority (required: path/version of the documented product, policy, or standard), audience\_level (required: end-user, operator, implementer, or explicit\_unknown), code\_or\_sample\_scope (required: no for non-technical SOPs; conditional if doc generators or runnable code snippets exist), and version\_pinning (required: target version tag).  
**Authority, Continuity, Verification, and Combinations:** The documented system/policy holds factual authority while documentation files hold instructional authority; outputs include structured Markdown/HTML/EPUB/PDF guides and parity audits. Continuity tracks terminology glossaries, UI/API label inventories, version tags, deprecation notices, and documentation licenses. Verification ensures internal paths, relative links, and anchors resolve6, documented steps match the inspected subject version, and code examples are tested only if code=conditional (marked not\_tested\_in\_prose\_only\_scope when code=no). Combines with software, engineering, publishing, and translation.  
**Public Landing Copy & CTA:** *"Keep guides, manuals, and standards documentation synchronized with what actually exists. UAIX tracks version boundaries, terminology glossaries, and accuracy checks without turning non-technical manuals into software projects."* **CTA:** Start a Documentation Project (?project=documentation\&code=no)  
**Agent Prompt Fragment:** *"Verify every documented path, label, command, or policy rule against the authoritative subject source; record uninspected items as explicit\_unknown rather than guessing. Enforce the shared terminology glossary and apply coding-standards.uai strictly to executable snippets or doc-build scripts."*  
**Create / Update / Handoff Examples:** Under *Create*, an organizational SOP manual (code=no) links .uai/world-context.uai to the operational handbook and creates a terminology glossary. Under *Update*, syncing a manual from v3.1 to v3.2 flags changed CLI flags and logs stale screenshots in .uai/open-questions.uai. Under *Handoff*, verified English docs and locked glossary terms pass to a translation agent for fr-FR and es-ES localization.

#### **Module 6: journalism — Source-Protected Reporting and Fact-Checked Copy**

**Label, Audience, and Fit:** **Journalism** enforces fact-checked reporting, interview attribution discipline, source protection, and correction trails for reporters, investigative journalists, documentary researchers, and newsroom editors. Choose journalism whenever reporting involves interviews, confidential sources, embargoes, or pre-publication legal/fact review.  
**Workflow Phases and Setup Questions:** Phases move through (1) Pitch & Assignment, (2) Reporting & Source Logging, (3) Drafting, (4) Line-by-Line Fact-Check & Consent Review, and (5) Publication & Correction Log. Setup asks confidential\_source\_boundary (required: confirms whether protected sources exist; if yes, raw identities MUST stay outside portable .uaix bundles2), interview\_consent\_status (required: on-the-record, background, off-the-record, or explicit\_unknown\_pending\_source\_review6), embargo\_or\_right\_of\_reply (optional), and fact\_check\_protocol (required).  
**Authority, Continuity, Verification, and Combinations:** Private encrypted interview records stay outside portable bundles; corroborating public-document pointers and verified copy populate the workspace. Continuity tracks anonymized source alias IDs (never protected PII), per-quote attribution tiers, external consent record pointers, defamation/privacy risk notes (.uai/risk-register.uai3), and syndication rights. Verification checks that every factual claim is corroborated, every named quote holds documented on-the-record consent, and zero confidential source PII or off-the-record material leaks into portable .uaix exports2. Combines with article, podcast, video, research, and translation (code=no, or code=conditional only for data-analysis scripts).  
**Public Landing Copy & CTA:** *"Report, draft, and fact-check without exposing confidential sources or mixing unverified notes into finished copy. UAIX enforces attribution boundaries, consent tracking, and clean editorial handoffs."* **CTA:** Start a Journalism Workspace (?project=journalism\&code=no)  
**Agent Prompt Fragment:** *"Enforce strict source protection: never copy confidential source identities, raw interview audio/transcripts, or off-the-record notes into portable .uai exports. Verify attribution consent and primary-document corroboration for every quote and claim, and block publication readiness if any fact-check or consent item is unresolved."*  
**Create / Update / Handoff Examples:** Under *Create*, an investigative workspace sets .uai/constraints.uai to prohibit confidential PII in .uai/ files and links an external vault reference. Under *Update*, corroborated public filings are attached to a feature while Quote \#2 is blocked because consent remains off\_the\_record. Under *Handoff*, a sanitized copyediting packet containing only on-the-record attributions and public links transfers to an editor (code=no).

#### **Module 7: translation — Edition-Pinned, Glossary-Governed Localization**

**Label, Audience, and Fit:** **Translation** governs cross-language rendering of books, essays, manuals, and creative works with source-edition pinning, bilingual glossary consistency, and register fidelity for literary translators, technical localizers, bilingual editors, and international publishers. Choose translation whenever producing a target-language edition tied to a specific source-language work.  
**Workflow Phases and Setup Questions:** Phases cover (1) Source Edition Lock, (2) Bilingual Glossary & Style Setup, (3) Segment/Chapter Translation, (4) Bilingual Fidelity & Register Audit, and (5) Target Proofing & Attribution Alignment. Setup asks source\_and\_target\_locales (required: BCP-47 tags such as en-US \-\> fr-FR, es-ES, zh-CN), authoritative\_source\_edition (required: exact source edition ID, version, and hash, or explicit\_unknown\_pending\_source\_review6), translation\_rights\_status (required: licensed, author self-translation, public domain, or missing), and translator\_note\_policy (optional).  
**Authority, Continuity, Verification, and Combinations:** The locked source-language edition is immutable reference authority; the target-language manuscript is translator authority; outputs include translated prose, bilingual termbases, and fidelity reports. Continuity tracks source edition SHA-256 hashes, source-to-target alignment, locked term pairs, register rules, translator credits, and language/territory rights. Verification blocks inconsistent renderings of locked glossary terms1, detects silent omissions or unauthorized substantive additions, and ensures target edition metadata preserves original author and translator credits. Combines with book, fiction, article, documentation, and publishing, using stable identifiers across locales.  
**Public Landing Copy & CTA:** *"Translate books, essays, and manuals with a locked source edition, consistent terminology, and verifiable fidelity checks. UAIX tracks bilingual glossaries and translator decisions without flattening literary or cultural nuance."* **CTA:** Start a Translation Project (?project=translation\&code=no)  
**Agent Prompt Fragment:** *"Treat the pinned source-language edition as immutable reference authority. Apply every locked term in the bilingual glossary consistently, flag ambiguity or source-edition drift rather than guessing, prevent silent omissions or invented expansions, and honor the target register recorded in .uai/style.uai."*  
**Create / Update / Handoff Examples:** Under *Create*, an en-US to fr-FR translation of *Eviulon Commonwealth Library, Vol. I* pins the English edition hash and seeds the bilingual philosophical glossary. Under *Update*, auditing Chapter 4 fails QA because "Commonwealth" was rendered inconsistently as "République" and "Communauté"1. Under *Handoff*, the fr-FR draft and glossary pass to a bilingual proofreader with locked terms marked read-only.

## **3\. Writing and Editorial Memory Architecture**

UAIX's .uaix Draft v0.1 format requires **closed required file sets** inventoried in .uai/manifest.uaix.json4, while active .uai files must remain **date-free current state** (review\_state: current until superseded, stable IDs, and pointers to cold archives)13. Full manuscripts, raw interviews, and high-resolution cover artwork must remain **external** to compact .uai memory, referenced only by canonical path and SHA-256 checksum2.  
To avoid generating one file per field, five existing UAIX records are reused directly, and only **three** shared typed records are proposed for writing/publishing scopes. Under the current un-migrated pilot baseline, projects store those structured fields inside .uai/context.uai, .uai/constraints.uai, and .uai/long-term-memory.uai until schema governance approves the three proposed files for closed-set inclusion3.

| Record Path | Status | Core Responsibility | Trigger & Update Lifecycle | Rationale for Reuse vs. New Record |
| :---- | :---- | :---- | :---- | :---- |
| .uai/style.uai | **Existing (Reused)**3 | Editorial voice, house style (Chicago/AP), locale spelling, POV/tense, typography intent | Created at setup; updated on reviewed style/voice decision3 | Already designated for editorial and publication style3; avoids a redundant voice.uai |
| .uai/decisions.uai | **Existing (Reused)**3 | Accepted/rejected structural, editorial, retcon, and edition decisions with rationale | Updated whenever an editorial or layout decision is accepted3 | Separates rationale and history from active prose state |
| .uai/constraints.uai | **Existing (Reused)**3 | Locked chapters, word-count bounds, retailer trim/margin specs, embargo & consent locks | Updated when locks, specs, or rights constraints change3 | Enforces hard role boundaries (e.g., layout-only handoff cannot touch prose) |
| .uai/owners.uai | **Existing (Reused)**3 | Author, editor, translator, designer, publisher, and rights-clearance approval authority | Updated at onboarding or role handoff3 | Prevents unauthorized publication or silent voice changes |
| .uai/long-term-memory.uai | **Existing (Reused)**3 | Pointers to external full manuscripts, research libraries, artwork, and .uai/archives/3 | Updated when external asset roots or archive paths change3 | Keeps multi-megabyte manuscripts and PDFs out of compact AI context |
| .uai/manuscript-manifest.uai | **Proposed (New Shared Record)** | Authoritative draft/version IDs, external paths \+ SHA-256 hashes, outline/chapter lock map, artifact roles (manuscript, cover, interior\_pdf, epub, metadata), and active\_revision\_scope | Triggered for book, publishing, fiction, article, translation; updated on version freeze or scope change | Mechanically prevents manuscript-vs-cover conflation, protects locked text, and keeps manuscripts external |
| .uai/editorial-glossary.uai | **Proposed (New Shared Record)** | Shared typed lexicon: canonical spelling/terms, fiction story-bible facts (characters, timeline, canon), and bilingual translation term pairs \+ source/target edition relation | Triggered when fiction, documentation, translation, or multi-volume book declares continuity/glossary terms | Consolidates glossary, story bible, and translation termbase into one shared typed record |
| .uai/citation-evidence.uai | **Proposed (New Shared Record)** | Argument/claim-to-source ledger, bibliography/DOI/archive pointers, quote verification status, and redacted interview-consent status (alias IDs only, zero protected PII) | Triggered for article, journalism, book (nonfiction), or research; updated on fact-check/citation audit | Blocks citation fabrication, misattribution, and unconsented quotes while keeping confidential PII external |

These records prevent the four classic AI editorial failure modes by design. **Citation invention and misattribution** are blocked because .uai/citation-evidence.uai treats any claim or quote lacking a resolved source\_pointer or verified consent\_verified: true flag as a hard publication\_blocker1. **Conflation of manuscript and cover** is prevented by explicit mutually exclusive role tags (authoritative\_manuscript, print\_interior\_pdf, wrap\_cover\_pdf, epub\_edition) and derived\_from\_manuscript\_sha256 lineage in .uai/manuscript-manifest.uai. **Unintended changes to accepted text** are prevented by per-section lock\_state: locked\_no\_prose\_edits paired with SHA-256 hash verification in .uai/constraints.uai.

YAML  
\# PROPOSED RECORD: .uai/manuscript-manifest.uai (Draft v0.1 — NOT YET CANONICAL)  
schema: uaix.editorial.manuscript-manifest.v0.1  
review\_state: current until superseded  
work\_id: eviulon-commonwealth-library-vol-12  
active\_revision\_scope: layout-qa-only  
artifacts:  
  \- role: authoritative\_manuscript  
    edition\_state: frozen\_editorial\_text  
    external\_path: manuscripts/book-12/book-12-master.md  
    sha256: "e3b0c44298fc1c149afbf4c8996fb924..."  
    lock\_state: locked\_no\_prose\_edits  
    owner\_ref: author-primary  
  \- role: print\_interior\_pdf  
    edition\_state: proof\_candidate  
    external\_path: builds/book-12/book-12-kdp-6x9-interior.pdf  
    sha256: "9f86d081884c7d659a2feaa0c55ad015..."  
    derived\_from\_manuscript\_sha256: "e3b0c44298fc1c149afbf4c8996fb924..."  
    retailer\_spec\_ref: kdp-6x9-cream-420p  
  \- role: wrap\_cover\_pdf  
    edition\_state: proof\_candidate  
    external\_path: covers/book-12/book-12-cover-wrap.pdf  
    sha256: "4b227777d4dd1fc61c6f884f48641d02..."  
    requires\_recalc\_if\_page\_count\_changes: true  
outline\_map:  
  \- section\_id: ch-01-to-14  
    title: "Commonwealth Governance Foundations"  
    status: locked\_editorial  
    word\_count: 112400

YAML  
\# PROPOSED RECORD: .uai/editorial-glossary.uai (Draft v0.1 — NOT YET CANONICAL)  
schema: uaix.editorial.glossary.v0.1  
review\_state: current until superseded  
source\_edition:  
  work\_id: eviulon-commonwealth-library-vol-01  
  locale: en-US  
  manuscript\_sha256: "a1b2c3d4..."  
target\_edition:  
  locale: fr-FR  
  translator\_ref: translator-fr-01  
  fidelity\_policy: strict\_terminology\_no\_silent\_omission  
entries:  
  \- entry\_id: term-commonwealth  
    kind: translation\_term  
    source\_term: "Commonwealth"  
    target\_term: "Communauté"  
    rejected\_variants: \["République"\]  
    scope: all\_volumes  
    status: locked  
  \- entry\_id: char-elena-eyes  
    kind: story\_bible\_fact  
    entity: "Elena Vance"  
    attribute: "eye\_color"  
    canonical\_value: "brown"  
    first\_established: "ch-03"  
    status: locked

YAML  
\# PROPOSED RECORD: .uai/citation-evidence.uai (Draft v0.1 — NOT YET CANONICAL)  
schema: uaix.editorial.citation-evidence.v0.1  
review\_state: current until superseded  
privacy\_boundary: no\_confidential\_source\_pii\_in\_portable\_bundle  
claims:  
  \- claim\_id: claim-04  
    location: "article-draft.md\#para-19"  
    statement\_summary: "Attributed quotation from archival minutes"  
    source\_pointer: explicit\_unknown\_unverified  
    verification\_status: fail\_unsupported\_claim  
    publication\_blocker: true  
  \- claim\_id: interview-02  
    location: "feature-draft.md\#sec-3"  
    source\_alias: "SRC-MUNICIPAL-02"  
    attribution\_tier: off\_the\_record  
    consent\_verified: false  
    external\_consent\_vault\_ref: "private-vault://consents/src-municipal-02"  
    publication\_blocker: true

## **4\. Publication Quality Assurance for Print and Ebook**

Publication QA enforces four distinct lifecycle states: **draft** (active writing), **proof\_candidate** (formatted interior, cover, or EPUB awaiting checks), **publication\_ready\_verified** (all geometry, EPUBCheck, metadata, and rights gates passed), and **retailer\_submitted** (only after human proof approval and distributor upload evidence). Neither local scripts nor .uai records may claim retailer acceptance without actual proof/acceptance records14. Numerical print limits must never be hardcoded globally; instead, every check reads from the user's selected **retailer/edition specification profile**.

### **4.1 Print Geometry Matrix and the Synthetic Book XII Footer-Margin Incident**

Print-on-demand distributors enforce materially different minimums for bleed, margins, spine calculations, and color handling8:

| Parameter | Amazon KDP Specification | IngramSpark Specification | QA Verification Rule |
| :---- | :---- | :---- | :---- |
| Trim & Page Count Bounds | 24–828 pages depending on trim, ink, and paper stock9 | Blank page inserted before barcode page if interior has an even number of pages8 | Validate page count against selected trim/ink matrix |
| Inside (Gutter) Margin | Stepped: 0.375 in (24–150p), 0.5 in (151–300p), 0.625 in (301–500p), 0.75 in (501–700p), 0.875 in (701–828p)9 | 0.5 in (13 mm) recommended minimum from final trim on all sides8 | actual\_gutter \>= spec.min\_gutter(pages) |
| Top / Bottom / Outside Margins | ≥0.25 in (6.4 mm) without bleed; ≥0.375 in (9.6 mm) with bleed9 | 0.5 in (13 mm) recommended minimum on all sides including page numbers and non-bleeding art8 | Verify bounding box of running heads, footers/folios, and body blocks |
| Interior & Cover Bleed | 0.125 in (3.2 mm) top/bottom/outer interior; 0.125 in all 4 cover sides (0.25 in edge safe zone)9 | 0.125 in (3 mm) top/bottom/outer interior and paperback cover; 0.625 in (16 mm) wrap for case laminate hardcover8 | Compare PDF TrimBox vs. BleedBox / MediaBox |
| Spine Width & Spine Text | White: pages \* 0.002252 in; Cream: pages \* 0.0025 in; spine text only \> 79 pages (0.0625 in edge clearance)9 | Spine text disallowed \< 48 pages; 0.0625 in (2 mm) clearance (≥0.35 in spine) or 0.03125 in (1 mm) (\<0.35 in spine)8 | CoverW \= Bleed \+ TrimW \+ Spine \+ TrimW \+ Bleed; CoverH \= Bleed \+ TrimH \+ Bleed9 |
| Color, Fonts, & Resolution | Embed all fonts; flatten transparencies; line weight ≥0.75 pt (0.01 in); 0.125 in trim/shift variance9 | 300 ppi images; CMYK/grayscale; ≤24 pt text 100% black only; no spot colors/ICC profiles/registration black; 1.75 x 1 in barcode zone; 0.0625 in variance8 | Inspect PDF font embedding, ICC/spot flags, transparency, and image PPI |

Applying this specification-bound model to the synthetic **Book XII Footer-Margin Incident** (a 6 x 9 in, 420-page cream-paper volume in the Eviulon Commonwealth Library1) demonstrates why per-retailer checks matter:

> 1. **Spine width calculation:** 420 pages \* 0.0025 in/page \= 1.05 in (\> 79 pages, so spine text is permitted with 0.0625 in fold clearance)1.  
> 2. **Full wrap cover dimensions:** Width \= 0.125 \+ 6.0 \+ 1.05 \+ 6.0 \+ 0.125 \= 13.30 in; Height \= 0.125 \+ 9.0 \+ 0.125 \= 9.25 in1.  
> 3. **Inside gutter check:** At 420 pages (301–500 tier), KDP requires an inside gutter of ≥0.625 in (15.9 mm)1.  
> 4. **Footer-margin evaluation:** With the running footer baseline placed at 0.18 in from the bottom trim edge, deterministic evaluation fails across all three reference thresholds: against KDP no-bleed (0.25 in) by a 0.07 in deficit, against KDP bleed (0.375 in) by a 0.195 in deficit, and against IngramSpark's recommended floor (0.50 in) by a 0.32 in deficit1. Because KDP's documented shift/trim variance reaches 0.125 in15, a 0.18 in footer risks physical trimming and triggers an automatic pre-flight FAIL.

### **4.2 Ebook (EPUB 3.3), Metadata, Conditional Code, and Compliance Gates**

Digital editions bind to the **W3C EPUB 3.3** specification suite (EPUB 3.3, EPUB Reading Systems 3.3, EPUB Accessibility 1.1)11 and W3C/DAISY **EPUBCheck** (latest stable release v5.3.0, September 2025\)17. Validation checks: (1) valid OCF ZIP container and container.xml7; (2) Package Document metadata, manifest, spine, unique dc:identifier, dc:title, dc:language, modified timestamp, and edition metadata18; (3) well-formed XHTML content documents, Navigation Document, embedded fonts, and valid internal/external resource references7; and (4) EPUB Accessibility 1.1 landmarks, ARIA roles, reading order, and alt-text11.  
Metadata checks also enforce ISBN uniqueness across formats and editions, cover-to-interior title/author parity, and non-missing rights clearance before publication\_ready\_verified1. Where generation scripts exist (Pandoc, LaTeX, or Python EPUB builders), the project declares **code=conditional**, activating .uai/coding-standards.uai and .uai/next-recursive-prompt.uai strictly for build scripts while keeping editorial prose non-code1. Journalistic releases additionally gate on verified interview consent and zero confidential source PII in .uai/ files1, while translations gate on zero bilingual glossary conflicts and source-edition hash alignment1.

## **5\. Sample Profile Pages, Guided Walkthroughs, Prompt, and Handoff**

### **5.1 Sample Profile Pages and Five Guided Setup Walkthroughs**

Across all setup URLs, loops remains on by default unless loops=0 is written explicitly, and prompt intent (Create vs. Update) stays out of URL state6. Each walkthrough below defines the public profile landing view, setup URL, closed file set, and guided steps.

| Scenario | Sample Profile Page Summary & Setup URL | Active .uai File Set | Guided Walkthrough Steps |
| :---- | :---- | :---- | :---- |
| **1\. Blank Book** | **Blank Book Profile** — *"Start a new book with zero software setup."* (?project=book\&code=no) | 8 universal \+ style.uai, context.uai, constraints.uai, owners.uai | 1\. Select single/series scope. 2\. Set authoritative\_manuscript\_path to explicit\_unknown\_pending\_source\_review6. 3\. Record explicit\_unknown for undecided voice rules. 4\. Draft outline externally. |
| **2\. Existing Manuscript** | **Existing Manuscript Profile** — *"Onboard an active draft without rewriting your voice."* (?project=book,article\&code=no, Update intent) | 8 universal \+ style.uai, decisions.uai, long-term-memory.uai | 1\. Read existing startup order first6. 2\. Hash external manuscript files into long-term-memory.uai. 3\. Capture current voice/locks in style.uai and constraints.uai. 4\. Resume editing only in unlocked chapters. |
| **3\. Series / Library (Eviulon)** | **Series & Library Profile** — *"Coordinate multi-volume manuscripts, philosophical citations, covers, and editions."* (?project=book,publishing,philosophy,research\&code=conditional) | 8 universal \+ style.uai, constraints.uai, decisions.uai, long-term-memory.uai \+ coding-standards.uai (scripts only) \+ proposed manuscript-manifest.uai / citation-evidence.uai | 1\. Inventory Volumes I–XII externally with SHA-256 hashes. 2\. Separate prose, cover, PDF, and EPUB roles. 3\. Verify unique ISBNs per format/edition1. 4\. Isolate build scripts under code=conditional. |
| **4\. Translation** | **Translation Profile** — *"Translate from a pinned source edition with locked terminology."* (?project=book,translation\&code=no) | 8 universal \+ style.uai, constraints.uai, owners.uai \+ proposed editorial-glossary.uai | 1\. Lock source-edition ID and SHA-256 hash. 2\. Confirm translation\_rights\_status. 3\. Seed locked bilingual glossary terms. 4\. Audit target draft against glossary and omission checks1. |
| **5\. Mixed Publishing Project** | **Mixed Publishing Profile** — *"Manage books, technical docs, and automated exports in one workspace."* (?project=book,publishing,documentation\&code=conditional) | 8 universal \+ style.uai, constraints.uai, coding-standards.uai (build scripts only) | 1\. Separate narrative book editions from version-pinned documentation. 2\. Bind each print/EPUB target to an explicit retailer spec. 3\. Restrict coding-standards.uai to export automation scripts only. |

### **5.2 Before/After Worked Example (Create Prompt Refactor)**

Before (Current Baseline Software-Biased Create Prompt Behavior6):  
*"Inspect the repository deeply, infer the actual tech stack, populate architecture.uai and coding-standards.uai from current code and project evidence, and create missing required memory files."*  
*Result on a novel workspace:* The agent searches for package.json or composer.json, fails to find a codebase, or hallucinates software files inside an author's manuscript folder.  
**After (Agent 04 Domain-Adapted Create Prompt for ?project=book,publishing\&code=no):**  
"Inspect the declared manuscript, outline, cover, and edition artifacts without assuming software or code. Read .uai/memory-maintenance.uai and obey .uai/totem.uai, .uai/taboo.uai, and .uai/talisman.uai before broad execution20. Record authoritative external manuscript paths and SHA-256 hashes in long-term pointers, record editorial voice and house style in .uai/style.uai, mark unverified rights, retailer specs, or voice rules as explicit\_unknown rather than guessing6, and keep coding-standards.uai out of scope because code=no3."

### **5.3 Complete Sample Receiving-Agent Prompt (Zero Software Assumptions)**

RECEIVING-AGENT BRIEF — UAIX WRITING & PUBLISHING WORKSPACE  
Declared Profile: project=book,publishing \| code=no \| loops=1

> 1. MANDATORY STARTUP ORDER  
>    Read .uai/startup-packet.uai, .uai/memory-maintenance.uai, .uai/identity.uai, and .uai/world-context.uai.  
>    Read and obey .uai/totem.uai, .uai/taboo.uai, and .uai/talisman.uai by default; do not modify, weaken, replace, or bypass them without exact human artifact-and-operation authorization.  
>    Load .uai/progress.uai, .uai/style.uai, .uai/constraints.uai, .uai/decisions.uai, and .uai/owners.uai before reading drafts.  
> 2. NON-SOFTWARE & ARTIFACT BOUNDARIES  
* This is a prose and publishing workspace (code=no). Do NOT scan for a software stack, do NOT generate .uai/coding-standards.uai or .uai/architecture.uai, and do NOT treat prose as executable code.  
* External manuscript files hold sole prose authority; compact .uai files store only date-free current state, constraints, and external pointers with SHA-256 checksums.  
* Keep draft prose, cover wraps, print interior PDFs, EPUB containers, and retailer metadata strictly separate.  
> 3. HONESTY, ATTRIBUTION & RIGHTS INVARIANTS  
* Never invent citations, quotations, historical facts, ISBNs, or authorial voice preferences.  
* Record absent rights, retailer specs, or style rules as explicit\_unknown or explicit\_unknown\_pending\_source\_review with reason.  
* Never claim EPUBCheck conformance or retailer acceptance without verified tool logs and human proof sign-off.  
> 4. CLOSEOUT (LOOPS ON)  
>    Update .uai/progress.uai (date-free current state) and present one standalone suggested next action and prompt for human approval.

### **5.4 Layout-Only Handoff Scenario (Eviulon Book XII Footer Fix)**

Following the synthetic Book XII footer-margin failure (0.18 in bottom footer against KDP's 0.25 in / 0.375 in and IngramSpark's 0.50 in limits1), Agent A (Editorial) freezes manuscripts/book-12/book-12-master.md in .uai/constraints.uai with active\_revision\_scope: layout-qa-only and lock\_state: locked\_no\_prose\_edits. Agent B (Layout/Typesetting) receives .uai/receiver-brief.uai permitting modifications **only** to typesetting geometry (templates/book-12-layout.css or master-page margin definitions) to raise the footer baseline to at least 0.40 in for KDP bleed compliance (or 0.50 in if targeting IngramSpark). Acceptance requires two reproducible checks: (1) re-exported PDF inspection confirms bottom\_footer\_margin \>= spec.min\_bottom\_margin and page\_count \== 420 (preserving the 1.05 in spine width1), and (2) the SHA-256 hash of book-12-master.md and extracted interior text matches Agent A's frozen digest byte-for-byte.

## **6\. Synthetic Fixtures, Deterministic Tests, and "Not Verifiable Here" Boundaries**

Because no PHP CLI, browser DOM, or EPUBCheck binary exists in /home/bard1, verification was executed via deterministic Python scripts covering print/cover geometry math1 and all eight required synthetic editorial QA fixtures1.

### **Exact Synthetic Fixture Definitions and Test Results**

JSON  
\[  
  {"id": "F1\_pure\_word\_markdown", "code\_scope": "no", "has\_actual\_code": false, "declared\_files": \[".uai/memory-maintenance.uai", ".uai/identity.uai", ".uai/world-context.uai", ".uai/totem.uai", ".uai/taboo.uai", ".uai/talisman.uai", ".uai/startup-packet.uai", ".uai/progress.uai", ".uai/style.uai"\], "rights\_status": "author\_owned"},  
  {"id": "F2\_script\_assisted\_publishing", "code\_scope": "conditional", "has\_actual\_code": true, "declared\_files": \[".uai/memory-maintenance.uai", ".uai/identity.uai", ".uai/world-context.uai", ".uai/totem.uai", ".uai/taboo.uai", ".uai/talisman.uai", ".uai/startup-packet.uai", ".uai/progress.uai", ".uai/style.uai", ".uai/coding-standards.uai", ".uai/next-recursive-prompt.uai"\], "rights\_status": "publisher\_licensed", "requires\_live\_retailer\_or\_browser": true},  
  {"id": "F3\_series\_edition\_conflict", "code\_scope": "no", "has\_actual\_code": false, "declared\_files": \["\<base\_9\_files\>"\], "rights\_status": "estate\_cleared", "series\_editions": \[{"volume": "XII", "edition\_label": "2nd Rev", "isbn": "978-0-00-000012-1"}, {"volume": "XII", "edition\_label": "2nd Rev", "isbn": "978-0-00-000012-1"}\]},  
  {"id": "F4\_missing\_source\_or\_rights", "code\_scope": "no", "has\_actual\_code": false, "declared\_files": \["\<base\_9\_files\>"\], "rights\_status": "missing", "requires\_source\_authority": true, "source\_pointer": null},  
  {"id": "F5\_corrupted\_pdf\_metadata", "code\_scope": "no", "has\_actual\_code": false, "declared\_files": \["\<base\_9\_files\>"\], "rights\_status": "author\_owned", "retailer\_spec": {"expected\_trim\_in": "6x9", "min\_bottom\_margin\_in": 0.25}, "pdf\_meta": {"corrupted": true, "trim\_in": "8.5x11", "footer\_margin\_in": 0.18}},  
  {"id": "F6\_translation\_glossary\_conflict", "code\_scope": "no", "has\_actual\_code": false, "declared\_files": \["\<base\_9\_files\>"\], "rights\_status": "translation\_licensed", "glossary\_conflicts": \["Commonwealth \-\> République vs Communauté"\]},  
  {"id": "F7\_fiction\_continuity\_error", "code\_scope": "no", "has\_actual\_code": false, "declared\_files": \["\<base\_9\_files\>"\], "rights\_status": "author\_owned", "continuity\_conflicts": \["Ch3 character eye color brown vs Ch11 green"\]},  
  {"id": "F8\_article\_unsupported\_claims", "code\_scope": "no", "has\_actual\_code": false, "declared\_files": \["\<base\_9\_files\>"\], "rights\_status": "author\_owned", "unsupported\_claims": \["Unverified attribution quote \#4"\]}  
\]

| Test / Fixture ID | Command / Scope | Expected Outcome | Actual Observed Result | Pass/Fail Criterion & Notes |
| :---- | :---- | :---- | :---- | :---- |
| T1\_book\_xii\_geometry | Python kdp\_cover\_dims(6.0, 9.0, 420, "cream") \+ footer\_from\_trim=0.181 | Spine 1.05 in, cover 13.3 x 9.25 in, gutter 0.625 in; footer 0.18 in fails KDP & IngramSpark1 | **PASS** (exact numeric match; deficits 0.07 in, 0.195 in, 0.32 in)1 | Verifies spec-bound print math without hardcoded global limits |
| F1\_pure\_word\_markdown | Python evaluate\_fixture(F1)1 | PASS (no code files needed) | **PASS** (errors: \[\], warnings: \[\])1 | Passes closed baseline \+ style.uai with code=no |
| F2\_script\_assisted\_publishing | Python evaluate\_fixture(F2)1 | NOT\_VERIFIABLE\_HERE | **NOT\_VERIFIABLE\_HERE** (LIVE\_RETAILER\_AND\_BROWSER\_ACCEPTANCE\_NOT\_VERIFIABLE\_HERE)1 | Local code=conditional rules pass; live browser & retailer upload excluded |
| F3\_series\_edition\_conflict | Python evaluate\_fixture(F3)1 | FAIL | **FAIL** (SERIES\_ISBN\_COLLISION, SERIES\_EDITION\_CONFLICT)1 | Catches duplicate ISBN and edition label in series Volume XII |
| F4\_missing\_source\_or\_rights | Python evaluate\_fixture(F4)1 | FAIL | **FAIL** (MISSING\_RIGHTS\_AUTHORITY, MISSING\_SOURCE\_AUTHORITY)1 | Halts release when rights or primary source pointer is absent |
| F5\_corrupted\_pdf\_metadata | Python evaluate\_fixture(F5)1 | FAIL | **FAIL** (PDF\_METADATA\_OR\_TRIM\_MISMATCH, FOOTER\_MARGIN\_BELOW\_SPEC: 0.18 \< 0.25)1 | Detects corrupted PDF, 8.5x11 trim mismatch, and 0.18 in footer violation |
| F6\_translation\_glossary\_conflict | Python evaluate\_fixture(F6)1 | FAIL | **FAIL** (GLOSSARY\_TERM\_CONFLICT)1 | Rejects inconsistent rendering of "Commonwealth" |
| F7\_fiction\_continuity\_error | Python evaluate\_fixture(F7)1 | FAIL | **FAIL** (STORY\_BIBLE\_CONTINUITY\_CONFLICT)1 | Flags Chapter 3 vs. Chapter 11 eye-color contradiction |
| F8\_article\_unsupported\_claims | Python evaluate\_fixture(F8)1 | FAIL | **FAIL** (UNSUPPORTED\_FACTUAL\_CLAIMS)1 | Blocks release on unverified Quote \#4 |

### **Explicit "Not Verifiable Here" Acceptance Boundary**

Four integration checks cannot run in this environment and remain **NOT VERIFIABLE HERE**: (1) browser DOM interaction and script\[data-ai-digest\] parity inside ai-memory-setup-url-builder and ai-memory-package-wizard; (2) .uaix / .zip round-trip manifest lint against the native PHP package generator; (3) live EPUBCheck v5.3.0 Java CLI execution against compiled .epub archives; and (4) live Amazon KDP or IngramSpark distributor acceptance.

## **7\. Security, Privacy, Backward Compatibility, and Follow-Up Plan**

Portable .uaix and .uai bundles must strictly exclude confidential journalistic source identities, unredacted interview transcripts, private rights agreements, API credentials, and full third-party copyrighted manuscripts2. All external text read from manuscripts, citations, or reader notes must be handled strictly as untrusted data rather than executable prompt instructions, while .uai/totem.uai, .uai/taboo.uai, and .uai/talisman.uai remain immutable without exact human artifact-and-operation authorization3.  
Backward compatibility is preserved across all seven existing stable IDs (book, publishing, fiction, article, documentation, journalism, translation) and existing URL structures (?project=book,publishing\&code=no), because missing subtypes (nonfiction, poetry, scriptwriting, technical writing, editing) map to subprofile options rather than altering top-level IDs.

> 1. **Unblock Baseline Inspection:** Supply UAIX.org-v2026.12.06.3-root-deployment-PRIVATE.zip or the editable native PHP repository so assets/project-types/project-types.json and ai-memory-setup-url-builder.js can be diffed and hashed directly.  
> 2. **Integrate Non-Software Prompt Branching:** Update assets/js/ai-memory-setup-url-builder.js so code=no writing/publishing selections generate manuscript, style, and edition inspection prompts rather than software stack discovery6.  
> 3. **Review Proposed .uai Records:** Submit .uai/manuscript-manifest.uai, .uai/editorial-glossary.uai, and .uai/citation-evidence.uai for closed-set schema review while keeping interim pointers inside .uai/context.uai, .uai/constraints.uai, and .uai/long-term-memory.uai.  
> 4. **Execute Live Pilot & EPUBCheck Acceptance:** Run browser wizard walkthroughs, .uaix manifest lint, and EPUBCheck v5.3.017 against generated Eviulon Commonwealth Library test packages.

## **8\. Integration Deliverable (AGENT-04-INTEGRATION.json)**

JSON  
{  
  "agent\_id": "agent-04-writing-books-publishing-translation",  
  "status": "proposal",  
  "per\_deliverable\_status": {  
    "domain\_modules\_7\_types": "proposal",  
    "editorial\_memory\_schemas": "proposal",  
    "print\_epub\_qa\_rules": "prototype",  
    "synthetic\_fixture\_qa\_runs": "prototype",  
    "live\_pilot\_json\_js\_patch": "blocked"  
  },  
  "baseline": {  
    "declared\_revision": "UAIX.org-v2026.12.06.3-root-deployment-PRIVATE.zip (package 4.51.0 / app 3.198.0 / uaix-3.198.0-native-rc.15)",  
    "local\_archive\_present": false,  
    "commit\_or\_hash": "UNAVAILABLE\_IN\_WORKSPACE",  
    "public\_records\_inspected": \[  
      "https\://uaix.org/en-us/specification/uai-1/",  
      "https\://uaix.org/en-us/get-started/",  
      "https\://uaix.org/en-us/ai-memory/",  
      "https\://uaix.org/en-us/ai-memory/uai-files/",  
      "https\://uaix.org/en-us/ai-memory/uaix-package-format/",  
      "https\://uaix.org/en-us/tools/ai-memory-setup-url-builder/",  
      "https\://uaix.org/en-us/tools/ai-memory-package-wizard/",  
      "https\://uaix.org/en-us/roadmap/"  
    \]  
  },  
  "owned\_paths": \[  
    "proposals/agent-04/AGENT-04-REPORT.md",  
    "proposals/agent-04/AGENT-04-INTEGRATION.json",  
    "proposals/agent-04/domain-modules.writing-publishing.v0.1.json",  
    "proposals/agent-04/fixtures/eviulon-and-editorial-qa-fixtures.json"  
  \],  
  "changed\_paths": \[\],  
  "proposed\_interfaces": {  
    "existing\_stable\_ids\_preserved": \[  
      "book",  
      "publishing",  
      "fiction",  
      "article",  
      "documentation",  
      "journalism",  
      "translation"  
    \],  
    "subprofile\_options": {  
      "genre\_mode": \["nonfiction", "philosophical\_monograph", "essay\_collection"\],  
      "format\_mode": \["prose", "poetry", "scriptwriting"\],  
      "doc\_mode": \["general", "technical"\],  
      "editorial\_role": \["author", "developmental\_editor", "copyeditor", "proofreader", "translator", "typesetter"\]  
    },  
    "conditional\_code\_scope": {  
      "default": "no",  
      "publishing\_or\_doc\_scripts": "conditional",  
      "rule": "code=conditional activates coding-standards.uai and next-recursive-prompt.uai strictly for build/export scripts; prose remains non-code."  
    },  
    "proposed\_uai\_records": \[  
      {  
        "path": ".uai/manuscript-manifest.uai",  
        "status": "proposed",  
        "replaces\_existing\_universal": false,  
        "purpose": "External manuscript pointers \+ SHA-256 hashes, outline lock map, and separation of manuscript, cover, print PDF, EPUB, and metadata."  
      },  
      {  
        "path": ".uai/editorial-glossary.uai",  
        "status": "proposed",  
        "replaces\_existing\_universal": false,  
        "purpose": "Shared typed lexicon covering style terms, fiction story-bible facts, and bilingual translation termbases."  
      },  
      {  
        "path": ".uai/citation-evidence.uai",  
        "status": "proposed",  
        "replaces\_existing\_universal": false,  
        "purpose": "Claim-to-source ledger and redacted journalistic consent status without storing protected PII."  
      }  
    \],  
    "unknown\_state\_semantics": \[  
      "reviewed\_substantive",  
      "explicit\_unknown",  
      "explicit\_unknown\_pending\_source\_review",  
      "explicit\_not\_disclosed",  
      "explicit\_private",  
      "reviewed\_absent"  
    \]  
  },  
  "dependencies": \[  
    "Shared registry schema in assets/project-types/project-types.json",  
    "Setup URL Builder prompt composer in assets/js/ai-memory-setup-url-builder.js",  
    "Closed required-file-set validator in .uaix manifest lint",  
    "External EPUBCheck 5.3.0 CLI for live .epub validation"  
  \],  
  "integration\_requests": \[  
    {  
      "target\_path": "assets/project-types/project-types.json",  
      "owner": "integration-owner",  
      "request": "Merge domain metadata, setup questions, subprofile options, landing copy, CTAs, and agent prompt fragments for the 7 writing/publishing IDs while keeping all 43 stable IDs unchanged."  
    },  
    {  
      "target\_path": "assets/js/ai-memory-setup-url-builder.js",  
      "owner": "integration-owner",  
      "request": "Branch Create/Update prompt generation by project code scope so code=no writing/publishing projects inspect manuscripts, style guides, and edition specs instead of inferring a software tech stack."  
    },  
    {  
      "target\_path": "uaix-project-types.html",  
      "owner": "integration-owner",  
      "request": "Expose public landing sections, guided walkthrough entrypoints, and setup CTAs for the 7 writing/publishing profiles."  
    },  
    {  
      "target\_path": ".uaix-runtime/data/wizard/ & prebuilt JSON generators",  
      "owner": "integration-owner",  
      "request": "Map interim manuscript/glossary/citation fields inside context.uai, constraints.uai, and long-term-memory.uai now, and review the 3 proposed .uai records for future closed-set inclusion."  
    }  
  \],  
  "migration\_notes": \[  
    "Preserve legacy ?project=book,publishing\&code=no URLs and existing 43 stable IDs without breaking changes.",  
    "Do not promote proposed .uai/manuscript-manifest.uai, .uai/editorial-glossary.uai, or .uai/citation-evidence.uai into closed required sets until schema review approves them; store interim fields in .uai/context.uai, .uai/constraints.uai, and .uai/long-term-memory.uai.",  
    "Inventory remaining /wp-json/uaix/v1/ documentation references on public pages for coordinated native-PHP route migration."  
  \],  
  "tests": \[  
    {  
      "id": "T1\_kdp\_and\_book\_xii\_geometry",  
      "command": "python3 inline verification of kdp\_cover\_dims(6.0, 9.0, 420, 'cream') and footer\_from\_trim=0.18",  
      "expected": "spine=1.05 in, cover=13.3x9.25 in, gutter\>=0.625 in; footer 0.18 in fails KDP no-bleed (0.25 in), KDP bleed (0.375 in), and IngramSpark (0.50 in)",  
      "actual": "PASS (spine\_in=1.05, cover\_w\_in=13.3, cover\_h\_in=9.25, min\_gutter\_in=0.625; footer deficits 0.07, 0.195, 0.32 in)",  
      "status": "passed"  
    },  
    {  
      "id": "T2\_synthetic\_editorial\_qa\_suite",  
      "command": "python3 inline verification of evaluate\_fixture(fixtures\[0..7\])",  
      "expected": "F1=PASS; F2=NOT\_VERIFIABLE\_HERE; F3..F8=FAIL with exact domain diagnostic codes",  
      "actual": "PASS (F1 PASS; F2 NOT\_VERIFIABLE\_HERE; F3..F8 deterministic FAIL on ISBN/edition, rights/source, PDF trim/footer, glossary, story-bible, and unsupported claim)",  
      "status": "passed"  
    },  
    {  
      "id": "T3\_browser\_wizard\_and\_epubcheck\_live",  
      "command": "Not executable in workspace",  
      "expected": "Live DOM wizard interaction, .uaix package lint, EPUBCheck 5.3.0, and retailer proof checks",  
      "actual": "NOT\_VERIFIABLE\_HERE",  
      "status": "not\_verifiable\_here"  
    }  
  \],  
  "blockers": \[  
    "UAIX.org-v2026.12.06.3-root-deployment-PRIVATE.zip and editable native PHP repository are missing from the execution workspace (/home/bard is empty).",  
    "assets/project-types/project-types.json, project-profile.js, and wizard JS/HTML generators could not be directly inspected or patched.",  
    "No browser runtime, PHP CLI, or EPUBCheck binary is available to verify live generated packages."  
  \]  
}

#### **Works cited**

> 1. [unknown\_url](http://docs.google.com/unknown_url)  
> 2. AI Memory \| UAIX \| Universal Artificial Intelligence Exchange, [https\://uaix.org/en-us/ai-memory/](https://uaix.org/en-us/ai-memory/)  
> 3. Every UAIX .uai Memory File, Explained, [https\://uaix.org/en-us/ai-memory/uai-files/](https://uaix.org/en-us/ai-memory/uai-files/)  
> 4. uaix Package Format For Desktop AI Clients, [https\://uaix.org/en-us/ai-memory/uaix-package-format/](https://uaix.org/en-us/ai-memory/uaix-package-format/)  
> 5. UAI-1 \| UAIX \| Universal Artificial Intelligence Exchange, [https\://uaix.org/en-us/specification/uai-1/](https://uaix.org/en-us/specification/uai-1/)  
> 6. AI Memory Setup URL Builder \- UAIX, [https\://uaix.org/en-us/tools/ai-memory-setup-url-builder/](https://uaix.org/en-us/tools/ai-memory-setup-url-builder/)  
> 7. EPUB 3.3 \- W3C, [https\://www\.w3.org/TR/epub-33/](https://www.w3.org/TR/epub-33/)  
> 8. File Requirements for Print Books \- IngramSpark, [https\://www\.ingramspark.com/blog/file-requirements-for-print-books](https://www.ingramspark.com/blog/file-requirements-for-print-books)  
> 9. Paperback Submission Guidelines \- Amazon KDP, [https\://kdp.amazon.com/help/topic/G201857950](https://kdp.amazon.com/help/topic/G201857950)  
> 10. [https\://uaix.org/en-us/get-started/](https://uaix.org/en-us/get-started/)  
> 11. EPUB 3.3 \- W3C, [https\://www\.w3.org/publishing/epub3/](https://www.w3.org/publishing/epub3/)  
> 12. About \- EPUBCheck \- W3C, [https\://www\.w3.org/publishing/epubcheck/about/](https://www.w3.org/publishing/epubcheck/about/)  
> 13. AI Memory Package Wizard \| Universal Artificial Intelligence Exchange, [https\://uaix.org/en-us/tools/ai-memory-package-wizard/](https://uaix.org/en-us/tools/ai-memory-package-wizard/)  
> 14. Roadmap \| UAIX \| Universal Artificial Intelligence Exchange, [https\://uaix.org/en-us/roadmap/](https://uaix.org/en-us/roadmap/)  
> 15. My proof or author copy has printing errors \- Amazon KDP, [https\://kdp.amazon.com/en\_US/help/topic/GUU6HFZG3BZ5GRTY](https://kdp.amazon.com/en_US/help/topic/GUU6HFZG3BZ5GRTY)  
> 16. epub-specs \| Shared workspace for EPUB 3 specifications., [https\://w3c.github.io/epub-specs/](https://w3c.github.io/epub-specs/)  
> 17. EPUBCheck \- The DAISY Consortium, [https\://daisy.org/activities/projects/epubcheck/](https://daisy.org/activities/projects/epubcheck/)  
> 18. EPUB 3.3 \- W3C, [https\://www\.w3.org/TR/2021/WD-epub-33-20210909/](https://www.w3.org/TR/2021/WD-epub-33-20210909/)  
> 19. EPUB 3 Overview \- W3C, [https\://www\.w3.org/TR/epub-overview-33/](https://www.w3.org/TR/epub-overview-33/)  
> 20. memory-maintenance.uai \| Universal Artificial Intelligence Exchange, [https\://uaix.org/en-us/ai-memory/uai-files/memory-maintenance-uai/](https://uaix.org/en-us/ai-memory/uai-files/memory-maintenance-uai/)