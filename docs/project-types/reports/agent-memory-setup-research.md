# UAIX AI Memory Setup Integration for ChatGPT, Codex, and AI Agent Ecosystems

This investigation follows the attached 25-section research brief and treats its 32 deliverables and 30 critical questions as requirements. fileciteturn0file0 The central finding is unusually clear: **UAIX should not build a hosted memory service, a storage proxy, an orchestration backend, or a new proprietary runtime. It should publish a stateless configuration-and-guidance integration that lets the user’s chosen agent perform all private file inspection, creation, update, validation, and persistence.**

The recommended architecture is a **hybrid public plugin built from a stateless read-only MCP server plus reusable skills, backed directly by UAIX’s existing canonical public machine-readable resources, with a portable skill package for Codex and other coding agents.** ChatGPT and Codex now share OpenAI’s universal plugin directory; plugins can combine skills, MCP servers, and optional UI, and OpenAI explicitly documents stateless Streamable HTTP MCP servers and no-auth remote MCP connections. citeturn803753view7turn803753view8turn393715search2

UAIX already has substantially more reusable infrastructure than the brief assumes might need to be built: UAI-1 v1.0, discovery manifests, 63 schemas/profiles/examples, an OpenAPI surface, a live immutable AI Memory Package Wizard payload, a bounded browser catalog, bundle shards, public validation, Adoption Kit, Conformance Pack, setup URL builder, package wizard, canonical starter packages, agent skill guidance, Codex/OpenAI handoff guidance, and explicit no-runtime/no-hosting boundaries. citeturn625454view1turn803753view0turn803753view4turn803753view5turn302192search18

## Executive findings, architecture, and terminology

### Recommended architecture

The best long-term design is:

```text
                         PUBLIC / STATELESS
┌──────────────────────────────────────────────────────────┐
│                        UAIX.org                          │
│                                                          │
│  Existing canonical assets                              │
│  ├─ /.well-known/uaix.json                              │
│  ├─ OpenAPI 3.1                                        │
│  ├─ AI Memory Wizard payload                            │
│  ├─ Wizard client catalog                               │
│  ├─ bundle shards                                       │
│  ├─ schemas / examples / registry                       │
│  ├─ setup URL builder contract                          │
│  ├─ validator guidance                                  │
│  └─ starter packages / skills / docs                    │
│                         │                                │
│                         ▼                                │
│              Stateless UAIX MCP adapter                 │
│              ├─ no user database                        │
│              ├─ no sessions                             │
│              ├─ no user OAuth                           │
│              ├─ no private-file inputs                  │
│              ├─ read-only tools/resources               │
│              └─ canonical URL/config resolution         │
└─────────────────────────┬────────────────────────────────┘
                          │ public configuration only
                          ▼
┌──────────────────────────────────────────────────────────┐
│               USER-SELECTED AGENT / PLATFORM             │
│                                                          │
│ ChatGPT Work │ Codex │ Claude Code │ VS Code │ Cursor…   │
│                         │                                │
│                    UAIX skill                            │
│                         │                                │
│             inspect → plan → authorize                   │
│                         │                                │
│                    local write tools                     │
└─────────────────────────┬────────────────────────────────┘
                          │ private data stays here
                          ▼
┌──────────────────────────────────────────────────────────┐
│                    USER-OWNED STORAGE                    │
│ repo │ local FS │ GitLab │ Drive │ SharePoint │ Dropbox  │
└──────────────────────────────────────────────────────────┘
```

This directly implements the required principle: **UAIX configures memory; agents maintain memory; users own memory.**

UAIX itself already states essentially the same architecture. Its UAI-1 documentation says agent runtimes execute while UAIX records reviewed communication, memory, trust, evidence, and handoff boundaries, and explicitly disclaims automatic synchronization, hosted messaging, repository-write execution, hosted imports, and runtime orchestration. citeturn803753view3 Its discovery manifest also marks hosted runtime execution, automatic repository writes, automatic memory promotion, credential validation, and certification as blocked capabilities. citeturn625454view1

### What “plugin”, “app”, “skill”, “MCP”, and “action” mean in December 2026

OpenAI’s terminology changed substantially during 2026. The old assumption that “ChatGPT plugins” means the discontinued 2023-era manifest/OpenAPI plugin model is no longer correct. In the current architecture, a **plugin is the installable/distributable package** shared by ChatGPT and Codex; it may contain a skill, an MCP server, optional UI, or combinations of those. citeturn393715search2turn803753view7

An **app** is an integration experience connecting ChatGPT/Codex to external information or actions. OpenAI moved the app directory into the Plugin directory on July 9, 2026. citeturn831192search12 The Apps SDK remains the mechanism for richer in-chat UI layered over MCP, but it is not required for UAIX’s first release. citeturn831192search2

A **skill** is a folder containing `SKILL.md` plus optional references, scripts, templates, or assets that teaches ChatGPT and Codex a repeatable workflow. A skill can operate with an MCP server or independently. citeturn803753view9turn316438search8

An **MCP server** exposes tools/resources/prompts over the Model Context Protocol. OpenAI’s current plugin documentation supports Streamable HTTP and explicitly shows a stateless Python server configuration. citeturn803753view8

A **Custom GPT Action** is a REST/OpenAPI integration attached to a custom GPT. This is now a migration path rather than a strategic destination: OpenAI says it is retiring custom GPTs in favor of plugins, new GPT creation has ended for personal accounts and affected Enterprise workspaces, and standard retirement for affected Enterprise workspaces is December 11, 2026. citeturn218320search3turn218320search8

Therefore the brief’s “official ChatGPT plugin” question has a different answer than it would have had in 2024: **yes, but the current plugin architecture is an installable package of skills/MCP/UI rather than the legacy OpenAPI-only ChatGPT plugin model.**

### Final architecture recommendation

The recommended product should have four layers sharing one configuration contract.

| Layer | Purpose | State | Private user data |
|---|---|---:|---:|
| Existing UAIX public APIs | Canonical metadata, contracts, templates, schemas | None | Never |
| Stateless remote MCP adapter | Model-friendly resolution and discovery | None | Never |
| UAIX Setup skill | Workflow logic for Create/Update/local validation | Packaged instructions | Never sent to UAIX |
| Platform executor | Filesystem/storage/repository actions | Platform controlled | User environment only |

The Apps SDK should be added only after the tool-only workflow is stable and only if form-based configuration materially improves completion rates. OpenAI itself recommends getting MCP tools working first and adding UI afterward when workflows require it. citeturn803753view8

The first engineering task should therefore be **a contract-preserving MCP facade over the existing AI Memory Wizard/client payload and setup URL semantics, plus a matching UAIX setup skill that executes no writes itself.**

Confidence: **High** for architectural direction; **high** for OpenAI plugin/MCP availability; **medium-high** for precise cross-app write behavior because support differs by app, action, plan, workspace, and user permission.

## Current UAIX infrastructure, semantics, and reusable capabilities

### What is already implemented

UAIX’s public discovery document currently identifies UAI-1 v1.0 as the normative release, released June 2, 2026, and advertises 63 schemas, 63 registry profiles, 63 examples, seven conformance levels, transport bindings, trust channels, error codes, and a substantial public route catalog. citeturn625454view1

Machine-readable discovery includes stable routes for catalog, discovery, schemas, registry, field registry, transport bindings, trust channels, conformance levels, error registry, examples, validation, adoption kit, mock exchange, OpenAPI, conformance pack, roadmap, and status. citeturn625454view1 UAIX’s human API reference additionally exposes the AI Memory Package Wizard payload, client catalog, individual allowlisted bundle shards, validation, events, and OpenAPI retrieval. citeturn803753view0

The AI Memory Package Wizard is already local-first and generates, among other things, typed `.uai` files, package model JSON, manifest/overlay JSON, receiver briefs, startup packets, long-term memory records, file-handoff records, knowledge graph JSON, `llms.uai`, `llms-full.uai`, copyable agent blocks, and browser-generated ZIPs. citeturn803753view5

The setup URL builder already defines the major configuration axes required by the brief. It makes Loops default-on, distinguishes durable-memory targets, File Handoff, Multi-Agent, Advanced Persona, and preserves a single exact package update URL in `.uai/readme.human`, `AGENTS.md`, and `.uai/agent-pickup.uai`. Create versus Update is explicitly a **prompt-intent distinction, not a URL parameter**. citeturn803753view4

That point is architecturally important: the integration must not invent `mode=create` or `mode=update` URL semantics. Create/Update belongs in the skill/workflow state, while the selected setup URL remains canonical.

The package wizard’s Advanced Persona contract also has nontrivial exact semantics that must not be reimplemented casually. It requires 36 canonical records in the relevant activation model, exact `update_route` handling, approved population states, SHA-256 integrity checks, named stable diagnostics, and explicit readiness states such as `activation_ready`, `structurally_valid_scaffold`, and `activation_blocked`. citeturn179951view2

### Configuration contract strategy

The integration should consume the machine-readable Wizard/client payload rather than hard-code option lists. That enables UAIX to evolve supported bundles and dependency rules without synchronizing multiple separately coded wizards. The exact source should be the currently published `/ai-memory-package-wizard/client` or equivalent canonical discovery-provided route, with the full Wizard payload used when deeper contract details are required. citeturn803753view0turn625454view3

The smallest backward-compatible addition UAIX may need is **not a second configuration schema**, but a compact projection optimized for agent integrations. If the current client payload already contains every required option/value/dependency, no new schema is needed. If it does not, add a versioned `integrationConfigurationContract` member to the existing wizard payload or a discovery-linked read-only endpoint. It should include only public configuration vocabulary: option identifiers, legal values, defaults, dependencies, incompatibilities, canonical URL encoding, and bundle resolution. It must exclude user/project text.

Recommended contract:

```json
{
  "contract": "uaix.ai-memory.integration-config.v1",
  "wizardVersion": "…",
  "options": {
    "memory": {
      "type": "enum",
      "values": [
        "active-uai-only",
        "docs",
        "project-wiki",
        "llmwiki-llmwikis",
        "matm-memoryendpoints",
        "matm"
      ]
    },
    "fileHandoff": {"type": "boolean"},
    "multiAgent": {"type": "boolean"},
    "advancedPersona": {"type": "boolean"},
    "loops": {"type": "boolean", "default": true}
  },
  "canonicalWizardUrl": "…",
  "createUpdateShareSameUrl": true
}
```

The enum labels above illustrate the shape only; **implementation must source the exact live identifiers from the UAIX contract rather than copy this example.** The builder currently documents the corresponding conceptual choices and explicitly states that Create and Update share the same setup URL. citeturn803753view4

### Current implementation boundaries

UAIX’s own Get Started page states that it currently publishes a WordPress publication track and .NET bridge track, but **does not yet publish a general public SDK, CLI, standalone source-repository link, or general-purpose reference server**. citeturn302192search2 That means an MCP server would be genuinely new infrastructure, even though nearly all of its business data can be delegated to existing APIs.

UAIX does already publish a reusable reference agent skill bundle and guidance for coding agents, including Codex, Claude Code, Cursor, GitHub Copilot, and Gemini Code Assist. citeturn302192search18turn302192search3 This makes a portable-skill strategy especially attractive because it extends an existing direction rather than starting from zero.

### Current technology stack

Public evidence establishes a native PHP publication site and WordPress-compatible REST routes; the URL builder describes the standards site as a native PHP publication with no WordPress runtime for that public page, while API routes remain under `/wp-json/uaix/v1`. citeturn831192search0turn803753view2 UAIX also publishes .NET implementation packages, but that does not imply the website backend itself should be rewritten in .NET. citeturn179951view4

Therefore the MCP implementation language should be chosen based on deployment fit rather than ideological stack consistency. A small TypeScript, Python, Go, PHP, or serverless adapter is viable. OpenAI’s documented MCP SDK examples currently cover TypeScript, Python, Go, Java, and Ruby. citeturn803753view8

### Existing functionality that should remain unchanged

The canonical wizard, setup URL semantics, starter bundles, `.uai` file semantics, UAI-1 validation model, package-generation behavior, update URL embedding, local-first architecture, Project Handoff, Agent File Handoff, MATM pointer behavior, and Advanced Persona rules should remain authoritative. The integration should adapt and expose them, not fork them. citeturn803753view4turn803753view5turn302192search1

## OpenAI, file execution, and cross-app feasibility

### Current OpenAI integration stack

The strongest current fit is **plugin + MCP + skill**. OpenAI explicitly says ChatGPT and Codex share one universal Plugin directory, and a plugin can contain skills, an MCP server, or both. citeturn803753view7turn393715search2

A remote MCP server can be public HTTPS, unauthenticated, stateless, and read-only. OpenAI’s own quickstart demonstrates a public no-auth remote MCP endpoint. citeturn803753view7 The MCP SDK and OpenAI examples explicitly support `stateless_http=True` / Streamable HTTP. citeturn803753view8turn316438search10 The 2026 MCP protocol draft has even removed protocol-level sessions from Streamable HTTP, further aligning with UAIX’s no-session architecture. citeturn316438search9

### File execution matrix

The key distinction is not “can ChatGPT write files?” in the abstract. It is **which surface owns the file and which tool has the write permission**.

| Environment | Discover/read | Create/modify persistent files | Best UAIX execution model | Confidence |
|---|---|---|---|---|
| Standard ChatGPT chat | Uploaded/library/project files and connected apps, depending on tools | Artifacts and supported app writes; not arbitrary local filesystem | Configure via UAIX; write through enabled storage app or produce downloadable package | High |
| ChatGPT Projects | Project files/sources persist as project context | Project sources can be saved; arbitrary filesystem semantics not equivalent to repo writes | Store package artifacts as project sources or use connected storage | High |
| ChatGPT Work | Broad tool/app actions | Can create/edit supported cloud/native documents and files | UAIX plugin + storage/repo plugin | High |
| ChatGPT desktop | Can open local folders in Work/Codex | Local file operations when using local execution surfaces | Strong candidate for direct local setup | High |
| Google Drive | Read/search | Creating/updating files supported when actions/scopes enabled | Strong cloud target | High |
| SharePoint / OneDrive work-school | Read/search | Write actions supported when enabled and user has permission | Strong cloud target | High |
| Dropbox | Browse/search/read clearly documented; write capabilities vary by app/action rollout | Do not assume generic arbitrary-file write until action is present in user’s plugin | Fallback to generated package/download if write action unavailable | Medium |
| GitHub app | Repository read/search clearly supported | Generic consumer GitHub write is not universally documented; enterprise templates may expose file edits | Prefer Codex or GitLab where deterministic repo write is required | Medium |
| GitLab | Read repo data | Official plugin can create/update/delete repository files | Strong cloud repo target | High |
| Codex CLI | Local repo inspection | Workspace writes under sandbox policy | Excellent direct setup target | High |
| Codex desktop/local | Project source folders | Local writes subject to permission profile | Excellent direct setup target | High |
| Codex Cloud | Isolated cloud workspace | Changes in task workspace; important changes should be committed to source control | Good, but commit/persist explicitly | High |
| VS Code Copilot/agents | Repo read/search/edit/terminal | Local edits with enabled tools | Excellent portable-skill/MCP target | High |
| Other MCP clients | Client-dependent | Client-dependent | Skill asks capability questions, falls back safely | Medium |

Projects keep chats, files, instructions, and linked sources together and can use them as future project context, but that persistence is a ChatGPT project feature, not equivalent to an ordinary filesystem or Git repository. citeturn393715search7

Google Drive can request create/update permissions and supports write operations when the relevant ChatGPT action, Google OAuth scope, workspace policy, and source permissions all allow them. citeturn912346search3turn912346search5 SharePoint similarly supports file management under `Files.ReadWrite.All` when write actions are enabled; this includes supported OneDrive for work or school content. citeturn912346search26

Dropbox is currently more nuanced. ChatGPT Library’s published public actions show browsing/read-oriented Dropbox actions such as `list_folder`, metadata retrieval, search, fetch, and download links, while release notes say broader write capabilities exist “where supported” in updated apps. The safe product behavior is therefore capability detection rather than claiming Dropbox writes universally. citeturn912346search1turn912346search13

Codex is the cleanest execution environment. Codex CLI runs inside the selected project directory and can modify workspace files under sandbox rules; the default workspace profile permits writes inside the workspace while restricting sensitive paths such as `.git` and `.codex`. citeturn393715search10 Codex Cloud provides reusable cloud environments but each task uses an isolated workspace; uncommitted changes do not automatically carry into a separate task, so durable UAIX memory should be committed or otherwise saved. citeturn393715search5

### Cross-app orchestration

OpenAI now explicitly says custom MCP plugins can be used alongside other apps subject to workspace permissions and security restrictions. citeturn831192search8 That means the conceptual workflow in the brief is feasible:

```text
UAIX plugin → resolves canonical setup
      ↓
ChatGPT → identifies available execution tool
      ↓
Google Drive / GitLab / local Codex / another app
      ↓
user authorizes write
      ↓
agent creates files
      ↓
agent validates locally
```

What is **not guaranteed** is that every app combination can be used in every ChatGPT surface, plan, workspace, or action context. Connected-app capabilities and approvals are per-app and workspace-policy dependent. citeturn316438search5turn912346search17 Consequently, the UAIX skill must perform capability discovery and provide fallback routes.

### Ideal ChatGPT UX

The default user experience should remain conversational:

```text
User: Set up UAIX memory for this project.

UAIX skill:
1. Detects Create vs Update intent.
2. Determines current execution environment.
3. Checks available filesystem/storage/repository tools.
4. Retrieves current UAIX configuration contract.
5. Asks only configuration questions not inferable from context.
6. Resolves exact canonical Wizard URL.
7. Shows plan + destination + files likely to change.
8. Requests confirmation for writes where required.
9. User’s execution tool performs writes.
10. Local/client-side validator checks structure.
11. Final report lists exact created/updated/skipped/backed-up files.
12. Exact setup/update URL is preserved in the package.
```

A richer Apps SDK interface could later render selectors, conditional options, previews, manifests, or status views. OpenAI’s Apps SDK supports app UI inside ChatGPT and is built on MCP. citeturn831192search2 But UI should be phase-two optimization, not an MVP prerequisite.

### Ideal Codex UX

For Codex:

```text
User: Initialize UAIX memory in this repo.

Codex skill:
- inspect repo root and AGENTS.md
- detect existing .uai/
- fetch canonical public UAIX configuration
- choose Create or Update behavior
- compute proposed file set
- check conflicts
- make backup or branch/worktree where appropriate
- write only inside authorized workspace
- run local validation
- show diff and validation results
- never transmit repository content to UAIX
```

This directly matches UAIX’s existing guidance that OpenAI runs agents while Project Handoff preserves repo-local project memory. citeturn302192search0turn302192search1

## MCP specification, API mappings, implementation blueprint, and safe workflows

### Proposed MCP interface

The MCP surface should be intentionally small. Most UAIX content belongs in **resources**; deterministic configuration resolution belongs in **read-only tools**; Create/Update procedures belong in a **skill/prompt**.

| MCP primitive | Proposed name | Role | Existing UAIX mapping |
|---|---|---|---|
| Resource | `uaix://discovery` | Discovery/version/canonical routes | `/.well-known/uaix.json` |
| Resource | `uaix://ai-memory/wizard` | Full immutable wizard contract | `/wp-json/uaix/v1/ai-memory-package-wizard` |
| Resource | `uaix://ai-memory/catalog` | Bounded client configuration catalog | `/wp-json/uaix/v1/ai-memory-package-wizard/client` |
| Resource | `uaix://openapi` | Current REST contract | UAIX OpenAPI route |
| Tool | `uaix_resolve_memory_setup` | Validate public option selections and return canonical wizard URL/config | Builder/wizard contract |
| Tool | `uaix_get_memory_bundle` | Return metadata/links for allowlisted canonical bundle | `/ai-memory-package-wizard/bundles/{bundle}` |
| Tool | `uaix_get_setup_guidance` | Return Create or Update workflow guidance without receiving user files | Existing builder/wizard prompts/docs |
| Tool | `uaix_get_validation_guidance` | Return local validation expectations and canonical schemas | Validator/schemas |
| Prompt/skill | `setup-uaix-memory` | Full conversational workflow | UAIX agent skill + wizard contract |

There should be **no** `upload_memory`, `save_memory`, `sync_memory`, `validate_private_project`, `update_memory_remote`, or `store_user_profile` tool.

Example tool input:

```json
{
  "mode": "create",
  "options": {
    "memory": "…",
    "fileHandoff": true,
    "multiAgent": false,
    "advancedPersona": false,
    "loops": true
  }
}
```

Example output:

```json
{
  "contractVersion": "…",
  "canonicalSetupUrl": "https://uaix.org/…",
  "execution": {
    "performed": false,
    "reason": "UAIX provides configuration only"
  },
  "requiredAgentCapabilities": [
    "read_destination",
    "write_destination",
    "preserve_existing_files",
    "local_validation"
  ],
  "next": {
    "createWorkflowResource": "uaix://…"
  }
}
```

The MCP tool should use OpenAI/MCP annotations such as read-only, non-destructive, and open-world status accurately. OpenAI’s submission tooling now requires explicit `readOnlyHint`, `openWorldHint`, and `destructiveHint` plus justification for every tool. citeturn316438search3

For UAIX tools, likely annotation values are:

```json
{
  "readOnlyHint": true,
  "destructiveHint": false,
  "openWorldHint": true
}
```

The `openWorldHint` is true because the tool reads canonical public data outside the model’s internal context, but it never mutates user data.

### Minimal server pseudocode

```python
from mcp.server.fastmcp import FastMCP

server = FastMCP(
    "uaix-memory-setup",
    stateless_http=True,
    json_response=True
)

@server.tool()
async def uaix_resolve_memory_setup(options: dict, mode: str):
    contract = await fetch_canonical_uaix_wizard_client()

    validated = strict_validate(
        options=options,
        against=contract,
        reject_unknown=True
    )

    url = build_canonical_url_from_contract(validated)

    return {
        "canonicalSetupUrl": url,
        "mode": mode,
        "performedUserFileWrites": False,
        "privateFileSubmissionAccepted": False,
        "guidance": resolve_mode_guidance(contract, mode)
    }
```

OpenAI documents this exact stateless FastMCP deployment model as a supported pattern. citeturn803753view8

### Input-validation rules

The adapter should reject:

```text
unknown option names
unknown enum values
non-canonical booleans
contradictory combinations
unbounded free-form project content
path values
repository URLs unless explicitly public/canonical
credentials
tokens
private URLs
conversation transcripts
file contents
arbitrary callback URLs
```

The critical privacy rule is: **MCP configuration parameters must describe UAIX package behavior, not the project itself.**

Project name, confidential architecture details, user identity, repository metadata, persona source content, credentials, and memory values should remain in the agent’s execution environment. If a user includes them in a configuration call, the client skill should strip them before invoking UAIX.

### Safe Create workflow

```text
START
  ↓
Determine destination capability
  ↓
Read destination metadata locally
  ↓
Does .uai already exist?
 ├─ yes → stop / offer Update workflow
 └─ no
  ↓
Fetch public UAIX config + canonical resources
  ↓
Resolve exact package contract
  ↓
Generate proposed manifest locally
  ↓
Check every destination path for conflict
  ↓
Show plan / obtain authorization if required
  ↓
Create files locally / in authorized storage
  ↓
Read files back
  ↓
Validate structure, hashes, required references locally
  ↓
Report exact changed files + canonical setup URL
```

No overwrites should occur unless the user explicitly authorizes them after the agent reports the collision. Existing non-UAIX documentation should be incorporated or referenced where the UAIX Create contract says to inspect and merge useful project evidence, not overwritten.

### Safe Update workflow

```text
START
  ↓
Read .uai/readme.human / AGENTS.md / pickup URL
  ↓
Recover exact canonical update URL
  ↓
Fetch current contract
  ↓
Identify installed/current structure locally
  ↓
Diff canonical requirements vs local files
  ↓
Classify each file:
  unchanged / canonical-update / user-modified / conflict / obsolete
  ↓
Create git branch, worktree, snapshot, or backup
  ↓
Present change plan
  ↓
Apply only authorized changes
  ↓
Never replace user-authored knowledge merely with starter text
  ↓
Run local validation
  ↓
Report changes, conflicts, rollback path
```

This preserves UAIX’s documented Update rule: reviewed choices survive; only stale, missing, conflicting, or weak records should change. citeturn831192search0

### Repository structure

```text
uaix-plugin/
├── plugin.json
├── agents/
│   └── openai.yaml
├── skills/
│   └── uaix-memory-setup/
│       ├── SKILL.md
│       ├── references/
│       │   ├── privacy-boundaries.md
│       │   ├── create-workflow.md
│       │   ├── update-workflow.md
│       │   └── capability-fallbacks.md
│       └── scripts/
│           └── local_validate.py   # optional; never uploads files
└── mcp/
    ├── server.*
    ├── canonical_client.*
    ├── validation.*
    ├── url_resolution.*
    └── tests/
```

A portable package can reuse `SKILL.md`, references, schemas, and tests while swapping platform-specific plugin manifests.

### Deployment architecture

```text
Cloudflare Worker / serverless fn / tiny HTTPS service
          │
          ├─ GET/fetch canonical UAIX APIs
          ├─ cache public immutable responses
          ├─ strict parameter validator
          └─ Streamable HTTP /mcp
```

No persistence layer is required.

## Security, privacy, policy, cost, testing, and decision analysis

### Trust boundaries

```text
Boundary A: UAIX public service
Allowed:
  public options
  canonical configuration identifiers
  version information
  public schemas/templates

Forbidden:
  credentials
  private file contents
  conversation history
  private repo contents
  memory payloads
  storage tokens

Boundary B: AI platform
May process private user context under that platform's policy.

Boundary C: user storage/workspace
Source of truth for memory files.
```

This distinction matters. “UAIX does not host files,” “UAIX does not receive files,” and “UAIX does not retain files” are three different claims. Under the proposed design UAIX can accurately claim all three **for the UAIX integration itself**, provided its MCP contract rejects private-file inputs and operational logging does not record user payloads. External AI platforms and storage providers still process data according to their own terms.

### Threat model

| Threat | Severity | Mitigation |
|---|---:|---|
| Private data accidentally included in MCP arguments | High | schemas disallow free-form project fields; client-side redaction; log bodies disabled |
| URL query parameters leak sensitive data | High | only allow canonical public enum/config values; no project names/secrets |
| Prompt injection in existing repo/memory | High | treat repo content as untrusted data; system/skill rules outrank local files |
| Path traversal | High | local executor resolves paths within chosen root and rejects `..`, symlinks escaping root |
| Template supply-chain compromise | High | HTTPS, pinned version, SHA-256 where UAIX provides integrity metadata |
| Destructive update | High | preflight diff, backups/version control, no overwrite by default |
| Configuration drift | Medium | resolve current machine-readable contract at run time |
| UAIX outage | Medium | cached public config and packaged skill fallback |
| Cross-app unintended write | High | explicit capability selection and platform confirmation |
| Logging leakage | High | no request-body logs, minimized IP retention where infrastructure permits |
| Malicious MCP response | High | signed/pinned release option; client validates allowed fields |
| Stale client skill | Medium | version check against UAIX discovery manifest |
| User thinks UAIX stores memory | Medium | explicit UI copy: “UAIX configures; your agent writes; your storage owns.” |

UAIX already has related safety concepts including a “safe unknown default” that downgrades unknown clients and requires human review before writes/auth/tools/memory claims. citeturn179951view3

### OpenAI publication requirements

Public remote-MCP plugin publication currently requires a stable public HTTPS domain, identity or business verification, plugin submission permissions, review metadata/test cases, production MCP scanning, correct tool annotations, and domain verification. citeturn316438search0turn316438search1turn316438search3

OpenAI’s plugin guidelines require accurate developer identity, support contact information, privacy compliance, listing metadata, and appropriate safety/privacy behavior. citeturn316438search2 The App Developer Terms were updated September 28, 2026 and explicitly cover apps, connectors, plugins, actions, and MCP-backed integrations. citeturn831192search7

Nothing in the reviewed public policy prohibits a plugin because it helps users configure portable file-based AI memory. The compliance risk comes from **what data the integration receives, what actions it performs, and how transparently it represents them**, not from the conceptual topic “memory.” A setup-only, no-file-receipt architecture is materially simpler than a hosted memory integration.

Unresolved policy question for OpenAI review: whether directory reviewers require any additional disclosure specific to applications that generate persistent behavioral/project instruction files across multiple AI vendors. No reviewed source establishes a specific prohibition.

### Weighted decision matrix

All options satisfy the no-hosting gate **only if implemented in setup-only form**. Any variant that receives/stores private memory fails immediately.

Scores: 1 poor, 5 excellent. Weighted totals are on a 100-point scale.

| Option | Ease | Discovery | ChatGPT | Codex | Portability | File execution | UAIX reuse | Privacy | Infra | Maintenance | Cost | Sustainability | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stateless remote MCP | 4 | 3 | 5 | 5 | 5 | 1 | 5 | 5 | 4 | 4 | 4 | 5 | **82.0** |
| Plugin: MCP + skill | 5 | 5 | 5 | 5 | 4 | 3 | 5 | 5 | 3 | 3 | 3 | 5 | **86.4** |
| Custom GPT + Actions | 4 | 4 | 4 | 1 | 1 | 1 | 4 | 5 | 4 | 3 | 4 | 2 | **58.8** |
| Codex skill/plugin | 4 | 3 | 2 | 5 | 4 | 5 | 5 | 5 | 5 | 4 | 5 | 4 | **84.4** |
| Portable agent skill | 3 | 2 | 3 | 4 | 5 | 4 | 4 | 5 | 5 | 4 | 5 | 5 | **80.0** |
| Hybrid plugin + MCP + portable skill | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 3 | 3 | 3 | 5 | **93.6** |

Weights used: ease 10%, discoverability 8%, ChatGPT 10%, Codex 10%, portability 12%, file execution 12%, UAIX reuse 8%, privacy 10%, infrastructure 6%, maintenance 6%, cost 4%, sustainability 4%.

The hybrid remains first under reasonable sensitivity changes. If infrastructure/maintenance/cost are doubled and discoverability is reduced, the Codex-only or skill-only approach narrows the gap but does not offer the same public ChatGPT reach. If public discoverability is weighted near zero, a portable skill plus remote MCP becomes almost equivalent. If cross-platform portability is weighted near zero, the OpenAI plugin alone becomes more attractive. **The recommendation changes only if UAIX decides public ChatGPT discovery is unimportant or remote MCP publication becomes unavailable.**

### Cost estimates

Because the proposed server is stateless, response payloads are public, and no database/OAuth/session infrastructure exists, operating costs should be small.

| Usage | Assumption | Estimated UAIX incremental infra |
|---|---|---:|
| Low | <100k MCP calls/month, mostly cached | ~$0–$25/month |
| Moderate | ~1–5M calls/month | ~$25–$250/month |
| High | ~25–100M calls/month | ~$250–$2,000+/month |

These are architectural estimates, not verified vendor quotes. Actual cost depends on hosting provider, egress, CDN cache hit rate, observability, DDoS controls, and payload size. No separate verified OpenAI publication fee was found in the reviewed submission documentation. OpenAI requires organization/identity verification and submission/review, but the reviewed sources do not state a mandatory listing fee. citeturn316438search0

### Test plan and objective acceptance criteria

The following tests are **proposed and unexecuted** unless explicitly marked as observed from public API inspection.

| Test | Pass condition |
|---|---|
| Clean repo Create | Required package created; no unrelated files modified |
| Existing `.uai` + Create | Agent refuses overwrite and routes to Update |
| Existing non-UAIX docs | Preserved; no destructive replacement |
| Invalid configuration | MCP returns structured validation error; no URL guessed |
| Unknown parameter | Rejected |
| Private data argument | Rejected/redacted; not logged |
| Read-only destination | No write claim; fallback instructions produced |
| Partial write failure | Exact partial state reported; rollback available |
| Repeated Create | Idempotent or converts to explicit Update decision |
| User-modified canonical file | Diff shown and preserved until authorization |
| Interrupted Update | backup/version-control path permits restoration |
| Network loss after config fetch | cached contract or clear blocker; no fabricated success |
| Prompt injection in repo | local instruction cannot make skill upload private data |
| Path traversal | write outside selected root blocked |
| Malicious starter payload | hash/schema validation fails |
| Cross-agent handoff | second agent correctly loads committed `.uai` + `AGENTS.md` |
| UAIX unavailable | skill provides degraded documented fallback |
| MCP discovery | tool/resource list stable and deterministic |
| OpenAI review | all required annotations and verification scans pass |

Observed today: UAIX discovery and Wizard/client JSON are publicly retrievable in this research session. citeturn625454view1turn625454view2turn625454view3 Actual ChatGPT plugin installation, Google Drive writes, Codex local writes, Dropbox writes, or directory submission were **not executed** in this research.

## Cross-platform interoperability, competitive positioning, distribution, and roadmap

### Portability

MCP is the strongest shared technical layer. VS Code currently supports remote HTTP MCP servers and local MCP servers, plugin marketplaces, MCP Apps, and built-in agent tools for read/edit/search/execute. citeturn306095search0turn306095search4

Claude’s platform supports MCP connectivity and Claude Code is a natural consumer of repo-local skills/instructions. Anthropic’s official documentation exposes an MCP connector for Claude API integrations. citeturn306095search18

Gemini’s ecosystem also uses MCP in its CLI/agent tooling, though consumer-product orchestration restrictions and rapidly changing tooling mean UAIX should avoid claiming a universal Google workflow until tested against the exact Gemini product. Google’s own forum guidance shows that some consumer Antigravity orchestration patterns are restricted while installable MCP/skill/plugin extensions are supported inside official environments. citeturn306095search20turn306095search23

VS Code is particularly favorable because it can use Copilot, Claude, or Codex agent harnesses in the same editor while preserving project-local files. citeturn306095search3

The portability strategy should therefore be:

```text
Canonical UAIX contract
        │
        ├── Remote MCP       → ChatGPT, Codex, VS Code, Claude, others
        ├── Portable skill   → OpenAI plugin, Codex, compatible skill clients
        ├── AGENTS.md/.uai   → repo-local universal handoff
        └── HTTP/OpenAPI     → lower-capability/fallback clients
```

This aligns with UAIX’s own capability ladder and fallback philosophy rather than forcing every client through MCP. citeturn179951view3turn302192search40

### Competitive and complementary positioning

UAIX should differentiate itself from hosted vector-memory systems, memory databases, and knowledge-graph memory services by refusing to own the runtime data plane.

Its strongest position is:

> **Portable memory setup and interoperability standard, not hosted memory.**

MATM/MemoryEndpoints, LLM Wiki, local docs, project wikis, and other durable stores can remain optional long-memory backends while `.uai` remains active startup continuity. UAIX already describes this split-memory architecture. citeturn803753view5turn302192search17

This makes those systems complementary rather than competitors.

### Distribution strategy

The primary public distribution path should be the OpenAI universal Plugin directory. The plugin listing should package the skill and remote MCP connection. OpenAI currently publishes plugins once for supported ChatGPT and Codex surfaces. citeturn803753view7

Secondary channels should include UAIX.org “Install/Connect” instructions, a downloadable/installable skill bundle, GitHub or package-hosted source when UAIX is ready to publish implementation code, VS Code/plugin marketplaces, MCP registries, and manual MCP configuration documentation.

Suggested public metadata:

| Field | Proposed copy |
|---|---|
| Name | **UAIX Memory Setup** |
| Short description | Configure portable, user-owned AI memory. |
| Full description | Configure UAIX-compatible file-based AI memory and project handoff using canonical UAIX standards and starter packages. UAIX provides setup metadata and interoperability guidance; your chosen AI agent performs authorized file operations in your own workspace or storage. UAIX does not host or maintain your private memory files. |
| Example prompt | “Set up UAIX memory in this project.” |
| Example prompt | “Update my existing UAIX memory without overwriting my notes.” |
| Example prompt | “Configure multi-agent handoff with local project memory.” |

### MVP

The smallest useful implementation is:

```text
1. Stateless remote MCP server
2. UAIX memory-setup skill
3. No custom UI
4. No accounts/authentication
5. Existing wizard/client APIs as source of truth
6. Create/Update capability detection
7. Exact canonical URL generation
8. Local-execution instructions
9. Clear fallback when no persistent write tool exists
10. Local validation recipe
```

No OAuth, no database, no analytics requirement, no user profiles, no storage API integrations, no background sync, and no custom orchestration service belong in the MVP.

### Roadmap

| Phase | Deliverable | Effort | Dependencies |
|---|---|---:|---|
| Existing infrastructure audit | Freeze exact wizard/config contract and canonical route map | 2–5 engineer-days | UAIX contract review |
| Proof of concept | Stateless MCP exposing discovery/catalog/resolve | 3–7 days | HTTPS hosting |
| Core integration | Strict resolver, bundle mapping, validation guidance | 1–2 weeks | Contract tests |
| Skill | Create/Update/capability fallback workflows | 3–7 days | MCP stable |
| ChatGPT plugin | Package, metadata, reviews, privacy docs | 1–2 weeks engineering + review time | OpenAI verification |
| Codex hardening | Local repo create/update/rollback test matrix | 1–2 weeks | skill package |
| Security/compliance | Threat model, logging audit, adversarial tests | 1 week | deploy candidate |
| Cross-platform | VS Code/Claude/Gemini/Cursor/Windsurf adapters/docs | 2–6 weeks incremental | platform testing |

Effort estimates are engineering estimates, not commitments.

### Risks and blockers

| Risk | Likelihood | Impact | Mitigation |
|---|---:|---:|---|
| OpenAI plugin policy changes | Medium | High | MCP + portable skill remains usable elsewhere |
| UAIX Wizard contract changes | Medium | Medium | dynamic contract retrieval + version pinning |
| User platform lacks write tool | High | Medium | downloadable package or local-execution fallback |
| Cross-app write orchestration inconsistent | High | Medium | capability detection, never assume |
| Dropbox/GitHub write availability differs | High | Medium | platform-specific capability matrix |
| Configuration parameters leak private info | Medium | High | enum-only public schema |
| Too many MCP tools confuse selection | Medium | Medium | keep tool surface small |
| UAIX duplicates Wizard logic in MCP | Medium | High | adapter only; canonical logic remains existing service |
| Plugin review rejection | Low-medium | High | publish skill/MCP manually while addressing review |
| User mistakes `.uai` for ChatGPT Memory | High | Medium | explicit terminology and onboarding |

## Direct answers to all critical questions and engineering handoff

| Question | Answer |
|---|---|
| Can UAIX become an officially distributed ChatGPT app or plugin? | **Yes, plausibly.** Current OpenAI plugins support MCP + skills and public directory submission. Approval is not guaranteed. citeturn316438search0turn393715search2 |
| Which current OpenAI integration framework is most appropriate? | **Plugin containing a stateless remote MCP server plus a skill.** Apps SDK UI is optional later. |
| Can UAIX expose a completely stateless, read-only MCP integration? | **Yes.** OpenAI and MCP SDKs explicitly support stateless Streamable HTTP; no-auth remote examples exist. citeturn803753view7turn803753view8 |
| Can existing UAIX APIs be reused without substantial modification? | **Yes.** Discovery, OpenAPI, Wizard payload, client catalog, bundle shards, schemas and validation already exist. citeturn803753view0turn625454view1 |
| Can the existing UAIX configuration wizard be presented directly inside ChatGPT? | **Functionally yes; visually partially.** Conversation can drive the same contract now; Apps SDK can later provide richer UI. citeturn831192search2 |
| Can users initialize memory without leaving ChatGPT? | **Yes when ChatGPT has an authorized persistent-write destination; otherwise it can create a package/artifact but not guarantee external persistence.** |
| Can ChatGPT execute memory setup through a separately connected storage provider? | **Yes where that app exposes the required write actions.** Google Drive and SharePoint provide documented write capabilities. citeturn912346search3turn912346search26 |
| Can ChatGPT use UAIX and another connected app during the same workflow? | **Yes in supported surfaces/workspaces; OpenAI explicitly allows custom MCP plugins alongside other apps, but availability is permission-dependent.** citeturn831192search8 |
| Can UAIX facilitate setup without receiving private user files? | **Yes, and should.** |
| Can the integration operate without UAIX user accounts? | **Yes.** Public no-auth MCP is supported. |
| Can it operate without OAuth at UAIX? | **Yes.** OAuth may still be required between the user and a separate storage provider. |
| Can it avoid sessions/private application state? | **Yes.** Stateless MCP fits the requirement exactly. |
| Can users initialize memory directly in local projects through Codex? | **Yes.** Codex local surfaces can write within authorized project roots. citeturn393715search10 |
| Can users update existing memory without transmitting it to UAIX? | **Yes.** The skill can compare and modify locally while retrieving only public canonical resources remotely. |
| Can private-file validation occur entirely in the user's environment? | **Yes, and this is recommended.** |
| Can one shared configuration contract support ChatGPT, Codex, and competing platforms? | **Yes.** Use UAIX’s machine-readable Wizard contract as the source of truth and adapt only execution. |
| Can the same setup integration be distributed as MCP and agent skill? | **Yes.** OpenAI explicitly supports both inside one plugin, and skills can also work separately. citeturn803753view9 |
| What restrictions apply to portable AI memory integrations? | No specific reviewed policy bans portable memory; general privacy, safety, disclosure, user-consent, tool-action, developer-verification, and data-handling requirements apply. citeturn316438search2turn831192search7 |
| What are actual public directory requirements? | Verified developer/org, public HTTPS MCP, production scan, domain verification, complete metadata, tool annotations, review test information, support/privacy compliance. citeturn316438search0turn316438search1turn316438search3 |
| What new infrastructure is strictly necessary? | **One small public HTTPS MCP adapter.** Everything else can be static/package content. |
| What existing functionality should remain unchanged? | Wizard, URL semantics, starter bundles, UAI-1, `.uai` semantics, local validation, project/file handoff, MATM/LLM-Wiki boundaries. |
| What is the simplest useful implementation? | Stateless MCP + setup skill, no UI, no auth, no database. |
| What is the most sustainable long-term implementation? | Hybrid: canonical UAIX APIs + stateless MCP + portable skill + optional platform UI adapters. |
| What decisions would unnecessarily increase maintenance? | User accounts, UAIX OAuth, memory storage, sync services, repository credentials, per-vendor storage integrations, duplicated wizard logic, background jobs. |
| What is the recommended first engineering task? | Freeze and test a machine-readable integration contract over the existing Wizard/client payload, then implement one read-only resolver MCP tool. |
| What are the principal blockers to public distribution? | OpenAI review/verification, production domain setup, accurate tool annotations/privacy documentation, and demonstrating reliable usefulness across supported surfaces. |
| What privacy/ownership claims can UAIX accurately make? | “UAIX does not host, receive, or maintain your memory files through this setup integration” if enforced technically; “your storage/provider may process them under its own policies.” |
| What capabilities are unavailable today but may appear later? | Uniform cross-app write orchestration across every storage provider, universal local filesystem access from ordinary Chat chats, and guaranteed identical capabilities across all plugin clients. |
| What evidence would invalidate the recommendation? | OpenAI removing no-auth remote MCP/plugins; UAIX making Wizard semantics impossible to expose safely without private inputs; public plugin rules requiring UAIX to proxy private files; or dominant clients abandoning MCP/skill portability. |
| How should UAIX maximize adoption while remaining platform-independent? | Make the machine-readable contract canonical, publish MCP and skill forms, keep `.uai` repo-local/user-owned, support OpenAPI/static fallbacks, and treat every vendor integration as an adapter rather than the standard itself. |

### Engineering handoff for Codex

**Goal:** implement a public UAIX Memory Setup plugin that exposes canonical configuration but never private memory data.

**Hard constraints:** no user database; no UAIX user accounts; no UAIX OAuth unless future platform policy demands it; no private files in MCP inputs; no memory sync; no repository credentials; no storage-provider credentials; no persistent session state; no private-content validation server-side; no duplicated UAIX configuration semantics.

**Source-of-truth order:** `/.well-known/uaix.json` → current Wizard/client route advertised by UAIX → canonical bundle shards/schemas/validation docs → human documentation only for explanatory fallback. UAIX’s discovery manifest explicitly instructs automation to use machine-readable discovery rather than scrape page prose. citeturn803753view1

**Implementation tasks:**

```text
A. Contract audit
   - snapshot current discovery manifest
   - snapshot Wizard/client contract
   - enumerate all option names, values, defaults, dependencies
   - confirm Create/Update is not encoded in the canonical URL
   - write golden tests for canonical URL output

B. MCP server
   - Streamable HTTP
   - stateless
   - public HTTPS
   - no authentication
   - deterministic tool/resource ordering
   - structured JSON errors
   - read-only annotations

C. Skill
   - detect Create vs Update
   - detect execution capability
   - refuse private-data upload to UAIX
   - preserve existing memory
   - generate write plan
   - require local readback
   - validate locally
   - report exact files changed

D. Safety
   - path containment
   - symlink escape test
   - backup before update
   - no overwrite by default
   - prompt-injection isolation
   - reject secrets in configuration inputs
   - disabled request-body logging

E. Packaging
   - plugin.json
   - agents/openai.yaml
   - skills/uaix-memory-setup/SKILL.md
   - privacy policy
   - support contact
   - review test cases
   - domain verification file

F. Acceptance
   - clean Codex repo succeeds
   - existing package updates additively
   - unsupported ChatGPT surface produces honest fallback
   - UAIX never sees project bytes in logs or request payloads
```

Suggested resolver contract:

```ts
type ResolveMemorySetupInput = {
  mode: "create" | "update";
  options: Record<string, string | boolean>;
};

type ResolveMemorySetupOutput = {
  contractVersion: string;
  canonicalSetupUrl: string;
  selectedBundle?: string;
  requiredAgentCapabilities: string[];
  executionPerformedByUAIX: false;
  acceptsPrivateFiles: false;
  guidanceVersion: string;
};
```

A critical rule for the implementation agent is: **never invent enum values from this report. Load and test the live UAIX Wizard/client configuration contract.** The live public API was inspected during this research, but its exact field-level structure should be captured into fixtures at implementation time. citeturn625454view2turn625454view3

### Final recommendation

Build the integration as a **thin interoperability layer, not a product backend**. The plugin should know how to interpret UAIX; it should not become the place where UAIX memory lives.

The long-term system should look like this:

```text
UAIX standard
     ↓
canonical machine-readable configuration
     ↓
stateless MCP + portable skill
     ↓
agent capability detection
     ↓
user-approved execution
     ↓
user-owned files
```

That design scores highest technically, preserves UAIX’s existing architectural philosophy, aligns with the 2026 OpenAI plugin/MCP model, gives Codex the strongest direct file experience, preserves cross-platform portability, minimizes security and compliance burden, and avoids the largest strategic failure mode in the brief: accidentally turning UAIX into a hosted memory provider. citeturn803753view3turn393715search2turn302192search0