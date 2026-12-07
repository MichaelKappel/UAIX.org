# UAIX.org — 2026.12.06.18 clean root deployment

Complete native PHP document-root package, not an overlay. The ZIP includes protected project memory and reports; never serve or leave the ZIP publicly downloadable. Extract all contents, including hidden files. Do not delete parent hosting configuration, certificates, mail, server-managed directories, or unrepresented live data. Back up current document root outside public access and reconcile any newer .uai memory and reports before replacing. Prefer a staged empty root and atomic document-root switch; never remove the live copy before confirming rollback and staging. If staging cannot switch roots, take the site offline while replacing contents. Do not rely on file overwrite to remove obsolete files.

Hosting contract: Apache 2.4 with mod_rewrite, mod_headers, mod_mime, mod_dir; AllowOverride AuthConfig FileInfo Indexes Options (or equivalent virtual host rules); compatible PHP (locally tested 8.4). Preserve host/HTTPS/ACME configuration. Provision `.uaix-runtime/var/cache/` writable by the actual PHP process only (owner/group and minimal permissions; no broad 0777). Alternatively use an explicitly configured private writable API_RATE_LIMIT_FILE. Keep application and memory read-only to the public web process wherever feasible. Runtime/cache state is not required from the former site; do not restore stale cache. If custom hosting uses external environment variables or data, keep them and confirm settings. No database import supplied or required for tested native public routes.

Before exposing private data, install server-level protections and verify harmless fixtures (GET and HEAD for .uai, nested .uai, standalone .uai, report paths, runtime, deployment ZIP). Denied means no private bytes, not a login page with a 200 response. Verify public homepage, localized setup tools, public downloads and API. Purge old public report/cache copies where authorized. Check CDN and alternate hosts; verify again after cutover. Remove the uploaded ZIP from hosting storage or move it outside the public root. Do not assume .htaccess applies on Nginx/IIS or when AllowOverride is disabled. Stop if denied paths leak. Full production parity and any custom host dependencies are owner-side checks.

The new local read-only book-memory audit is available in the public downloads directory; it contains generic code only. It does not migrate Eviulon or generate a new canonical .uaix contract. Existing starter archives remain unchanged.


## Setup visibility correction

After deployment, purge CDN and host page/asset caches, then hard refresh the Setup URL Builder. Confirm footer deployment 2026.12.06.18 and the visible first fieldset with 43 choices. Select Writing a book, add Publishing and Research, choose code scope, and verify the generated URL and prompt. The pending initialization warning must disappear. If the footer is old, check the document root, OPcache and caches; if the warning remains, check browser console and Network requests for current project scripts. Do not use output until initialized. Book-specific planning remains advisory; canonical starter packages unchanged.


## Project member research intake

Six reports and integrated strategy live in docs/project-types/reports/project-members/ (private, denied by root and nested rules). Full original Markdown and navigable HTML are retained on demand. Public strategy guide is intentionally summary only. The English advisory Add Role Type and Existing Project Work Prompt pages are implemented; no membership mutation or runtime launch.

## Source-controlled role memory pilot

Open /docs/project-types/project-member-setup.html to generate a role attachment plan, and /docs/project-types/existing-project-work-prompt.html to generate a scoped role-specific work prompt. Both are local browser tools. The latter reads no project files and launches no agents. Receiver must validate existing Multi-Agent state, approved role/version/binding, scope and current checkout before action. Initial setup remains role-neutral. Share reviewed .uai files through authorized private source control; do not commit secrets. Canonical membership schema, apply tooling and actual receiver/runtime acceptance are still pending.

## Missing-role recovery

Every generated work prompt includes the fixed public Add Role Type URL. If the requested role is absent, pause role-dependent work, prepare a reviewed additive setup update, and resume only after current checkout and actual authority are verified. No automatic role installation, enrollment or permission grants. Stale or denied roles need reconciliation, not duplicates. No private values are passed in the setup URL.

## New role-memory pilot

Open /docs/project-types/project-member-setup.html to download a private role proposal JSON. The local guide /docs/project-types/role-memory-pilot.html and public tool /downloads/uaix-role-memory-pilot-v1.zip describe an optional noncanonical registry. Owner must explicitly confirm existing Multi-Agent setting and adopt this pilot; no independent verification of setting or authority. Preview is read-only. Apply uses exact reviewed state/token and writes only the pilot role registry in a trusted serialized checkout, with temporary staging. Existing incompatible membership owners are rejected. Reconcile existing root index/integrity projections before approved commit. Resolve reads stored role; missing role returns setup URL. No member enrollment, agent runtime, automatic push, canonical starter change, or Eviulon migration. Full network browser and production testing remain pending.

## Engine-neutral discovery

The public discovery catalog /agent-discovery.json and supplemental sitemap /sitemap-project-tools.xml are included. The root sitemap includes the supplemental sitemap and reviewed canonical locale URLs; 13 public guide/tool pages include matching HTML summaries, metadata and JSON-LD. The public guide is /docs/project-types/agent-discovery.html. The full private strategy is in docs/project-types/reports/engine-neutral-discovery.html, linked from 11 typed memory records. Existing public crawling/training behavior unchanged; private robots exclusions supplement real Apache deny rules. Verify public routes and denied private routes after deploy, purge caches as needed, then optionally submit the sitemap to chosen providers. No IndexNow submission or external accounts configured; bounded AG-UI public-answer pilot implemented; bounded modern MCP pilot implemented; A2A/WebMCP remain pending. Full production, full-site crawl, browser and source generator parity remain pending.


## Authoritative public answers and evaluation

The public answer hub /docs/project-types/authoritative-answers.html and /public-answers.json contain 18 curated English answers. The private release folder contains benchmark.json (36 cases), evaluate.py (manual templates and scoring), render-answers.py (regenerate visible answer hub), and index_plan.py (review-only candidate delta for supplemental HTML). No external calls or submissions are made by these utilities. Run evaluate.py template --provider NAME --surface SURFACE --run-id ID /path/to/private-observations.json; record actual dated evidence, then evaluate.py score /path/to/private-observations.json. Do not commit sensitive transcripts or fabricate results. Review indexnow-review-plan.json; verify live canonical URLs and actual changes before an owner-configured optional IndexNow submission. No key supplied. Bounded AG-UI and modern MCP public-knowledge adapters are implemented. This release includes a .uaix-runtime/var/cache/.keep file so the cache directory is retained during extraction; provision minimum write permissions to the cache directory for PHP. The website package is a full replacement root; keep the ZIP itself private, preserve live data, and verify privacy after deployment.


## AG-UI public answer pilot

POST /api/ag-ui/v1/run, guide /docs/project-types/ag-ui-public-answer.html. Use exact public answer ID and one text user message. Do not send private project context. No external tools or project writes. The native PHP process must have minimum write access to the protected runtime cache, not the whole site. Configure upstream body size, concurrency/rate controls and SSE buffering/timeouts for this route; test public TLS and proxy behavior. The application limits peer IP to 120 requests/minute, does not trust forwarded headers, and fails closed if limiter storage is unavailable. Do not log request bodies, commit runtime cache, or upload deployment ZIP into public serving space. Production may use proxy peer addresses sharing quota; configure verified trusted proxy policy separately. Test by POST with Content-Type application/json and Accept text/event-stream. Confirm valid RUN_STARTED, STATE_SNAPSHOT, message triad and RUN_FINISHED. A dropped stream is not success. Guide browser demo requires same https://uaix.org origin. No official schema suite, SDK or production verification performed.


## MCP 2026-07-28 reference pilot

POST /api/mcp. Read /docs/project-types/mcp-public-knowledge.html for request and exact HTTP headers. Each modern request is independent. No legacy initialize, ping, session or GET event stream. Only public lookup/list and fixed resource. No private project context, credentials, or project writes. Confirm server/discover returns supportedVersions 2026-07-28; tools/list returns exactly two tools; resources/read on public-answers.json returns the reviewed registry; private URI denied. Verify actual hosting origin, TLS, proxy, limits and cache permissions. Both endpoints use protected cache; do not log bodies or commit runtime state. Local test suite only, no official schema/SDK or production verification. Do not deploy ZIP in public filesystem.
