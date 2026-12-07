# Implement UAIX AI Memory Setup Integration for ChatGPT, Codex, and Other AI Agents

## 1. Mission

You are the lead software engineering agent responsible for designing, implementing, testing, documenting, and preparing the UAIX AI Memory Setup integration for public distribution.

Read the accompanying research report, **UAIX AI Memory Setup Integration for ChatGPT, Codex, and AI Agent Ecosystems**, in its entirety before beginning implementation.

The report provides architectural recommendations, research findings, implementation guidance, security requirements, proposed interfaces, and a recommended roadmap.

Your assignment is to turn this research into a functional, maintainable, production-quality implementation within the existing UAIX ecosystem.

Do not simply summarize the report, repeat the research, or produce a hypothetical implementation plan. Inspect the existing implementation, resolve technical uncertainties, make appropriate engineering decisions, write the necessary code, execute tests, and deliver working components.

## 2. Primary objective

Make the existing UAIX AI Memory setup capabilities directly accessible through ChatGPT, Codex, and other compatible AI agents.

A user should ultimately be able to say:

- "Set up UAIX memory for me."
- "Create persistent AI memory for this project."
- "Initialize UAIX memory in this repository."
- "Set up AI memory using my connected Dropbox account."
- "Update my existing UAIX memory."
- "Enable multi-agent handoff."
- "Add long-term memory to my project."
- "Configure an advanced AI persona."
- "Set up an LLM Wiki alongside my active AI memory."

The agent should guide the user through the existing UAIX configuration process conversationally and, where its environment permits, execute the setup directly.

Users should not ordinarily need to manually navigate UAIX.org, download starter templates, construct setup URLs, understand configuration parameters, or assemble memory packages themselves.

The integration should make existing UAIX functionality easier to discover and use without creating a separate AI memory system.

## 3. Fundamental architectural principle

**UAIX configures memory. Agents maintain memory. Users own memory.**

This principle is mandatory and must govern every architectural and implementation decision.

UAIX provides:

- Open standards and specifications.
- Canonical configuration contracts.
- Public schemas.
- Starter packages and templates.
- Setup instructions.
- Validation guidance.
- Interoperability resources.
- Configuration resolution.
- Agent skills.

The user's AI agent is responsible for:

- Inspecting the user's environment.
- Understanding the user's requirements.
- Reading existing project documentation.
- Creating memory files.
- Updating existing memory.
- Preserving user-authored knowledge.
- Performing authorized file operations.
- Validating generated files.
- Maintaining memory during future interactions.

The user's selected environment remains responsible for storing the files.

UAIX must not become an intermediary for ongoing memory operations.

## 4. Non-negotiable architectural constraints

Do not introduce:

- A hosted AI memory service.
- A centralized memory database.
- User memory file storage.
- User project file storage.
- Conversation history collection.
- User profiles or personal knowledge databases.
- UAIX user accounts.
- UAIX-specific OAuth authentication for public setup resources.
- Storage-provider credential management.
- Repository credential management.
- Persistent user sessions.
- Background synchronization.
- Remote memory maintenance.
- Private-file processing services.
- Agent runtime orchestration.
- A proprietary memory format.
- A replacement for existing UAIX configuration tools.
- Unnecessary infrastructure or dependencies.

Private memory files, repository contents, personal information, credentials, conversation histories, and project-specific information must not be transmitted to UAIX as part of this integration.

Where users choose external storage providers or AI platforms, those providers may process information according to their own permissions and policies. UAIX must remain outside that data-processing path.

If an external platform imposes a requirement that conflicts with these architectural constraints, document the conflict and seek an alternative. Do not silently weaken the constraints.

## 5. Recommended architecture

Use the research report's hybrid architecture as the starting point:

1. Existing canonical UAIX APIs and machine-readable resources.
2. A stateless, read-only remote MCP server.
3. A reusable UAIX AI Memory Setup agent skill.
4. An OpenAI plugin package targeting ChatGPT and Codex.
5. A platform-independent distribution of the same skill.
6. Optional interactive interfaces in later releases.

Conceptually:

```text
Existing UAIX Standards and APIs
                |
                v
Canonical Configuration Contract
                |
                v
     Stateless UAIX MCP Server
                |
                v
   UAIX AI Memory Setup Skill
                |
                v
 ChatGPT / Codex / Other AI Agents
                |
                v
 Authorized Agent File Operations
                |
                v
       User-Controlled Storage
```

The MCP server provides public configuration and guidance.

The skill teaches the agent how to execute the workflow.

The agent uses its own authorized tools to perform file operations.

The user controls the resulting memory.

Prefer one shared implementation and configuration contract over separate implementations for every AI platform.

## 6. Begin with a complete repository and infrastructure audit

Before writing new implementation code, inspect the actual UAIX repository and its existing architecture.

Review all applicable repository instructions, including `AGENTS.md`, existing `.uai/` memory, project handoff records, development documentation, architectural decisions, coding conventions, and deployment requirements.

Identify:

- Existing source structure.
- Website architecture.
- Public API implementation.
- Build and deployment systems.
- Existing dependency management.
- Existing automated tests.
- Existing configuration contracts.
- Existing package-generation logic.
- Existing URL construction logic.
- Existing agent skills.
- Existing schemas and validation tooling.
- Existing publication and release processes.
- Existing security and privacy requirements.
- Existing related implementations.

Determine how the proposed integration fits naturally into the current architecture.

Do not assume the language, framework, repository layout, or deployment mechanism suggested in the research report is necessarily the best fit.

Prefer existing UAIX technologies and reusable code wherever practical.

Preserve unrelated functionality and existing user changes.

## 7. Verify the research report

Treat the accompanying research report as an engineering reference, not as an infallible specification.

Independently verify all material assumptions against:

- The actual UAIX source code.
- Current UAIX public APIs.
- Current UAIX machine-readable contracts.
- Current UAIX specifications.
- Official OpenAI developer documentation.
- Official MCP specifications and SDK documentation.
- Current agent skill specifications.
- Current plugin packaging and submission requirements.

The report contains illustrative examples, proposed schemas, proposed tool names, suggested file structures, and unexecuted test scenarios.

Do not mistake these for existing implementation contracts.

Specifically:

- Do not invent configuration parameter names.
- Do not copy illustrative enum values without verification.
- Do not invent API routes.
- Do not assume proposed plugin manifests are valid.
- Do not assume all MCP clients support every protocol primitive.
- Do not assume all ChatGPT surfaces support cross-plugin execution.
- Do not assume all connected storage providers support file creation or modification.
- Do not assume public directory approval.

Where the report differs from verified implementation details or current authoritative documentation, prioritize the authoritative evidence and document the discrepancy.

Do not repeat the entire research investigation unnecessarily. Focus verification on decisions that affect implementation.

## 8. Reuse existing UAIX infrastructure

Inspect and reuse the existing canonical resources, including:

- https://uaix.org/
- https://uaix.org/.well-known/uaix.json
- https://uaix.org/en-us/tools/api-reference/
- https://uaix.org/en-us/tools/ai-memory-package-wizard/
- https://uaix.org/en-us/tools/ai-memory-setup-url-builder/
- https://uaix.org/wp-json/uaix/v1/ai-memory-package-wizard
- https://uaix.org/wp-json/uaix/v1/ai-memory-package-wizard/client
- https://uaix.org/en-us/ai-memory/
- https://uaix.org/en-us/specification/
- https://uaix.org/en-us/schemas/
- https://uaix.org/en-us/registry/
- https://uaix.org/en-us/guides/uaix-uai-1-agent-skill/
- https://uaix.org/en-us/guides/project-handoff-coding-agents/
- https://uaix.org/en-us/guides/project-handoff-openai/

Discover additional authoritative resources through the existing discovery mechanisms.

Investigate whether existing code already provides functionality needed by the integration.

Do not unnecessarily recreate:

- The AI Memory Package Wizard.
- The AI Memory Setup URL Builder.
- Starter packages.
- Package manifests.
- Configuration validation.
- Schema definitions.
- File-generation rules.
- Create and Update prompts.
- Agent File Handoff.
- Project Handoff.
- Existing agent skill instructions.
- Long-term memory integration guidance.
- Advanced Persona configuration.
- Multi-agent configuration.
- Loops and recurring behavior.

The new integration should expose and reuse existing functionality, not fork it.

## 9. Establish a single canonical configuration contract

Determine exactly how the existing UAIX configuration system represents:

- Supported options.
- Parameter names.
- Valid values.
- Defaults.
- Required fields.
- Optional fields.
- Conditional dependencies.
- Mutually exclusive options.
- Invalid combinations.
- Starter bundle selection.
- Canonical URL construction.
- Active `.uai` memory.
- Long-term memory selections.
- Project documentation.
- Project Wikis.
- LLM Wikis.
- MATM.
- MemoryEndpoints.com.
- File Handoff.
- Multi-agent workloads.
- Advanced Persona.
- Loops.
- Other currently supported options.

Ensure the integration supports the complete applicable canonical configuration contract rather than an independently maintained subset.

Create and Update must preserve existing UAIX semantics. Verify the report's finding that Create versus Update is a workflow intent rather than a canonical setup URL parameter.

Preserve exact setup and update URLs in the locations required by UAIX.

If existing machine-readable resources already expose sufficient configuration information, use them directly.

If information is missing, implement the smallest backward-compatible extension necessary.

Where practical, have the existing website tools and new integration consume the same underlying configuration definitions.

Do not create multiple independently maintained sources of truth.

Add regression and contract tests that demonstrate equivalent configuration behavior between the existing website tools and the new integration.

## 10. Implement the stateless MCP server

Implement a lightweight MCP server that exposes existing public UAIX functionality to compatible AI agents.

Use the current stable MCP protocol and officially supported transport mechanisms.

The server should be:

- Stateless.
- Read-only.
- Publicly accessible when deployed.
- HTTPS-compatible.
- Anonymous where permitted.
- Independently usable outside OpenAI.
- Deterministic where appropriate.
- Strictly validated.
- Version-aware.
- Compatible with existing UAIX resources.
- Economical to operate.
- Easy to maintain.

Evaluate the proposed operations from the report, including:

- Discover UAIX resources.
- Retrieve the configuration catalog.
- Retrieve the canonical Wizard contract.
- Retrieve available starter packages.
- Resolve a memory setup configuration.
- Generate the canonical setup URL.
- Retrieve canonical bundle metadata.
- Retrieve Create guidance.
- Retrieve Update guidance.
- Retrieve file manifests.
- Retrieve validation guidance.
- Retrieve capability requirements.
- Retrieve public schemas.
- Retrieve compatibility information.

Determine which operations are best exposed as tools, resources, prompts, or existing HTTP API calls.

Keep the tool surface small and purposeful.

Provide tool-based access to essential functionality when a target client cannot directly consume MCP resources or prompts.

Use strict input and output schemas, accurate tool annotations, structured errors, request limits, bounded timeouts, and appropriate public-resource caching.

Do not implement any remote operation that reads, writes, updates, deletes, synchronizes, or maintains private user memory.

The MCP server's responsibility ends at public configuration resolution and setup guidance.

## 11. Implement the portable UAIX AI Memory Setup skill

Create or extend an agent skill that enables compatible AI agents to perform the complete setup workflow.

Reuse existing UAIX agent skills and instructions wherever practical.

The skill should support:

- Conversational configuration.
- Create and Update intent detection.
- Environment identification.
- Capability discovery.
- Destination selection.
- Existing memory inspection.
- Canonical configuration retrieval.
- Appropriate option recommendations.
- Configuration resolution.
- Starter package retrieval.
- File manifest generation.
- Execution planning.
- User authorization.
- Safe file creation.
- Safe file updates.
- Local validation.
- Recovery and rollback.
- Accurate completion reporting.
- Future-session pickup guidance.

The skill must be usable independently of OpenAI wherever the host agent supports the required capabilities.

Avoid unnecessary platform-specific assumptions.

Where a compatible agent cannot use MCP, allow the skill to retrieve equivalent canonical resources through existing public HTTP APIs or other supported mechanisms.

Do not require every agent to implement the same tool names.

Instead, map required capabilities to the tools actually available in the host environment.

## 12. Implement safe Create workflows

When the user requests initial setup, the agent should:

1. Determine the intended destination.
2. Establish available permissions and capabilities.
3. Inspect existing files within the authorized scope.
4. Determine whether UAIX memory already exists.
5. Retrieve the current canonical configuration.
6. Identify the user's actual setup requirements.
7. Present applicable options and defaults.
8. Resolve the exact canonical configuration.
9. Retrieve required starter resources.
10. Determine the intended file manifest.
11. Identify conflicting files.
12. Present the proposed changes when necessary.
13. Obtain appropriate authorization.
14. Perform file operations using the agent's own tools.
15. Read back and validate the results.
16. Report exactly what was created, modified, skipped, or blocked.
17. Explain how future agents should discover and use the memory.

Do not overwrite existing files merely because they conflict with starter templates.

If existing UAIX memory is discovered, follow the appropriate Update workflow rather than treating the destination as a new installation.

Preserve useful existing project documentation and instructions.

## 13. Implement safe Update workflows

Updating existing memory is as important as initial setup.

The agent should:

1. Discover the current memory structure.
2. Recover the existing canonical setup or update URL where available.
3. Identify the installed package and version where possible.
4. Inspect existing records locally.
5. Preserve previously reviewed configuration choices.
6. Retrieve the current canonical requirements.
7. Identify missing, stale, conflicting, or outdated records.
8. Distinguish user-authored knowledge from generated starter content.
9. Determine required changes.
10. Prepare backups, snapshots, or version-control recovery mechanisms as appropriate.
11. Present potentially destructive or ambiguous changes for authorization.
12. Apply authorized changes.
13. Validate the updated structure.
14. Report changes, remaining conflicts, and rollback instructions.

Never replace established user knowledge with generic starter content.

Never discard existing memory merely to achieve template conformity.

Never silently change the selected memory architecture, long-term memory destination, persona, agent roles, or reviewed constraints.

Ensure repeated execution is safe and does not produce unnecessary changes.

## 14. Implement capability-aware execution

The integration must adapt to the actual host environment.

Consider:

- Standard ChatGPT conversations.
- ChatGPT Projects.
- ChatGPT Work.
- ChatGPT desktop.
- Connected cloud-storage providers.
- Dropbox.
- Google Drive.
- Microsoft OneDrive and SharePoint.
- GitHub.
- GitLab.
- Codex CLI.
- Codex desktop.
- Codex cloud.
- Local filesystems.
- Claude Code.
- Gemini-compatible agents.
- VS Code.
- GitHub Copilot.
- Cursor.
- Windsurf.
- Other MCP-compatible agents.

Do not assume any environment possesses a capability simply because another environment supports it.

Determine whether the agent can:

- Discover files.
- Read files.
- Create directories.
- Create arbitrary file types.
- Modify existing files.
- Preserve directory structures.
- Persist changes.
- Validate results.
- Recover from failures.

When persistent write capabilities are available, use them with the appropriate authorization.

When unavailable, provide the best supported fallback, such as a downloadable package, copyable setup instructions, or a handoff to a compatible local agent.

Clearly distinguish temporary artifacts from persistent files.

Never report a successful installation unless the intended destination was actually modified and the result was verified.

## 15. Implement the ChatGPT and Codex plugin package

Prepare an installable integration targeting the current officially supported OpenAI plugin architecture.

Verify current requirements directly from official documentation.

Useful starting points include:

- https://developers.openai.com/plugins/
- https://developers.openai.com/plugins/quickstart
- https://developers.openai.com/plugins/concepts/plugins
- https://developers.openai.com/plugins/build/mcp-server
- https://developers.openai.com/plugins/build/skills
- https://developers.openai.com/plugins/deploy/submission
- https://developers.openai.com/plugins/plugin-guidelines

Use the current supported package format, manifest structure, metadata, MCP declarations, skill packaging requirements, and applicable validation procedures.

Use **UAIX Memory Setup** as the proposed integration name unless an existing UAIX naming convention establishes a more appropriate name.

The initial release should prioritize conversational functionality.

Do not make a custom graphical interface a prerequisite for a useful MVP.

However, structure the implementation so that a future interactive wizard could provide:

- Configuration selectors.
- Radio buttons.
- Checkboxes.
- Conditional options.
- Configuration previews.
- File manifests.
- Setup instructions.
- Validation results.
- Completion reports.

Any future UI must consume the same canonical configuration contract.

## 16. Security and privacy requirements

Treat privacy and security as implementation requirements rather than documentation-only promises.

Implement appropriate safeguards for:

- Strict allowlisting of configuration options.
- Unknown parameter rejection.
- Invalid combination rejection.
- Request size limits.
- Prevention of private data transmission.
- Prevention of arbitrary URL fetching.
- Server-side request forgery.
- Path traversal.
- Symlink escapes.
- Unsafe archive extraction.
- Accidental file overwrites.
- Concurrent modification conflicts.
- Malicious templates.
- Configuration tampering.
- Dependency vulnerabilities.
- Prompt injection.
- Malicious repository content.
- Malicious existing memory files.
- Unauthorized cross-tool actions.
- Logging leakage.
- Partial failures.
- Version incompatibilities.

MCP requests should contain only bounded public configuration values.

Do not include:

- Project names or descriptions.
- Repository identifiers or private URLs.
- Local filesystem paths.
- User identities.
- Personal preferences or persona contents.
- Conversation excerpts.
- File contents.
- Credentials.
- Authentication tokens.
- User-specific memory values.

Project-specific information belongs within the agent's execution environment.

Do not rely solely on server-side rejection to prevent disclosure, because rejected information may already have reached the network infrastructure. Minimize and validate information before transmission as well.

Avoid logging request bodies, sensitive query parameters, credentials, raw invalid input, or unnecessary identifiers.

Review hosting, CDN, reverse-proxy, analytics, monitoring, and error-reporting configurations.

Perform validation of private files inside the user's authorized execution environment.

Use public schema downloads and local validation instead of submitting private files to remote UAIX validators.

Do not claim that UAIX collects no personal information unless operational evidence supports that claim. Network infrastructure may process IP addresses and other metadata.

Document the actual privacy boundary accurately.

## 17. Infrastructure and deployment

Prefer the smallest operational footprint that reliably supports the integration.

Determine whether the MCP server can be accommodated within existing UAIX hosting and deployment infrastructure.

Evaluate existing runtime support before introducing another language, service, or hosting provider.

Prefer:

- Existing infrastructure.
- Minimal dependencies.
- Public immutable-resource caching.
- Stateless request handling.
- Reproducible deployments.
- Version-pinned dependencies.
- Standard security practices.
- Minimal operational maintenance.

Avoid introducing databases, queues, account systems, synchronization services, persistent sessions, or separate per-user infrastructure.

Prepare deployment configuration and documentation.

Do not deploy to production, incur new hosting costs, change DNS, publish plugins, submit integrations for public review, or modify external services without separate authorization.

Local development and authorized test-environment implementation are within scope.

## 18. Testing and validation

Write and execute comprehensive automated tests using synthetic or otherwise non-sensitive test data.

Cover at least:

- MCP protocol initialization and discovery.
- Tool invocation.
- Structured output validation.
- Canonical resource retrieval.
- Configuration defaults.
- Supported configuration values.
- Invalid configuration rejection.
- Canonical URL equivalence.
- Configuration dependencies.
- Starter bundle resolution.
- Existing website compatibility.
- Clean installation.
- Existing memory detection.
- Safe Update.
- Preservation of user-authored files.
- Repeated setup.
- Idempotency where appropriate.
- Unsupported execution environments.
- Read-only destinations.
- Missing permissions.
- File conflicts.
- Partial failures.
- Interrupted operations.
- Backup and rollback.
- Network failures.
- Upstream API outages.
- Schema changes.
- Version changes.
- Path traversal.
- Symlink escapes.
- Unsafe archive entries.
- Prompt injection.
- Malicious templates.
- Unexpected private data in requests.
- Logging safeguards.
- Local validation.
- Plugin packaging.
- Portable skill packaging.

Add integration tests that demonstrate equivalence between the existing UAIX configuration tools and the new integration.

Where possible, demonstrate complete end-to-end Create and Update workflows in temporary local test repositories.

Test actual ChatGPT, Codex, and cross-app workflows where authorized and technically available.

Clearly distinguish:

- Executed and passing tests.
- Executed and failing tests.
- Simulated tests.
- Documented but unverified capabilities.
- Tests requiring additional platform access.
- Tests requiring production deployment.
- Tests requiring human review.

Do not fabricate test results or declare an integration production-ready when required verification remains outstanding.

## 19. Documentation and public distribution preparation

Create appropriate documentation for:

- Integration architecture.
- Technical implementation.
- MCP endpoint usage.
- MCP tool schemas.
- Configuration semantics.
- Skill usage.
- ChatGPT installation.
- Codex installation.
- Platform-independent installation.
- Manual MCP configuration.
- Create workflows.
- Update workflows.
- Supported storage environments.
- Capability limitations.
- Local validation.
- Security architecture.
- Privacy boundaries.
- Troubleshooting.
- Deployment.
- Maintenance.
- Versioning.
- Public distribution.

Prepare required plugin submission materials, including applicable metadata, descriptions, icons, support information, privacy disclosures, review scenarios, and verification requirements.

Do not invent support contacts, legal identities, licenses, or policy statements that require owner approval.

Determine what is required to make the integration discoverable from both UAIX.org and supported public directories.

Use accurate public-facing positioning:

**Configure portable, user-owned AI memory using UAIX's open standards, canonical starter packages, and interoperability guidance. Your AI agent performs authorized setup and maintenance within your selected environment. UAIX does not host your private memory files.**

Do not position UAIX as an alternative hosted memory provider or as a replacement for ChatGPT's internal memory system.

## 20. Implementation priorities

Execute the work in the following dependency order.

### Phase 0 — Repository and contract audit

- Inspect the repository.
- Verify research assumptions.
- Identify reusable implementations.
- Establish exact configuration semantics.
- Identify infrastructure and packaging requirements.
- Document material architectural decisions.

### Phase 1 — Canonical configuration integration

- Expose or reuse a complete machine-readable configuration contract.
- Implement or reuse deterministic configuration resolution.
- Preserve canonical URL semantics.
- Add contract and regression tests.

### Phase 2 — MCP implementation

- Implement the stateless MCP server.
- Expose essential public configuration operations.
- Integrate canonical UAIX resources.
- Implement validation and security safeguards.
- Execute protocol and integration tests.

### Phase 3 — Portable agent skill

- Implement the complete setup workflow.
- Support Create and Update.
- Implement capability-aware execution instructions.
- Provide local validation and recovery guidance.
- Test with representative project fixtures.

### Phase 4 — OpenAI integration

- Prepare the ChatGPT and Codex plugin package.
- Verify package requirements.
- Test supported execution surfaces where possible.
- Prepare publication materials.

### Phase 5 — Security and production readiness

- Complete threat modeling.
- Review data flows.
- Execute security tests.
- Review dependencies.
- Verify logging boundaries.
- Prepare deployment instructions.
- Identify remaining publication blockers.

### Phase 6 — Cross-platform distribution

- Prepare the independently reusable skill.
- Document remote MCP installation for compatible agents.
- Verify additional environments where possible.
- Preserve a single underlying configuration contract.

Complete as much of this implementation as the available environment, permissions, and verified requirements allow.

Do not stop after producing the initial plan if implementation can safely proceed.

## 21. Engineering decision-making

Exercise independent engineering judgment.

The research report recommends an architecture, but the actual repository and current authoritative specifications should determine implementation details.

Prefer decisions that improve:

- Simplicity.
- Correctness.
- Portability.
- Privacy.
- Security.
- Accessibility.
- Maintainability.
- Backward compatibility.
- Testability.
- Long-term sustainability.
- Minimal operating costs.

Do not introduce speculative functionality merely because an SDK supports it.

Avoid unnecessary abstractions and architectural layers.

Where multiple implementation approaches are viable, choose the smallest approach that satisfies the requirements and document the rationale.

Do not request clarification for routine engineering decisions that can be resolved through repository inspection, authoritative documentation, testing, or reasonable reversible implementation choices.

Escalate decisions involving material architectural changes, irreversible operations, production deployment, external publication, financial commitments, legal representations, or conflicts with established UAIX requirements.

## 22. Definition of done

The implementation is considered technically complete when:

- The integration reuses canonical UAIX configuration semantics.
- Existing UAIX website functionality remains compatible.
- A functional stateless MCP server exists.
- Essential MCP operations have validated schemas.
- Canonical setup URLs resolve correctly.
- The portable agent skill supports Create and Update.
- Existing user memory is preserved during updates.
- Compatible agents can execute setup using their authorized tools.
- Unsupported environments receive honest and useful fallbacks.
- Private files are not transmitted to UAIX through the intended integration workflow.
- No user memory database, account system, OAuth service, or synchronization infrastructure has been introduced.
- Local validation is supported.
- Security requirements are implemented and tested.
- Automated tests pass.
- ChatGPT and Codex plugin packaging is prepared and validated as far as the available environment permits.
- Cross-platform distribution is supported through reusable MCP and skill components.
- Deployment and maintenance documentation exists.
- Public submission materials are prepared.
- Remaining external verification and approval requirements are explicitly documented.

Public directory approval and actual production deployment are separate milestones. Do not represent them as completed unless they have genuinely occurred with authorization.

## 23. Final engineering report and handoff

At the conclusion of your work, provide a comprehensive implementation report containing:

1. Executive summary.
2. Repository audit findings.
3. Research findings confirmed or corrected.
4. Final implemented architecture.
5. Architectural decisions and rationale.
6. Existing functionality reused.
7. New functionality implemented.
8. Files created.
9. Files modified.
10. Configuration contract changes.
11. MCP tools, resources, and prompts.
12. Skill implementation details.
13. ChatGPT and Codex packaging details.
14. Security controls.
15. Privacy boundary verification.
16. Tests executed and results.
17. Tests not executed and reasons.
18. Known limitations.
19. Deployment instructions.
20. Installation instructions.
21. Public submission requirements.
22. Remaining risks.
23. Outstanding decisions.
24. Remaining blockers.
25. Recommended next actions.

Include exact commands, paths, configuration examples, and reproducible testing instructions where appropriate.

Update existing UAIX project memory, development documentation, and handoff records according to the repository's established conventions.

Leave the project in a coherent state that another engineering agent can understand and continue without repeating completed work.

## 24. Final directive

The objective is not to create another AI memory system.

The objective is to make the existing UAIX AI Memory standard, configuration capabilities, starter packages, setup workflows, and interoperability resources directly accessible through the AI environments people already use.

Build an integration layer, not a new memory platform.

Use existing canonical resources.

Preserve established UAIX semantics.

Keep private information outside UAIX infrastructure.

Keep users in control.

Keep execution within the user's authorized agent environment.

Minimize infrastructure and maintenance.

Maximize interoperability and adoption.

**UAIX configures memory. Agents maintain memory. Users own memory.**

Begin by reading the accompanying research report and inspecting the existing UAIX repository. Then proceed with the implementation, testing, documentation, and engineering handoff.
