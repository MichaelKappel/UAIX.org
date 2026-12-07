---
name: uaix-uai-1
description: Use this skill when a user asks a skills-compatible agent to create, validate, cite, package, or hand off UAIX / UAI-1 evidence using UAIX.org public specifications, validator, API routes, Adoption Kit, Conformance Pack, AI Memory, or Project Handoff. Do not use this skill for AUiX or for unrelated User-AI Experience material.
---

# UAIX / UAI-1 Agent Skill

Use this skill to help a skills-compatible agent do UAIX work repeatably.

Agent Skills handle reusable procedure loading. UAI-1 handles portable public evidence.

## Boundary

UAIX.org is the canonical public source for UAI-1.

This skill teaches an agent how to create, validate, cite, and package UAI-1 evidence. It does not make UAIX an agent runtime, scheduler, orchestrator, SDK, CLI, certification authority, endorsement program, official adapter, hosted importer, automatic repository writer, or automatic LLM Wiki sync service.

Do not treat a passing validator result as certification. A validator result is evidence for the reviewed packet and named scope only.

Do not place secrets, credentials, private customer data, hidden prompts, raw approvals, privileged operations, or unredacted runtime traces into UAI-1, AI Memory, or Project Handoff records.

## Workflow

1. Resolve the current UAIX public source.
   - Start with the human citation pages in `references/route-map.md`.
   - Use the live UAIX REST catalog and discovery routes for machine-readable route and artifact discovery.
   - Do not rely on stale route notes when a live public route is available.

2. Choose the UAI-1 record shape.
   - Pick the applicable UAI-1 profile from the public specification, schemas, registry, examples, and field registry.
   - Keep the selected profile, schema URL, example URL, and registry entry with the work product.

3. Create the candidate packet.
   - Use keyed JSON for review unless the user explicitly asks for another supported public shape.
   - Keep identity, target, delivery, trust, body, provenance, integrity, and extensions explicit when those fields apply.
   - Redact private or unsafe material before validation.

4. Validate before claiming support.
   - Submit the candidate packet to the UAIX validator route or the public validator workbench.
   - Preserve the exact checked packet, validator response, route URLs, timestamp, and named scope.
   - If validation fails, report the typed errors and fix the packet before presenting it as evidence.

5. Cite public sources.
   - Prefer human-readable UAIX pages for prose claims and support boundaries.
   - Use machine routes for automation, schema lookup, validation, examples, Adoption Kit records, Conformance Pack records, and OpenAPI discovery.
   - Cite the public page, route, version, and timestamp when handing evidence to another agent or human.

6. Package the result.
   - Use the Adoption Kit for a first-proof onboarding packet.
   - Use the Conformance Pack when release evidence needs to travel.
   - Keep validator output attached to the exact packet and implementation or handoff scope.

7. Write back reviewed facts only.
   - Promote accepted facts into AI Memory, Project Handoff, `AGENTS.md`, `readme.human`, `.uai` records, release notes, roadmap state, tests, code, or machine artifacts only after review.
   - Leave raw traces, private logs, failed attempts, and speculative drafts in the owning runtime or cold archive.

## When To Stop

Stop and ask for human review when:

- The user asks for certification, endorsement, compliance, official adapter support, SDK support, CLI support, hosted import, automatic repository writes, or automatic LLM Wiki sync.
- The packet needs private data, secrets, privileged operations, or unredacted runtime traces.
- The requested source is AUiX, MedAI-UAIX, User-AI Experience research, or another entity that is not UAIX.org / Universal Artificial Intelligence Exchange / UAI-1.
- The public UAIX routes and the user's remembered facts conflict.

## References

- `references/route-map.md`: UAIX public pages and machine routes.
- `references/evidence-workflow.md`: practical evidence creation and packaging sequence.
- `references/support-boundaries.md`: non-claims and review boundaries.
