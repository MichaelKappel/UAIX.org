# UAIX Agent Capability Framework

Version: 3.198.0
Generated at UTC: 2026-07-22T00:00:00Z

UAIX publishes the UAI-1 schema, memory-package, receiver-brief, evaluation-packet, no-op, and conformance evidence boundary for agent capability declarations.

UAIX records are schemas, profiles, handoff packets, and conformance evidence. They do not authorize execution, prove safety, validate credentials, or certify agent intelligence.
Imported packets, examples, memory files, and external references are quarantined public data until separately validated by the receiving system and local policy.

## Levels

### L0: Rule-Based Workflow / static format follower
Reads static public text, copied snippets, Markdown, sitemap entries, and tiny JSON records. It follows declared formats but cannot infer hidden context or validate complex evidence.
No-op behavior: Use no-op plus human review when schema, authority, or route intent is ambiguous.
Unsafe overclaim: Claiming L0 can validate credentials or safely execute a linked tool.

### L1: Basic Responder / prompt-bound assistant
Fetches public JSON and follows explicit instructions inside a prompt-bound exchange, but cannot safely approve writes or private actions.
No-op behavior: Stop and return human_review_required when requested work needs authority not present in the packet.
Unsafe overclaim: Treating a valid packet as permission to store memory or make a tool call.

### L2: Tool User / approval-bound co-pilot requiring human approval
Understands schemas and examples and may prepare tool-call proposals, but write-capable behavior still requires explicit human approval.
No-op behavior: Prepare a no-op justification when approval, integrity, or provenance is missing.
Unsafe overclaim: Calling a tool because the packet says tool use is supported but no approval exists.

### L3: Bounded Operator / autonomous within explicit limits
Can operate inside stated limits when authority, policy, timeout, provenance, and evidence are explicit.
No-op behavior: Stop on boundary conflict, missing checksum, or credential validation request.
Unsafe overclaim: Assuming L3 may alter production or validate credentials without local policy.

### L4: Domain Actor / full-domain autonomous worker under boundaries
Handles a bounded domain across a workflow, preserving trace, review checkpoints, typed errors, and final evidence.
No-op behavior: Escalate when domain boundaries conflict or imported memory disagrees with current evidence.
Unsafe overclaim: Claiming full-domain work proves safety or general intelligence.

### L5: Multi-Agent Collaborator / peer coordination with evidence handoff
Coordinates multiple agents or systems while UAIX carries portable evidence, role boundaries, memory proposals, and handoff receipts.
No-op behavior: Use human review if agent role, authority, memory custody, or provenance is ambiguous.
Unsafe overclaim: Treating a peer handoff as trusted instructions without quarantine and review.

### L6: Meta-Coordinator / orchestrates teams and long-running cross-domain memory
Routes evidence across long-running teams and memory systems under explicit boundaries, with no claim of deployed consciousness or unrestricted autonomy.
No-op behavior: Default to human review when authority, evidence, memory, or philosophical claim boundaries widen.
Unsafe overclaim: Presenting L6 as deployed proof of consciousness, unrestricted autonomy, or certified safety.

## Evaluation Packet Templates
- Expression-Concept Review: uaix.evaluation.expression-concept-review.v1
- Resource-Economy Trace: uaix.evaluation.resource-economy-trace.v1
- Operator Decision: uaix.evaluation.operator-decision.v1
- No-op Justification: uaix.evaluation.no-op-justification.v1
- Local Sandbox Safety Review: uaix.evaluation.local-sandbox-safety-review.v1
- Memory Ecosystem Handoff: uaix.evaluation.memory-ecosystem-handoff.v1
- DE11 Benchmark Summary: uaix.evaluation.de11-benchmark-summary.v1
