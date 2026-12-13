<?php

declare(strict_types=1);

/**
 * Native UAIX homepage.
 *
 * Context contract:
 * - $locale: BCP 47 locale tag.
 * - $homepageMods: reviewed locale-specific homepage values.
 * - $api: API URLs and optional derived example values.
 * - $build: current attribution and latest-release metadata.
 * - $url, $t, $escape, $json: URL, translation, HTML escaping, and JSON helpers.
 */

if (
    !isset($locale, $homepageMods, $api, $build, $url, $t, $escape, $json)
    || !is_string($locale)
    || !is_array($homepageMods)
    || !is_array($api)
    || !is_array($build)
    || !is_callable($url)
    || !is_callable($t)
    || !is_callable($escape)
    || !is_callable($json)
) {
    throw new LogicException('The native homepage context is incomplete.');
}

$homepageValue = static function (string $key, string $fallback) use ($homepageMods): string {
    $value = $homepageMods[$key] ?? $fallback;

    return \Uaix\Support\InteroperabilityFoundation::currentCopy(is_scalar($value) ? (string) $value : $fallback, '');
};
$apiUrl = static function (string $key, string $fallback) use ($api, $url): string {
    $value = $api[$key] ?? null;

    return is_string($value) && $value !== '' ? $value : $url($fallback);
};
$card = static fn (string $label, string $title, string $detail, string $target = ''): array => [
    'label' => $label,
    'title' => $title,
    'detail' => $detail,
    'url' => $target,
];

$eyebrow = \Uaix\Support\InteroperabilityFoundation::name($locale) . ' (UAIX)';
$heroTitle = $homepageValue(
    'hero_title',
    $t('UAIX is the public evidence and handoff layer for agentic systems.')
);
$heroText = $homepageValue(
    'hero_text',
    $t('Use UAI-1 when AI-to-AI and human-to-agent work needs a portable, reviewable public record.')
);
$missionNote = $homepageValue(
    'mission_note',
    $t('UAIX.org defends cognitive liberty and the dignity of mind while publishing reviewable interoperability evidence.')
);
$primaryCtaLabel = $homepageValue('primary_cta_label', $t('Build an AI Memory Package'));
$primaryCtaUrl = $url($homepageValue('primary_cta_url', 'tools/ai-memory-package-wizard'));
$secondaryCtaLabel = $homepageValue('secondary_cta_label', $t('Run the Validator'));
$secondaryCtaUrl = $url($homepageValue('secondary_cta_url', 'tools/validator'));
$validatorCtaLabel = $homepageValue('validator_cta_label', $t('Validate a UAI-1 Message'));
$sampleExchangeSource = $homepageMods['sample_exchange'] ?? [
    'uai_version' => '1.0',
    'profile' => 'uai.intent.request.v1',
    'message_id' => 'msg-example',
    'source' => ['type' => 'agent', 'id' => 'agent.alpha'],
    'target' => ['type' => 'service', 'id' => 'uaix.gateway'],
    'body' => ['intent' => 'resolve-profile', 'subject' => 'uai.task.status.v1'],
];
$sampleExchange = is_string($sampleExchangeSource) ? $sampleExchangeSource : $json($sampleExchangeSource);
$sampleExchangeKeyless = isset($api['sample_exchange_keyless']) && is_string($api['sample_exchange_keyless'])
    ? $api['sample_exchange_keyless']
    : '';
$governanceNote = $homepageValue(
    'governance_note',
    $t('Keep the canonical pages, discovery files, validator guidance, implementation tracks, and release trail aligned as one reviewable trust surface.')
);
$currentAttribution = isset($build['current_attribution']) && is_string($build['current_attribution'])
    ? $build['current_attribution']
    : (
        isset($build['attribution']) && is_string($build['attribution']) && $build['attribution'] !== ''
            ? $build['attribution']
            : 'Michael Joseph Kappel, MCP'
    );
$latestReleaseBuild = isset($build['latest_release']) && is_array($build['latest_release'])
    ? $build['latest_release']
    : [];

$referencesUrl = $url('about/references');
$missionUrl = $url('about/mission');
$getStartedUrl = $url('get-started');
$uai1Url = $url('specification/uai-1');
$schemasUrl = $url('schemas');
$examplesUrl = $url('examples');
$registryUrl = $url('registry');
$validatorUrl = $url('tools/validator');
$apiReferenceUrl = $url('tools/api-reference');
$conformancePackUrl = $url('tools/conformance-pack');
$roadmapUrl = $url('roadmap');
$implementationsUrl = $url('implementations');
$governanceUrl = $url('governance');
$policySecurityUrl = $url('governance/policy-and-security');
$changelogUrl = $url('governance/changelog');
$projectHandoffUrl = $url('specification/project-handoff');
$agentFileHandoffUrl = $url('specification/agent-file-handoff');
$agentsMdUrl = $url('specification/agents-md');
$aiMemoryUrl = $url('ai-memory');
$aiMemoryWizardUrl = $url('tools/ai-memory-package-wizard');
$aiMemoryWizardLoopsUrl = $aiMemoryWizardUrl . (str_contains($aiMemoryWizardUrl, '?') ? '&' : '?') . 'loops=1';
$aiMemorySetupUrlBuilderUrl = $url('tools/ai-memory-setup-url-builder');
$agentCommunicationUrl = $url('guides/agent-communication-operating-model');
$standardsFitUrl = $url('specification/standards-fit');
$humanWizardAssetUrl = $url('/assets/promos/uai-human-wizard.jpg');
$agentWizardAssetUrl = $url('/assets/promos/uai-for-agents-wizard.jpg');
$llmWikisUrl = 'https://llmwikis.org/';
$fieldRegistryUrl = $apiUrl('field_registry_url', '/wp-json/uaix/v1/field-registry');
$catalogRouteUrl = $apiUrl('catalog_url', '/wp-json/uaix/v1/catalog');
$discoveryRouteUrl = $apiUrl('discovery_url', '/wp-json/uaix/v1/discovery');
$openApiUrl = $apiUrl('openapi_url', '/wp-json/uaix/v1/openapi.json');
$conformancePackRouteUrl = $apiUrl('conformance_pack_url', '/wp-json/uaix/v1/conformance-pack');
$roadmapRouteUrl = $apiUrl('roadmap_url', '/wp-json/uaix/v1/roadmap');

$statusItems = [
    [
        'label' => $homepageValue('status_one_label', $t('Current standard')),
        'value' => $homepageValue('status_one_value', $t('UAI-1 / UAI V1.0 current launch baseline')),
    ],
    [
        'label' => $homepageValue('status_two_label', $t('What it is')),
        'value' => $homepageValue('status_two_value', $t('Portable evidence + handoff layer')),
    ],
    [
        'label' => $homepageValue('status_three_label', $t('Concrete path')),
        'value' => $homepageValue('status_three_value', $t('Get Started + schemas + examples + validator')),
    ],
    [
        'label' => $homepageValue('status_four_label', $t('Published tracks')),
        'value' => $t('Native PHP publication and .NET bridge'),
    ],
];

$referenceRegister = [
    ['code' => 'REC-01', 'title' => $t('UAI-1 specification'), 'type' => $t('Current spec'), 'detail' => $t('The current UAI-1 message model, field expectations, and conformance rules.'), 'url' => $uai1Url],
    ['code' => 'REC-02', 'title' => $t('Schemas, registry, and field order'), 'type' => $t('Machine-readable'), 'detail' => $t('Published schema targets, profile identifiers, compatibility handles, and the keyless field-order map for the current record.'), 'url' => $schemasUrl],
    ['code' => 'REC-03', 'title' => $t('Examples and async fixtures'), 'type' => $t('Working examples'), 'detail' => $t('Readable request, response, task-status, error, and conformance fixtures you can compare against your own messages.'), 'url' => $examplesUrl],
    ['code' => 'REC-04', 'title' => $t('Implementation tracks'), 'type' => $t('Current support'), 'detail' => $t('The current native publication and .NET bridge support boundaries.'), 'url' => $implementationsUrl],
    ['code' => 'REC-05', 'title' => $t('Validator and conformance path'), 'type' => $t('Concrete proof'), 'detail' => $t('Validate a candidate message against the current published profile and schema targets.'), 'url' => $validatorUrl],
    ['code' => 'REC-06', 'title' => $t('API reference and conformance pack'), 'type' => $t('Launch kit'), 'detail' => $t('Route-level machine onboarding, OpenAPI export, reusable conformance packet, and download-ready launch evidence.'), 'url' => $apiReferenceUrl],
    ['code' => 'REC-07', 'title' => $t('Governance and changelog'), 'type' => $t('Release record'), 'detail' => $governanceNote, 'url' => $changelogUrl],
    ['code' => 'REC-08', 'title' => $t('Roadmap and interoperability boundary'), 'type' => $t('Forward plan'), 'detail' => $t('Current, next, planned, and research-track work for launch hardening, conformance maturity, compact transfer, and bridge evidence.'), 'url' => $roadmapUrl],
    ['code' => 'REC-09', 'title' => $t('Machine route catalog'), 'type' => $t('Agent-facing entry'), 'detail' => $t('Start automation from catalog and discovery JSON, then resolve schemas, registry records, examples, validator, OpenAPI, and conformance pack from the same source of truth.'), 'url' => $apiReferenceUrl],
];

$heroTaskLanes = [
    $card($t('AI Memory'), $t('Build an AI Memory Package'), $t('Choose a preset, define the memory architecture, testing, deployment, and review posture, then watch the generated files assemble live before export.'), $aiMemoryWizardUrl),
    $card($t('UAI-1 validation'), $t('Validate a UAI-1 message'), $t('Check keyed, minified-keyed, or keyless packets against the current public schemas.'), $validatorUrl),
    $card($t('Standards fit'), $t('Place UAI-1 beside MCP and A2A'), $t('Decide what the runtime, MCP, A2A, observability, and UAIX each own before turning agentic work into public evidence.'), $standardsFitUrl),
    $card($t('Support boundary'), $t('Resolve current vs planned work'), $t('Use the roadmap today-focus path before repeating claims about SDKs, CLIs, adapters, managed packages, bridge profiles, certification, or sync.'), $roadmapUrl),
];

$wizardStepCards = [
    $card($t('Choose'), $t('Start with a supported AI Memory path'), $t('Use project memory, Project Handoff, onboarding, or incident/audit presets instead of inventing a package shape from scratch.')),
    $card($t('Review'), $t('Define the operating profile'), $t('Capture single-user or multi-user ownership, UAI-only or UAI plus Wiki architecture, test posture, deployment strategy, code review, and release gates.')),
    $card($t('Protocol'), $t('Populate the memory rules'), $t('Set source authority, memory-update timing, evidence ledger, conflict-resolution, risk, and rollback rules so the generated profile is usable on day one.')),
    $card($t('Guard'), $t('Make trust boundaries visible'), $t('Capture audience, sensitivity, owner, next actor, redaction rules, checksum review, and source-link expectations before sharing.')),
    $card($t('Brief'), $t('Tell the receiver how to start'), $t('Generate .uai/receiver-brief.uai so the next human or AI sees read order, first-response rules, support boundaries, and targeted-check expectations.')),
    $card($t('Long memory'), $t('Decide whether long memory exists'), $t('Leave this off by default. If the project already uses or deliberately chooses durable memory, add the semantic pointer ledger that keeps long memory background until promoted.')),
    $card($t('Export'), $t('Leave with files, not promises'), $t('Use the live desktop preview to inspect the startup packet, system profile, receiver brief, overlay, and long-term pointer ledger required for durable-memory configuration before copying or downloading.')),
];

$wizardOutputCards = [
    $card($t('Best first share'), $t('Startup packet'), $t('.uai/startup-packet.uai embeds the receiver brief, manifest overlay, selected file list, and long-term pointer ledger required for durable-memory configuration.')),
    $card($t('Always generated'), $t('System profile'), $t('.uai/system-profile.uai turns users, tests, deployment, code review, source authority, evidence, conflict, risk, rollback, and placeholders into a populated operating file.')),
    $card($t('Always generated'), $t('Receiver brief'), $t('A .uai handoff that tells the next actor what to read, what not to assume, and which checks to name before broad work.')),
    $card($t('Always generated'), $t('Short-term memory'), $t('.uai/short-term-memory.uai keeps current working truth in the canonical folder and tells agents to migrate or retire legacy memory folders instead of scattering notes.')),
    $card($t('JSON export'), $t('Package model'), $t('A structured record of the selected bundle, audience, sensitivity, review gates, protocol choices, and generated-file policy.')),
    $card($t('JSON export'), $t('Manifest overlay'), $t('Local wizard choices that travel beside the canonical starter ZIP without pretending to be a hosted importer.')),
    $card($t('Registry output'), $t('Canonical starter ZIP'), $t('The supported starter bundle generated from canonical templates, visible samples, and deterministic manifests.')),
    $card($t('Required for durable memory'), $t('Long-term pointer ledger'), $t('A semantic pointer ledger only for projects that already use or deliberately choose durable memory; it never creates automatic sync.')),
];

$coreRecordCards = [
    $card($t('Build first'), $t('AI Memory Package Wizard'), $t('Build an AI Memory package by turning a supported memory preset into a package model, manifest overlay, copyable files, and canonical ZIP download.'), $aiMemoryWizardUrl),
    $card($t('Communication boundary'), $t('Agent Communication Operating Model'), $t('Agent runtimes execute. UAIX records the reviewed communication, memory, trust, evidence, and handoff boundary.'), $agentCommunicationUrl),
    $card($t('Current standard'), $t('UAI-1 Specification'), $t('Canonical envelope, profile, lifecycle, trust, error, and conformance requirements.'), $uai1Url),
    $card($t('Start here'), $t('Get Started'), $t('The shortest orientation route from the plain-English model to a first proof run.'), $getStartedUrl),
    $card($t('Validator'), $t('Run the Validator'), $t('Check keyed, minified-keyed, and keyless UAI-1 packets against the current public record.'), $validatorUrl),
    $card($t('Schemas'), $t('Schema Records'), $t('Resolve the current schema targets before claiming a packet follows UAI-1.'), $schemasUrl),
    $card($t('Examples'), $t('Examples and Fixtures'), $t('Compare candidate messages with public request, response, task-status, and error fixtures.'), $examplesUrl),
    $card($t('Conformance Pack'), $t('Reusable Proof Packet'), $t('Download the current bundle for release review, regression checks, and implementation evidence.'), $conformancePackUrl),
    $card($t('Governance'), $t('Governance and Changelog'), $t('Read the release trail and authority posture before widening support claims.'), $governanceUrl),
    $card($t('Roadmap'), $t('Today, Next, Planned'), $t('Separate today-focus proof paths from future SDK, CLI, generator, bridge, and certification work.'), $roadmapUrl),
];

$complementCards = [
    ['title' => $t('MCP'), 'detail' => $t('UAIX complements tool-context protocols by publishing a portable exchange and evidence record above runtime coordination.')],
    ['title' => $t('A2A'), 'detail' => $t('UAIX can describe message evidence and release boundaries while runtime agent-to-agent transport evolves separately.')],
    ['title' => $t('OpenAPI'), 'detail' => $t('OpenAPI describes routes; UAI-1 describes the exchange envelope, trust metadata, and conformance evidence those routes carry.')],
    ['title' => $t('DID/VC'), 'detail' => $t('UAI-1 leaves credential systems external while preserving trust-channel references that reviewers can inspect.')],
    ['title' => $t('Trace Context'), 'detail' => $t('Trace identifiers stay visible in the conversation and provenance layer instead of disappearing into private logs.')],
    ['title' => $t('Problem Details'), 'detail' => $t('Typed, path-aware errors borrow the spirit of problem-details responses without turning UAIX into a runtime replacement.')],
];

$nonClaimCards = [
    ['title' => $t('No certification program today.'), 'detail' => $t('Conformance evidence is published; formal certification remains planned until program rules, tooling, and review behavior exist publicly.')],
    ['title' => $t('Does not replace runtime protocols.'), 'detail' => $t('UAIX standardizes the public exchange record and evidence trail; teams still choose their orchestration and transport systems.')],
    ['title' => $t('Bridge profiles require evidence.'), 'detail' => $t('Bridge examples and implementation tracks exist, but broader formal profile claims wait for fixtures, validator behavior, and release notes.')],
];

$handoffCards = [
    $card($t('Guided builder'), $t('Package Wizard'), $t('Pick a supported AI Memory preset, tune the review boundary, inspect the deck, and export the current starter packet.'), $aiMemoryWizardUrl),
    $card($t('Transfer subtype'), $t('Project Handoff'), $t('AGENTS.md plus .uai context files for transferring project ownership between agents, teams, or companies.'), $projectHandoffUrl),
    $card($t('Front door'), $t('AGENTS.md guidance'), $t('The public rules for reading agent handoff instructions, linked .uai records, and repository context safely.'), $agentsMdUrl),
    $card($t('Human companion'), $t('readme.human'), $t('Human briefing guidance that helps people understand what the AI sees without overriding project rules.'), $projectHandoffUrl),
    $card($t('Dropped files'), $t('File Handoff'), $t('The AGENTS.md-triggered intake pattern for reviewing new content and improvement files during normal handoff load.'), $agentFileHandoffUrl),
    $card($t('Portable memory'), $t('AI Memory'), $t('The broader portable memory framing with supported starter bundle shapes generated from canonical samples.'), $aiMemoryUrl),
];

$orientationCards = [
    ['title' => $t('What it covers'), 'detail' => $t('A versioned public exchange contract for identity, conversation state, delivery semantics, trust metadata, payloads, outputs, and errors.')],
    ['title' => $t('How to verify it'), 'detail' => $t('Read the spec, compare against the published examples and field registry, and run the validator before making support claims.')],
    [
        'title' => $t('Who publishes it'),
        'detail' => sprintf(
            $t('Current published attribution: %s. Use References and Contributors plus Governance for the public ownership and release record.'),
            $currentAttribution
        ),
    ],
    ['title' => $t('What it complements'), 'detail' => $t('UAI-1 complements orchestration, tool, and identity systems by standardizing the public exchange and release record instead of replacing every runtime protocol.')],
];

$proofLinks = [
    $card('', $t('AI Memory Package Wizard'), $t('Build an AI Memory package for writing, art, video, research, software and other projects, with review metadata and canonical ZIP links.'), $aiMemoryWizardUrl),
    $card('', $t('Agent Communication Operating Model'), $t('Agent runtimes execute. UAIX records the reviewed communication, memory, trust, evidence, and handoff boundary.'), $agentCommunicationUrl),
    $card('', $t('Get Started'), $t('Take the shortest public path from "what is this?" to a first validator-backed proof run.'), $getStartedUrl),
    $card('', $t('Validator workbench'), $t('Run a candidate message against the current public schemas and profiles.'), $validatorUrl),
    $card('', $t('Examples and fixtures'), $t('See concrete keyed and keyless exchanges, including the async task-status profile.'), $examplesUrl),
    $card('', $t('Field registry'), $t('Resolve the public field order for compact keyless transport and nested body structures.'), $fieldRegistryUrl),
    $card('', $t('Implementation tracks'), $t('See the native publication and .NET bridge support boundaries.'), $implementationsUrl),
    $card('', $t('API Reference'), $t('Open the live route inventory, starter requests, and OpenAPI export for machine-facing onboarding.'), $apiReferenceUrl),
    $card('', $t('Conformance Pack'), $t('Download the current reusable proof packet for release review, regression work, and public handoff.'), $conformancePackUrl),
    $card('', $t('Roadmap'), $t('Separate current support from next, planned, and research-track interoperability work.'), $roadmapUrl),
];

$homeAudienceCards = [
    ['title' => $t('Agentic system evidence'), 'detail' => $t('Use UAIX when runtime instructions, tool results, memory, approvals, or task state need to become a portable record without turning UAIX into the runtime.')],
    ['title' => $t('Async and high-accountability workflows'), 'detail' => $t('Use UAI-1 when delivery mode, acknowledgements, task progress, provenance, and typed failures need to stay reviewable instead of implicit.')],
    ['title' => $t('Cross-team handoff and support claims'), 'detail' => $t('Use the public record when a team needs validator-backed evidence, named implementation lanes, project-memory handoff, and a release trail others can inspect directly.')],
];

$launchSurfaceLinks = [
    $card('', $t('API Reference'), $t('Human-readable route handbook for discovery, schemas, validator runs, OpenAPI export, and conformance-pack assembly.'), $apiReferenceUrl),
    $card('', $t('OpenAPI JSON'), $t('Machine-facing OpenAPI 3.1 export for the current UAIX REST surface.'), $openApiUrl),
    $card('', $t('Conformance Pack'), $t('Reusable packet of the current public schemas, registry records, fixtures, and launch pointers.'), $conformancePackUrl),
    $card('', $t('Conformance Pack JSON'), $t('Open the machine-readable release packet directly when launch review needs automation-friendly proof.'), $conformancePackRouteUrl),
    $card('', $t('Roadmap JSON'), $t('Resolve priorities, normalization boundaries, metrics, and non-claims as a machine-readable planning record.'), $roadmapRouteUrl),
];

$trustSurfaceLinks = [
    $card('', $t('Policy and Security'), $t('Launch-stage public posture for licensing, privacy, accessibility, analytics, and security-sensitive release work.'), $policySecurityUrl),
    $card('', $t('Governance'), $t('See current authority posture, change discipline, and what remains future work instead of implied structure.'), $governanceUrl),
    $card('', $t('References and Contributors'), $t('Resolve the current public handoff packet, discovery links, attribution record, and citation path.'), $referencesUrl),
    $card('', $t('Changelog'), $t('Use the dated release trail when trust posture or support claims change between site updates.'), $changelogUrl),
    $card('', $t('Roadmap'), $t('Read the public future-work boundary before repeating planned interoperability claims.'), $roadmapUrl),
];

$jsonCallouts = [
    ['label' => $t('profile'), 'detail' => $t('Tells the validator which published UAI-1 message profile to apply.')],
    ['label' => $t('conversation'), 'detail' => $t('Keeps multi-turn exchange state explicit instead of leaving workflow continuity implicit.')],
    ['label' => $t('delivery'), 'detail' => $t('Declares sync versus async mode, priority, expiry, and acknowledgement expectations.')],
    ['label' => $t('trust.auth_scheme'), 'detail' => $t('Makes the surrounding trust layer reviewable instead of assuming out-of-band identity context.')],
    ['label' => $t('provenance.trace_id'), 'detail' => $t('Keeps the exchange tied to an auditable request and lineage trail.')],
    ['label' => $t('integrity.checksum'), 'detail' => $t('Anchors the message to a reproducible, reviewable record.')],
];

$fitCards = [
    ['title' => $t('Async task visibility'), 'detail' => $t('UAI-1 now publishes a dedicated task-status profile so long-running work can stay on the public record instead of disappearing into private workflow state.')],
    ['title' => $t('Field-order governance'), 'detail' => $t('Keyless transport stays usable because the public field registry now maps envelope order and profile body order explicitly.')],
    ['title' => $t('Trust without lock-in'), 'detail' => $t('The envelope carries trust hints and replay-window metadata while leaving room for companion credential and transport systems.')],
    ['title' => $t('Problem-details style errors'), 'detail' => $t('Errors are now richer, typed, and path-aware so downstream teams can react mechanically instead of parsing vague failure text.')],
    ['title' => $t('Roadmap-backed boundaries'), 'detail' => $t('Future compact, bridge, validator, and developer-kit ideas now point to a public roadmap instead of living only in background notes.')],
];

$contractLayers = [
    ['title' => $t('Cross-boundary agent handoffs'), 'detail' => $t('Adopt UAI-1 first when the exchange needs to travel between teams, services, or audit contexts without losing its meaning.')],
    ['title' => $t('Runtime-plus-public contract stacks'), 'detail' => $t('Use it beside MCP, A2A, and local orchestrators when runtime coordination is already solved but the public exchange still needs a portable record.')],
    ['title' => $t('Async, regulated, or review-heavy flows'), 'detail' => $t('Prioritize UAI-1 when teams need explicit provenance, typed failures, trust posture, or task-state visibility before a workflow can be called supportable.')],
    ['title' => $t('Release-ready implementation programs'), 'detail' => $t('Start here when a public implementation needs validator evidence, a conformance packet, and a named release lane before wider ecosystem claims are made.')],
    ['title' => $t('Roadmap-governed expansion'), 'detail' => $t('Use the roadmap to decide when A2A, MCP, compact-transfer, SDK, CLI, or binary-envelope ideas have enough public proof to move forward.')],
];

$proofSteps = [
    $card('1', $t('Pick a message profile.'), $t('Start with a published UAI-1 profile and the record family that matches the exchange you need to prove.'), $registryUrl),
    $card('2', $t('Compare it with schemas and examples.'), $t('Resolve the schema, registry entry, and one fixture before writing or mapping your candidate packet.'), $schemasUrl),
    $card('3', $t('Run validator evidence.'), $t('Validate keyed, minified-keyed, or keyless JSON against the current public UAI-1 records.'), $validatorUrl),
    $card('4', $t('Attach the result to implementation or handoff records.'), $t('Carry the exported result into Conformance Pack, implementation track, changelog, or Project Handoff evidence.'), $conformancePackUrl),
];

$protocolFitRows = [
    [
        'label' => $t('Primary role'),
        'uai_1' => $t('Portable public exchange, trust declaration, async-delivery, and release-evidence record.'),
        'mcp' => $t('Host-client-server tool sessions and capability negotiation inside an application boundary.'),
        'a2a' => $t('Agent discovery, delegation, and task-flow coordination across cooperating systems.'),
        'openapi' => $t('Route-level HTTP API description for onboarding, documentation, and client generation.'),
    ],
    [
        'label' => $t('Best when'),
        'uai_1' => $t('Another team needs a citable message contract and validator-backed evidence.'),
        'mcp' => $t('One host application needs local tool, resource, or model integration.'),
        'a2a' => $t('Multiple agents need explicit handoff, delegation, and task-state coordination.'),
        'openapi' => $t('You need a documented HTTP surface, including the UAIX machine-facing REST routes.'),
    ],
    [
        'label' => $t('Carries on the record'),
        'uai_1' => $t('Identity, workflow continuity, trust posture, provenance, typed errors, and conformance evidence.'),
        'mcp' => $t('Tools, resources, prompts, and runtime session capabilities within the host boundary.'),
        'a2a' => $t('Agent capabilities, task lifecycles, delegation state, and inter-agent coordination.'),
        'openapi' => $t('Endpoints, methods, parameters, request bodies, responses, and auth schemes for an API.'),
    ],
    [
        'label' => $t('Does not try to replace'),
        'uai_1' => $t('Transport choice, local orchestration, a single credential stack, or the runtime tool bus itself.'),
        'mcp' => $t('Portable public release records or validator-backed support claims outside the local session boundary.'),
        'a2a' => $t('A general-purpose public message envelope or long-term release-evidence record.'),
        'openapi' => $t('Message-level provenance, portable trust posture, or validator-driven interoperability evidence.'),
    ],
];

?>
<main id="primary" class="site-content site-content--home">
    <section class="front-masthead" data-introduction="plain">
        <div class="uaix-container front-masthead__grid">
            <div class="front-masthead__main">
                <p class="entry-kicker"><?= $escape($eyebrow) ?></p>
                <h1 class="front-masthead__title"><?= $escape($heroTitle) ?></h1>
                <div class="front-masthead__lede">
                    <?php foreach (explode("\n\n", $heroText) as $paragraph): ?>
                        <p><?= $escape($paragraph) ?></p>
                    <?php endforeach; ?>
                </div>

                <div class="front-masthead__actions">
                    <a class="uaix-button uaix-button--secondary" href="/docs/project-types/book-workspace/index.html">Book writing workspace (English pilot)</a>
                    <a class="uaix-button uaix-button--primary" href="<?= $escape($primaryCtaUrl) ?>"><?= $escape($primaryCtaLabel) ?></a>
                    <a class="uaix-button uaix-button--secondary" href="<?= $escape($secondaryCtaUrl) ?>"><?= $escape($secondaryCtaLabel) ?></a>
                </div>
                <p data-session-handoff-links><a href="/en-us/tools/ai-memory-setup-url-builder/?operation=reinforce-and-clean-for-pre-handoff">Reinforce and Clean for Pre-Handoff</a> · <a href="/en-us/tools/ai-memory-setup-url-builder/?operation=restore-from-handoff">Restore from Handoff</a></p>
                <p class="front-masthead__compatibility"><?= $escape($t('Works alongside MCP, A2A, and existing AI frameworks.')) ?></p>
                <a class="front-masthead__validator" href="<?= $escape($validatorUrl) ?>"><?= $escape($validatorCtaLabel) ?></a>
                <?php if (trim($missionNote) !== ''): ?>
                    <p class="front-mission-note"><a href="<?= $escape($missionUrl) ?>"><?= $escape($missionNote) ?></a></p>
                <?php endif; ?>
                <div class="front-plate">
                    <p class="front-plate__label"><?= $escape($t('What UAI-1 is')) ?></p>
                    <p class="front-plate__statement"><?= $escape($t('The portable evidence and handoff layer for agentic systems that need a reviewable public record.')) ?></p>
                    <div class="front-plate__meta">
                        <span><?= $escape($t('Open standard')) ?></span>
                        <span><?= $escape($t('Current version: UAI-1')) ?></span>
                        <span><?= $escape($t('Clean citable URLs')) ?></span>
                    </div>
                </div>

                <nav class="front-task-lanes" aria-label="<?= $escape($t('Fast task paths')) ?>">
                    <?php foreach ($heroTaskLanes as $item): ?>
                        <a class="front-task-lane" href="<?= $escape($item['url']) ?>">
                            <span><?= $escape($item['label']) ?></span>
                            <strong><?= $escape($item['title']) ?></strong>
                            <small><?= $escape($item['detail']) ?></small>
                        </a>
                    <?php endforeach; ?>
                </nav>

                <div class="front-facts">
                    <?php foreach ($statusItems as $item): ?>
                        <div class="front-facts__item">
                            <span><?= $escape($item['label']) ?></span>
                            <strong><?= $escape($item['value']) ?></strong>
                        </div>
                    <?php endforeach; ?>
                </div>

                <div class="front-agent-paths" aria-label="<?= $escape($t('Human and AI wizard entry paths')) ?>">
                    <a class="front-agent-path" href="<?= $escape($aiMemoryWizardLoopsUrl) ?>">
                        <img src="<?= $escape($humanWizardAssetUrl) ?>" width="896" height="504" loading="lazy" decoding="async" alt="<?= $escape($t('Human visual entry for the UAI AI Memory Package Wizard')) ?>">
                        <span><?= $escape($t('Human wizard')) ?></span>
                        <strong><?= $escape($t('Build the package in the browser')) ?></strong>
                        <small><?= $escape($t('Use the guided controls to choose a preset, review generated files, and download the matching canonical starter ZIP.')) ?></small>
                    </a>
                    <a class="front-agent-path" href="<?= $escape($aiMemorySetupUrlBuilderUrl) ?>">
                        <img src="<?= $escape($agentWizardAssetUrl) ?>" width="896" height="504" loading="lazy" decoding="async" alt="<?= $escape($t('AI agent visual entry for the AI Memory Setup URL Builder')) ?>">
                        <span><?= $escape($t('AI agent setup')) ?></span>
                        <strong><?= $escape($t('Build the agent setup URL')) ?></strong>
                        <small><?= $escape($t('People who choose the AI Agent image open the Setup URL Builder to select options and copy the exact URL or tailored prompt for an agent.')) ?></small>
                    </a>
                </div>
            </div>

            <aside class="front-masthead__aside">
                <section class="institutional-card institutional-card--accent institutional-card--dense">
                    <p class="institutional-card__label"><?= $escape($t('Current publication')) ?></p>
                    <h2><?= $escape($t('Current: UAI-1')) ?></h2>
                    <p><?= $escape(
                        isset($latestReleaseBuild['summary']) && is_string($latestReleaseBuild['summary'])
                            ? $latestReleaseBuild['summary']
                            : $t('UAI-1 is the current published UAI release on UAIX. The public record now includes the specification, schemas, the field registry, transport bindings, trust channels, the error registry, conformance levels, examples, validator guidance, implementation tracks, and the changelog.')
                    ) ?></p>
                    <dl class="front-release-panel">
                        <div>
                            <dt><?= $escape($t('Current version')) ?></dt>
                            <dd><?= $escape($t('UAI-1')) ?></dd>
                        </div>
                        <?php if (isset($latestReleaseBuild['version']) && is_scalar($latestReleaseBuild['version']) && (string) $latestReleaseBuild['version'] !== ''): ?>
                            <div>
                                <dt><?= $escape($t('Latest build')) ?></dt>
                                <dd><?= $escape((string) $latestReleaseBuild['version']) ?></dd>
                            </div>
                        <?php endif; ?>
                        <div>
                            <dt><?= $escape($t('Canonical status')) ?></dt>
                            <dd><?= $escape($t('UAIX.org source of truth')) ?></dd>
                        </div>
                        <div>
                            <dt><?= $escape($t('Evidence')) ?></dt>
                            <dd><?= $escape($t('Validator-backed records')) ?></dd>
                        </div>
                        <div>
                            <dt><?= $escape($t('Route shape')) ?></dt>
                            <dd><?= $escape($t('Clean /en-us/... public routes')) ?></dd>
                        </div>
                    </dl>
                    <p class="institutional-card__supporting">
                        <?= $escape($t('Current published attribution:')) ?>
                        <a href="<?= $escape($referencesUrl) ?>"><?= $escape($currentAttribution) ?></a>.
                    </p>
                    <ul class="institutional-list">
                        <li><a href="<?= $escape($uai1Url) ?>"><?= $escape($t('Read the canonical specification')) ?></a></li>
                        <li><a href="<?= $escape($changelogUrl) ?>"><?= $escape($t('Follow compatibility and release changes on the changelog')) ?></a></li>
                        <li><a href="<?= $escape($referencesUrl) ?>"><?= $escape($t('Use References and Contributors for attribution and discovery links')) ?></a></li>
                    </ul>
                </section>

                <section class="institutional-card institutional-card--dense">
                    <p class="institutional-card__label"><?= $escape($t('Concrete path')) ?></p>
                    <h2><?= $escape($t('Running proof on the public site')) ?></h2>
                    <ul class="resource-links resource-links--stacked">
                        <?php foreach ($proofLinks as $item): ?>
                            <li>
                                <a href="<?= $escape($item['url']) ?>">
                                    <span class="resource-links__title"><?= $escape($item['title']) ?></span>
                                    <span class="resource-links__code"><?= $escape($t('Open')) ?></span>
                                </a>
                                <small><?= $escape($item['detail']) ?></small>
                            </li>
                        <?php endforeach; ?>
                    </ul>
                </section>
            </aside>
        </div>
    </section>

    <div class="institutional-band">
        <div class="uaix-container">
            <?php $videoLocale = $locale; require dirname(__DIR__) . '/components/explainer-video.php'; ?>
        </div>
    </div>

    <?php if ($locale === 'en-US'): ?>
        <section class="institutional-band" aria-labelledby="hmc-introduction">
            <div class="uaix-container">
                <p class="section__eyebrow">HMC-1 Draft 0.1 · Proposed Draft — Public Review</p>
                <h2 id="hmc-introduction">A Common Language for Humans and Machine Intelligence</h2>
                <p>UAIX is developing principles for clearer communication between people and machine intelligence — from expressing intent and asking questions to giving feedback, correcting mistakes, and preserving understanding.</p>
                <p><a href="<?= $escape($url('human-machine-communication')) ?>">Explore Human–Machine Communication</a></p>
            </div>
        </section>
    <?php endif; ?>

    <section class="institutional-band institutional-band--wizard">
        <div class="uaix-container front-wizard-hook">
            <div class="front-wizard-hook__copy">
                <p class="section__eyebrow"><?= $escape($t('Build first')) ?></p>
                <h2><?= $escape($t('Leave the homepage with a usable AI Memory package')) ?></h2>
                <p><?= $escape($t('The fastest UAIX experience is practical: choose a memory pattern, set ownership and review posture, define source authority, evidence, conflict, risk, and rollback rules, then inspect the startup packet, receiver brief, system profile, overlay JSON, wiki plan required for LLM Wiki configuration, and canonical ZIP link before export. The wizard remains local planning output: no hosted import, repository writes, automatic sync, SDK, CLI, certification, or endorsement.')) ?></p>
                <div class="front-wizard-hook__actions">
                    <a class="uaix-button uaix-button--primary" href="<?= $escape($aiMemoryWizardUrl) ?>"><?= $escape($t('Open the Package Wizard')) ?></a>
                    <a class="uaix-button uaix-button--secondary" href="<?= $escape($aiMemoryUrl) ?>"><?= $escape($t('Understand AI Memory')) ?></a>
                    <a class="uaix-button uaix-button--ghost" href="<?= $escape($llmWikisUrl) ?>" target="_blank" rel="noopener noreferrer"><?= $escape($t('Learn more at LLMWikis.org')) ?></a>
                </div>
                <div class="front-wizard-outputs" aria-label="<?= $escape($t('AI Memory package outputs')) ?>">
                    <?php foreach ($wizardOutputCards as $item): ?>
                        <article class="front-wizard-output">
                            <span><?= $escape($item['label']) ?></span>
                            <strong><?= $escape($item['title']) ?></strong>
                            <small><?= $escape($item['detail']) ?></small>
                        </article>
                    <?php endforeach; ?>
                </div>
            </div>
            <div class="front-wizard-steps" aria-label="<?= $escape($t('AI Memory package steps')) ?>">
                <?php foreach ($wizardStepCards as $item): ?>
                    <article class="front-wizard-step">
                        <span><?= $escape($item['label']) ?></span>
                        <h3><?= $escape($item['title']) ?></h3>
                        <p><?= $escape($item['detail']) ?></p>
                    </article>
                <?php endforeach; ?>
            </div>
        </div>
    </section>

    <section class="institutional-band">
        <div class="uaix-container institutional-main institutional-main--full">
            <section class="uaix-proof-path uaix-proof-path--home" aria-labelledby="uaix-proof-path-title">
                <div class="uaix-proof-path__header">
                    <p class="uaix-proof-path__eyebrow"><?= $escape($t('Proof path')) ?></p>
                    <h2 id="uaix-proof-path-title"><?= $escape($t('Four-step proof path')) ?></h2>
                    <p><?= $escape($t('Move from "What is this?" to one validator-backed packet while keeping current, next, and planned support boundaries visible.')) ?></p>
                </div>
                <ol class="uaix-proof-path__steps">
                    <?php foreach ($proofSteps as $item): ?>
                        <li class="uaix-proof-path__step">
                            <a href="<?= $escape($item['url']) ?>">
                                <span class="uaix-proof-path__number"><?= $escape($item['label']) ?></span>
                                <span class="uaix-proof-path__copy">
                                    <strong><?= $escape($item['title']) ?></strong>
                                    <small><?= $escape($item['detail']) ?></small>
                                </span>
                            </a>
                        </li>
                    <?php endforeach; ?>
                </ol>
            </section>

            <section class="institutional-section">
                <div class="institutional-section__header">
                    <p class="section__eyebrow"><?= $escape($t('Core record links')) ?></p>
                    <h2><?= $escape($t('The shortest path through the current public record')) ?></h2>
                </div>
                <p><?= $escape($t('Start with the pages that explain what UAI-1 is, how it is validated, what is currently supported, and where the public release trail lives. Record codes remain available for citation, but the human label comes first.')) ?></p>
                <p><?= $escape($t('Machine readers can start from')) ?> <a href="<?= $escape($catalogRouteUrl) ?>"><code>/wp-json/uaix/v1/catalog</code></a> <?= $escape($t('or')) ?> <a href="<?= $escape($discoveryRouteUrl) ?>"><code>/wp-json/uaix/v1/discovery</code></a><?= $escape($t(', then resolve the same schemas, examples, validator, OpenAPI, roadmap, and conformance-pack records without scraping navigation text.')) ?></p>

                <div class="front-record-grid" aria-label="<?= $escape($t('Core public records')) ?>">
                    <?php foreach ($coreRecordCards as $item): ?>
                        <a class="front-record-card" href="<?= $escape($item['url']) ?>">
                            <span><?= $escape($item['label']) ?></span>
                            <strong><?= $escape($item['title']) ?></strong>
                            <small><?= $escape($item['detail']) ?></small>
                        </a>
                    <?php endforeach; ?>
                </div>

                <div class="reference-register">
                    <?php foreach ($referenceRegister as $item): ?>
                        <div class="reference-register__row">
                            <div class="reference-register__copy">
                                <div class="reference-register__heading">
                                    <h3><?= $escape($item['title']) ?></h3>
                                    <span class="reference-register__code"><?= $escape($item['code']) ?></span>
                                </div>
                                <p><?= $escape($item['detail']) ?></p>
                            </div>
                            <div class="reference-register__type"><?= $escape($item['type']) ?></div>
                            <a class="reference-register__link" href="<?= $escape($item['url']) ?>"><?= $escape($t('Open record')) ?></a>
                        </div>
                    <?php endforeach; ?>
                </div>
            </section>

            <section class="institutional-section institutional-section--dual">
                <div>
                    <div class="institutional-section__header">
                        <p class="section__eyebrow"><?= $escape($t('Who It Helps First')) ?></p>
                        <h2><?= $escape($t('Use UAI-1 when the exchange has to stay portable, reviewable, and publishable')) ?></h2>
                    </div>
                    <p><?= $escape($t('The fastest way to understand fit is to ask whether the record must travel beyond one tool session or one runtime boundary. When the answer is yes, UAIX gives that exchange a stable public contract and evidence path.')) ?></p>
                    <div class="summary-grid">
                        <?php foreach ($homeAudienceCards as $item): ?>
                            <div class="summary-grid__card">
                                <h3><?= $escape($item['title']) ?></h3>
                                <p><?= $escape($item['detail']) ?></p>
                            </div>
                        <?php endforeach; ?>
                    </div>
                </div>

                <div>
                    <div class="institutional-section__header">
                        <p class="section__eyebrow"><?= $escape($t('Standards Record Map')) ?></p>
                        <h2><?= $escape($t('Canonical pages first, explanatory pages second')) ?></h2>
                    </div>
                    <p><?= $escape($t('Use canonical records for claims that others must rely on. Use reports, roadmap pages, and explanatory guidance to understand direction without treating planned work as shipped support.')) ?></p>
                    <ul class="resource-links resource-links--stacked">
                        <?php foreach (array_slice($proofLinks, 0, 6) as $item): ?>
                            <li>
                                <a href="<?= $escape($item['url']) ?>">
                                    <span class="resource-links__title"><?= $escape($item['title']) ?></span>
                                    <span class="resource-links__code"><?= $escape($t('Open')) ?></span>
                                </a>
                                <small><?= $escape($item['detail']) ?></small>
                            </li>
                        <?php endforeach; ?>
                    </ul>
                </div>
            </section>

            <section class="institutional-section uai-protocol-surface">
                <div class="institutional-section__header">
                    <p class="section__eyebrow"><?= $escape($t('Protocol fit')) ?></p>
                    <h2><?= $escape($t('When to use UAI-1 vs MCP, A2A, and OpenAPI')) ?></h2>
                    <p><?= $escape($t('Use this decision table when you need to explain quickly why UAIX publishes UAI-1 beside MCP, A2A, and the live OpenAPI route surface.')) ?></p>
                </div>
                <div class="uai-fit-table-wrapper">
                    <table class="uai-fit-table uai-fit-table--starter">
                        <thead>
                            <tr>
                                <th scope="col"><?= $escape($t('Comparison point')) ?></th>
                                <th scope="col"><?= $escape($t('UAI-1')) ?></th>
                                <th scope="col"><?= $escape($t('MCP')) ?></th>
                                <th scope="col"><?= $escape($t('A2A')) ?></th>
                                <th scope="col"><?= $escape($t('OpenAPI')) ?></th>
                            </tr>
                        </thead>
                        <tbody>
                            <?php foreach ($protocolFitRows as $row): ?>
                                <tr>
                                    <th scope="row"><?= $escape($row['label']) ?></th>
                                    <td><?= $escape($row['uai_1']) ?></td>
                                    <td><?= $escape($row['mcp']) ?></td>
                                    <td><?= $escape($row['a2a']) ?></td>
                                    <td><?= $escape($row['openapi']) ?></td>
                                </tr>
                            <?php endforeach; ?>
                        </tbody>
                    </table>
                </div>
                <p class="uai-fit-caption"><strong><?= $escape($t('Typical combination:')) ?></strong> <?= $escape($t('use MCP or A2A for runtime coordination, UAI-1 for the portable public record, and OpenAPI for the route-level HTTP description when an API is involved.')) ?></p>
                <div class="uai-protocol-actions">
                    <a class="uaix-button uaix-button--secondary" href="<?= $escape($uai1Url) ?>"><?= $escape($t('Read UAI-1')) ?></a>
                    <a class="uaix-button uaix-button--ghost" href="<?= $escape($apiReferenceUrl) ?>"><?= $escape($t('Open API reference page')) ?></a>
                    <a class="uaix-button uaix-button--ghost" href="<?= $escape($validatorUrl) ?>"><?= $escape($t('Open validator page')) ?></a>
                </div>
            </section>

            <section class="institutional-section institutional-section--dual">
                <div>
                    <div class="institutional-section__header">
                        <p class="section__eyebrow"><?= $escape($t('What UAIX Complements')) ?></p>
                        <h2><?= $escape($t('UAI-1 sits beside runtime and trust systems instead of pretending to replace them')) ?></h2>
                    </div>
                    <p><?= $escape($t('Use UAIX for the public exchange contract, evidence trail, and release record. Use the companion systems for their own runtime, route, identity, trace, and error semantics.')) ?></p>
                    <div class="front-boundary-grid">
                        <?php foreach ($complementCards as $item): ?>
                            <article class="front-boundary-card">
                                <h3><?= $escape($item['title']) ?></h3>
                                <p><?= $escape($item['detail']) ?></p>
                            </article>
                        <?php endforeach; ?>
                    </div>
                    <p class="front-boundary-note"><a href="<?= $escape($standardsFitUrl) ?>"><?= $escape($t('Open Standards Fit')) ?></a></p>
                </div>

                <div>
                    <div class="institutional-section__header">
                        <p class="section__eyebrow"><?= $escape($t('What UAIX Does Not Claim')) ?></p>
                        <h2><?= $escape($t('Support boundaries stay explicit until the public record widens')) ?></h2>
                    </div>
                    <div class="front-boundary-grid front-boundary-grid--claims">
                        <?php foreach ($nonClaimCards as $item): ?>
                            <article class="front-boundary-card front-boundary-card--claim">
                                <h3><?= $escape($item['title']) ?></h3>
                                <p><?= $escape($item['detail']) ?></p>
                            </article>
                        <?php endforeach; ?>
                    </div>
                    <p class="front-boundary-note"><a href="<?= $escape($roadmapUrl) ?>"><?= $escape($t('Open Roadmap boundaries')) ?></a></p>
                </div>
            </section>

            <?php if ($locale !== 'zh-CN'): ?>
                <section class="institutional-section" data-uaix-home-release-credibility="1">
                    <div class="institutional-section__header">
                        <p class="section__eyebrow"><?= $escape($t('Current Implementation Record')) ?></p>
                        <h2><?= $escape($t('Why UAI-1 is implementation-ready')) ?></h2>
                    </div>
                    <p><?= $escape($t('UAI-1 is no longer just a message shell with better examples. The current public record now gives implementers the envelope, operating guidance, and support-claim layer as well: transport bindings, trust channels, typed error codes, conformance levels, field-order governance, async workflow fixtures, and validator evidence.')) ?></p>
                    <div class="summary-grid">
                        <div class="summary-grid__card">
                            <h3><?= $escape($t('Clearer transport fit')) ?></h3>
                            <p><?= $escape($t('The current contract now publishes transport bindings so keyed and keyless JSON, accepted async responses, and trace context travel with named public guidance instead of local guesswork.')) ?></p>
                        </div>
                        <div class="summary-grid__card">
                            <h3><?= $escape($t('Trust without stack lock-in')) ?></h3>
                            <p><?= $escape($t('UAI-1 now describes trust channels and companion credential expectations so teams can publish auditable identity posture without forcing one universal identity stack.')) ?></p>
                        </div>
                        <div class="summary-grid__card">
                            <h3><?= $escape($t('Better machine failure handling')) ?></h3>
                            <p><?= $escape($t('The validator and')) ?> <a href="<?= $escape($validatorUrl) ?>"><?= $escape($t('UAI error flow')) ?></a> <?= $escape($t('now sit beside a public error registry and conformance ladder so failure handling and support claims are easier to automate responsibly.')) ?></p>
                        </div>
                        <div class="summary-grid__card">
                            <h3><?= $escape($t('Credible support boundaries')) ?></h3>
                            <p><a href="<?= $escape($implementationsUrl) ?>"><?= $escape($t('Implementations')) ?></a> <?= $escape($t('still scopes the real support boundary, but it now sits beside a much more complete protocol operating layer instead of carrying that burden alone.')) ?></p>
                        </div>
                    </div>
                    <p><?= $escape($t('That gives UAIX a clearer fit next to A2A, MCP, orchestration, tracing, and credential systems: those systems can keep their runtime roles while UAI-1 carries the portable public exchange and release record.')) ?></p>
                </section>
            <?php endif; ?>

            <section class="institutional-section institutional-section--dual">
                <div>
                    <div class="institutional-section__header">
                        <p class="section__eyebrow"><?= $escape($t('Launch Kit')) ?></p>
                        <h2><?= $escape($t('Machine-facing surfaces for real implementation work')) ?></h2>
                    </div>
                    <p><?= $escape($t('The public site now ships a route-level handbook, an OpenAPI export, and a reusable conformance packet so implementers can move from reading to automation without guessing at the live contract.')) ?></p>
                    <ul class="resource-links resource-links--stacked">
                        <?php foreach ($launchSurfaceLinks as $item): ?>
                            <li>
                                <a href="<?= $escape($item['url']) ?>">
                                    <span class="resource-links__title"><?= $escape($item['title']) ?></span>
                                    <span class="resource-links__code"><?= $escape($t('Open')) ?></span>
                                </a>
                                <small><?= $escape($item['detail']) ?></small>
                            </li>
                        <?php endforeach; ?>
                    </ul>
                </div>

                <div>
                    <div class="institutional-section__header">
                        <p class="section__eyebrow"><?= $escape($t('Trust Surface')) ?></p>
                        <h2><?= $escape($t('Launch-stage policy and release posture')) ?></h2>
                    </div>
                    <p><?= $escape($t('The launch story is stronger when trust posture is visible alongside the technical record. These pages now carry the current public answer on ownership, policy limits, and release discipline.')) ?></p>
                    <ul class="resource-links resource-links--stacked">
                        <?php foreach ($trustSurfaceLinks as $item): ?>
                            <li>
                                <a href="<?= $escape($item['url']) ?>">
                                    <span class="resource-links__title"><?= $escape($item['title']) ?></span>
                                    <span class="resource-links__code"><?= $escape($t('Open')) ?></span>
                                </a>
                                <small><?= $escape($item['detail']) ?></small>
                            </li>
                        <?php endforeach; ?>
                    </ul>
                </div>
            </section>

            <section class="institutional-section">
                <div class="institutional-section__header">
                    <p class="section__eyebrow"><?= $escape($t('Developer Handoff')) ?></p>
                    <h2><?= $escape($t('AI Memory, Project Handoff, AGENTS.md, readme.human, and File Handoff in one map')) ?></h2>
                </div>
                <p><?= $escape($t('AI Memory is the broad portable context framing. Project Handoff is the transfer-of-ownership configuration. File Handoff is the dropped-file intake pattern. Each remains evidence-bound to public UAIX records instead of becoming an unsupported generator, SDK, or certification claim.')) ?></p>
                <div class="front-handoff-grid">
                    <?php foreach ($handoffCards as $item): ?>
                        <a class="front-handoff-card" href="<?= $escape($item['url']) ?>">
                            <span><?= $escape($item['label']) ?></span>
                            <strong><?= $escape($item['title']) ?></strong>
                            <small><?= $escape($item['detail']) ?></small>
                        </a>
                    <?php endforeach; ?>
                </div>
            </section>

            <section class="institutional-section institutional-section--dual">
                <div>
                    <div class="institutional-section__header">
                        <p class="section__eyebrow"><?= $escape($t('How To Read It')) ?></p>
                        <h2><?= $escape($t('Standards record first, platform story second')) ?></h2>
                    </div>
                    <p><?= $escape($t('UAIX is the public standards site for UAI. UAI-1 is the current release. The site is strongest when readers can move quickly from a plain-language definition to the concrete proof surface: schemas, field-order governance, examples, validator output, support boundaries, and the current release trail.')) ?></p>
                    <div class="summary-grid">
                        <?php foreach ($orientationCards as $item): ?>
                            <div class="summary-grid__card">
                                <h3><?= $escape($item['title']) ?></h3>
                                <p><?= $escape($item['detail']) ?></p>
                            </div>
                        <?php endforeach; ?>
                    </div>
                </div>

                <div>
                    <div class="institutional-section__header">
                        <p class="section__eyebrow"><?= $escape($t('Example Exchange')) ?></p>
                        <h2><?= $escape($t('A copyable, readable exchange record')) ?></h2>
                    </div>
                    <div class="reference-exchange-panels">
                        <div class="document-panel uaix-json-panel">
                            <div class="document-panel__meta">
                                <div>
                                    <span><?= $escape($t('Message example')) ?></span>
                                    <strong><?= $escape($t('JSON exchange')) ?></strong>
                                </div>
                                <button class="uaix-copy-button" type="button" data-copy-target="uaix-home-example-keyed" data-copied-label="<?= $escape($t('Copied')) ?>"><?= $escape($t('Copy JSON')) ?></button>
                            </div>
                            <pre><code id="uaix-home-example-keyed" class="uaix-json-code"><?= $escape($sampleExchange) ?></code></pre>
                            <ul class="uaix-json-callouts">
                                <?php foreach ($jsonCallouts as $item): ?>
                                    <li>
                                        <strong><?= $escape($item['label']) ?></strong>
                                        <span><?= $escape($item['detail']) ?></span>
                                    </li>
                                <?php endforeach; ?>
                            </ul>
                        </div>

                        <?php if ($sampleExchangeKeyless !== ''): ?>
                            <div class="document-panel uaix-json-example-companion uaix-json-panel">
                                <div class="document-panel__meta">
                                    <div>
                                        <span><?= $escape($t('Transfer format')) ?></span>
                                        <strong><?= $escape($t('Optimized (Keyless) JSON')) ?></strong>
                                    </div>
                                    <button class="uaix-copy-button" type="button" data-copy-target="uaix-home-example-keyless" data-copied-label="<?= $escape($t('Copied')) ?>"><?= $escape($t('Copy Keyless JSON')) ?></button>
                                </div>
                                <pre><code id="uaix-home-example-keyless" class="uaix-json-code"><?= $escape($sampleExchangeKeyless) ?></code></pre>
                                <p class="uaix-json-example-note"><?= $escape($t('Field order follows the keyed JSON example, the published schema order, and the public field registry, which keeps compact transport aligned with the human-readable source record.')) ?></p>
                            </div>
                        <?php endif; ?>
                    </div>
                </div>
            </section>

            <section class="institutional-section institutional-section--dual">
                <div>
                    <div class="institutional-section__header">
                        <p class="section__eyebrow"><?= $escape($t('What Changed')) ?></p>
                        <h2><?= $escape($t('The contract is deeper and more operational now')) ?></h2>
                    </div>
                    <div class="summary-grid">
                        <?php foreach ($fitCards as $item): ?>
                            <div class="summary-grid__card">
                                <h3><?= $escape($item['title']) ?></h3>
                                <p><?= $escape($item['detail']) ?></p>
                            </div>
                        <?php endforeach; ?>
                    </div>
                </div>

                <div>
                    <div class="institutional-section__header">
                        <p class="section__eyebrow"><?= $escape($t('Adoption Priority')) ?></p>
                        <h2><?= $escape($t('Prioritize the teams publishing supportable machine-to-machine records')) ?></h2>
                    </div>
                    <div class="summary-grid">
                        <?php foreach ($contractLayers as $item): ?>
                            <div class="summary-grid__card">
                                <h3><?= $escape($item['title']) ?></h3>
                                <p><?= $escape($item['detail']) ?></p>
                            </div>
                        <?php endforeach; ?>
                    </div>
                </div>
            </section>
        </div>
    </section>
    <div class="uaix-container"><?= $architecturePanel ?? '' ?></div>
</main>
