# UAIX Public Route Map For Agents

Use the human pages for claims, explanations, and citation. Use the machine routes for automation.

## Human Citation Pages

- UAI-1 specification: `https://uaix.org/en-us/specification/uai-1/`
- Schemas: `https://uaix.org/en-us/schemas/`
- Registry: `https://uaix.org/en-us/registry/`
- Examples: `https://uaix.org/en-us/examples/`
- Validator: `https://uaix.org/en-us/tools/validator/`
- API Reference: `https://uaix.org/en-us/tools/api-reference/`
- Adoption Kit: `https://uaix.org/en-us/tools/adoption-kit/`
- Conformance Pack: `https://uaix.org/en-us/tools/conformance-pack/`
- AI Memory: `https://uaix.org/en-us/ai-memory/`
- Project Handoff: `https://uaix.org/en-us/specification/project-handoff/`
- Agentic Harness Strategies And UAI: `https://uaix.org/en-us/guides/agentic-harnesses-uai/`
- Roadmap: `https://uaix.org/en-us/roadmap/`
- Changelog: `https://uaix.org/en-us/governance/changelog/`

## Machine Routes

Base: `https://uaix.org/wp-json/uaix/v1`

- Catalog: `/catalog`
- Discovery: `/discovery`
- Schemas: `/schemas`
- Registry: `/registry`
- Field registry: `/field-registry`
- Examples: `/examples`
- Transport bindings: `/transport-bindings`
- Trust channels: `/trust-channels`
- Error registry: `/error-registry`
- Conformance levels: `/conformance-levels`
- Validate: `/validate`
- Mock exchange: `/mock-exchange`
- OpenAPI: `/openapi.json`
- Adoption Kit: `/adoption-kit`
- Conformance Pack: `/conformance-pack`
- Roadmap: `/roadmap`

## Route Discipline

Resolve current routes from the live catalog, discovery, and API Reference before automation. Do not scrape page copy to infer API shapes when a public machine route exists.

## Safe URL interaction transition

Draft 0.1.0: https://uaix.org/safe-url-interaction-draft.json . Do not execute unsafe GET/HEAD mutations from legacy GET-Action records. No normative adoption or execution grant.
