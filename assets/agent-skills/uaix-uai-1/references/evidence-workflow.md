# UAI-1 Evidence Workflow

Use this sequence when an agent needs to produce portable UAIX evidence.

## Create

1. State the purpose of the evidence packet.
2. Select the UAI-1 profile and cite the public profile, schema, registry entry, and example.
3. Assemble the candidate keyed JSON packet.
4. Redact secrets, private data, hidden prompts, raw approvals, and unneeded trace detail.

## Validate

1. Send the candidate packet to the public UAIX validator route or use the browser validator page.
2. Preserve the exact checked packet, validator response, artifact URLs, selected profile, and timestamp.
3. Treat failures as fix instructions, not as evidence.

## Cite

For human-facing claims, cite the public page. For automation, cite the route. A useful evidence note names:

- profile
- schema URL
- registry URL or entry
- example URL when applicable
- validator route or validator page
- checked packet path or hash
- validator result path or hash
- implementation, release, or Project Handoff scope
- explicit non-claim boundary

## Package

Use the Adoption Kit when a team needs the shortest first-proof packet. Use the Conformance Pack when release evidence needs to travel with a broader review packet.

Do not describe a packet as certified, endorsed, generally conformant, or officially supported unless UAIX.org publishes a separate evidence model for that claim.

## Hand Off

After review, promote only durable facts into AI Memory, Project Handoff, `AGENTS.md`, `readme.human`, `.uai` records, roadmap state, release notes, tests, code, or machine artifacts.

Do not promote raw traces, private logs, private dashboards, hidden prompts, old dropped files, unreviewed generated summaries, or speculative drafts into current project truth.
