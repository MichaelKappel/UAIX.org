<?php

declare(strict_types=1);

namespace Uaix\Infrastructure\Content;

use Uaix\Domain\Locale\Locale;
use Uaix\Support\Escaper;

final class ProtocolSurfaceRenderer
{
    public function __construct(private readonly SurfaceRenderSupport $support)
    {
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderProtocolDiscovery(Locale $locale, callable $translate): string
    {
        $catalog = $this->support->document('api/catalog.json');
        $routes = $this->support->objectValue($catalog['routes'] ?? null);
        $wellKnown = $this->support->objectValue($catalog['well_known'] ?? null);
        $counts = $this->support->objectValue($catalog['counts'] ?? null);
        $routeLabels = [
            'catalog' => 'Catalog',
            'schemas' => 'Schemas',
            'registry' => 'Registry',
            'field_registry' => 'Field registry',
            'transport_bindings' => 'Transport bindings',
            'trust_channels' => 'Trust channels',
            'conformance_levels' => 'Conformance levels',
            'error_registry' => 'Error registry',
            'examples' => 'Examples',
            'validate' => 'Validate (POST JSON)',
            'adoption_kit' => 'Adoption kit',
            'mock_exchange' => 'Mock exchange',
        ];

        $html = $this->support->sectionStart(
            'Discovery',
            'Machine-readable standards discovery',
            'Resolve the current UAI-1 records from stable public endpoints without scraping page copy.',
            $translate
        );
        $html .= '<div class="uai-protocol-grid">';
        $html .= $this->support->cardStart('Discovery manifest', 'Well-known entry points', $translate);
        $html .= $this->support->registerRows(
            [
                'Release' => $this->support->stringValue($catalog['current_release'] ?? null),
                'Schemas' => $this->support->displayInteger($counts['schemas'] ?? null),
                'Profiles' => $this->support->displayInteger($counts['registry'] ?? null),
                'Examples' => $this->support->displayInteger($counts['examples'] ?? null),
            ],
            $translate
        );
        $html .= $this->support->actions(
            [
                [
                    'label' => 'Open /.well-known/uaix.json',
                    'url' => $this->support->url($wellKnown['uaix'] ?? null, $locale),
                ],
                ['label' => 'Open discovery JSON', 'url' => $this->support->url($routes['discovery'] ?? null, $locale)],
            ],
            $translate
        );
        $html .= '</article>';
        $html .= $this->support->cardStart('Public routes', 'Current machine-facing surface', $translate);
        $html .= '<ul class="uai-route-list">';
        foreach ($routeLabels as $key => $label) {
            $url = $this->support->url($routes[$key] ?? null, $locale);
            if ($url === '') {
                continue;
            }
            $html .= '<li><strong>' . $this->support->translated($translate, $label) . ':</strong> <code>'
                . Escaper::html($url) . '</code></li>';
        }
        $html .= '</ul></article></div></section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderProtocolReference(Locale $locale, callable $translate): string
    {
        $transport = $this->support->document('api/transport-bindings.json');
        $trust = $this->support->document('api/trust-channels.json');
        $conformance = $this->support->document('api/conformance-levels.json');
        $errors = $this->support->document('api/error-registry.json');

        $html = $this->support->sectionStart(
            'Operating surface',
            'Transport, trust, errors, and conformance',
            'These records keep delivery, trust posture, typed failure semantics, and support claims explicit.',
            $translate
        );
        $html .= '<div class="uai-protocol-grid">';
        $html .= $this->recordCard(
            'Transport',
            'Published bindings',
            $this->support->listOfObjects($transport['bindings'] ?? null, 16),
            'id',
            'request_content_type',
            $this->support->url($transport['route_url'] ?? null, $locale),
            'Open transport JSON',
            $translate
        );
        $html .= $this->recordCard(
            'Trust',
            'Published trust channels',
            $this->support->listOfObjects($trust['channels'] ?? null, 16),
            'id',
            'summary',
            $this->support->url($trust['route_url'] ?? null, $locale),
            'Open trust JSON',
            $translate
        );
        $html .= $this->recordCard(
            'Conformance',
            'Published level ladder',
            $this->support->listOfObjects($conformance['levels'] ?? null, 16),
            'id',
            'title',
            $this->support->url($conformance['route_url'] ?? null, $locale),
            'Open conformance JSON',
            $translate
        );
        $html .= $this->recordCard(
            'Errors',
            'Published message error codes',
            array_slice($this->support->listOfObjects($errors['message_error_codes'] ?? null, 128), 0, 12),
            'code',
            'title',
            $this->support->url($errors['route_url'] ?? null, $locale),
            'Open error registry JSON',
            $translate
        );
        $html .= '</div></section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderProtocolFitChart(string $context, callable $translate): string
    {
        $rows = [
            [
                'UAI-1',
                'Portable public exchange and evidence record',
                'Identity, workflow, trust, provenance, integrity',
                'Use for citable cross-system messages',
            ],
            [
                'MCP',
                'Application tool and resource sessions',
                'Host-client-server capability use',
                'Keep beside UAI-1 for local tool execution',
            ],
            [
                'A2A',
                'Agent discovery, delegation, and task flow',
                'Agent-to-agent runtime coordination',
                'Keep beside UAI-1 for task mechanics',
            ],
            [
                'W3C Trace Context',
                'Distributed trace propagation',
                'Trace and parent identifiers',
                'Carry through conversation.traceparent',
            ],
            ['RFC 9457', 'HTTP problem details', 'Typed API failure responses', 'Use with the UAIX error registry'],
        ];
        $description = $context === 'spec'
            ? 'UAI-1 defines the portable record layer and stays beside runtime, transport, tracing, '
                . 'and error standards.'
            : 'Choose UAI-1 when an exchange must remain portable, reviewable, and independently citable.';
        $tableClass = $context === 'starter' ? 'uai-fit-table uai-fit-table--starter' : 'uai-fit-table';
        $html = $this->support->sectionStart('Standards fit', 'Choose the right layer', $description, $translate);
        $html .= '<div class="uai-fit-table-wrapper"><table class="' . $tableClass . '"><thead><tr>';
        foreach (['Surface', 'Primary job', 'What it carries', 'UAIX guidance'] as $heading) {
            $html .= '<th scope="col">' . $this->support->translated($translate, $heading) . '</th>';
        }
        $html .= '</tr></thead><tbody>';
        foreach ($rows as $row) {
            $html .= '<tr><th scope="row">' . Escaper::html($row[0]) . '</th>';
            foreach (array_slice($row, 1) as $cell) {
                $html .= '<td>' . $this->support->translated($translate, $cell) . '</td>';
            }
            $html .= '</tr>';
        }
        $html .= '</tbody></table></div></section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderStackMap(string $context, Locale $locale, callable $translate): string
    {
        $catalog = $this->support->document('api/catalog.json');
        $routes = $this->support->objectValue($catalog['routes'] ?? null);
        $pages = $this->support->objectValue($catalog['public_pages'] ?? null);
        $cards = [
            [
                'Public record',
                'UAI-1 envelope and profiles',
                'Portable identity, delivery, trust, body, provenance, integrity, and extension fields.',
                $this->support->url($pages['specification'] ?? null, $locale, true),
                'Read the specification',
            ],
            [
                'Machine catalog',
                'Discovery, schemas, and registry',
                'Stable records let clients resolve exact profiles and field order before exchange.',
                $this->support->url($routes['catalog'] ?? null, $locale),
                'Open the catalog',
            ],
            [
                'Runtime companions',
                'MCP, A2A, transport, and tracing',
                'Execution and coordination layers continue to do their own jobs beside the portable record.',
                $this->support->url($routes['transport_bindings'] ?? null, $locale),
                'Open transport bindings',
            ],
            [
                'Release evidence',
                'Validation and conformance',
                'Validator results, examples, implementation evidence, and release history scope support claims.',
                $this->support->url($routes['conformance_pack'] ?? null, $locale),
                'Open the conformance pack',
            ],
        ];
        $description = $context === 'spec'
            ? 'The normative record sits above runtime-specific execution and below published release evidence.'
            : 'Follow the stack from public contract to machine resolution, runtime use, and release evidence.';

        $html = $this->support->sectionStart('Stack map', 'How the public UAI-1 layers fit', $description, $translate);
        $html .= '<div class="uai-stack-grid">';
        foreach ($cards as $card) {
            $html .= $this->support->cardStart($card[0], $card[1], $translate);
            $html .= '<p>' . $this->support->translated($translate, $card[2]) . '</p>';
            $html .= $this->support->actions([['label' => $card[4], 'url' => $card[3]]], $translate);
            $html .= '</article>';
        }
        $html .= '</div></section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderPublicOperatingLayer(string $context, Locale $locale, callable $translate): string
    {
        $catalog = $this->support->document('api/catalog.json');
        $routes = $this->support->objectValue($catalog['routes'] ?? null);
        $pages = $this->support->objectValue($catalog['public_pages'] ?? null);
        $rows = [
            ['Written contract', 'Specification, schemas, registry, and field order', $pages['specification'] ?? null],
            ['Discovery', 'Catalog and well-known manifests', $routes['discovery'] ?? null],
            [
                'Operating policy',
                'Transport, trust, error, and conformance records',
                $routes['transport_bindings'] ?? null,
            ],
            ['Proof', 'Examples, validator, and deterministic mock exchange', $routes['examples'] ?? null],
            [
                'Release evidence',
                'Conformance pack and named implementation records',
                $routes['conformance_pack'] ?? null,
            ],
        ];
        $description = $context === 'governance'
            ? 'Governance claims remain tied to discoverable records, validator evidence, and a named release trail.'
            : 'Carry these public records together when another reader must reproduce the same UAI-1 support claim.';

        $html = $this->support->sectionStart(
            'Public operating layer',
            'One reviewable publication surface',
            $description,
            $translate
        );
        $html .= '<div class="uai-operating-table-wrapper"><table class="uai-operating-table"><thead><tr>';
        $html .= '<th scope="col">' . $this->support->translated($translate, 'Layer') . '</th>';
        $html .= '<th scope="col">' . $this->support->translated($translate, 'Public record') . '</th>';
        $html .= '<th scope="col">' . $this->support->translated($translate, 'Entry point') . '</th>';
        $html .= '</tr></thead><tbody>';
        foreach ($rows as $row) {
            $url = $this->support->url($row[2], $locale, true);
            $html .= '<tr><th scope="row">' . $this->support->translated($translate, $row[0]) . '</th>';
            $html .= '<td>' . $this->support->translated($translate, $row[1]) . '</td>';
            $html .= '<td><a href="' . Escaper::attribute($url) . '"><code>' . Escaper::html($url)
                . '</code></a></td></tr>';
        }
        $html .= '</tbody></table></div></section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderHandoffPacket(string $context, Locale $locale, callable $translate): string
    {
        $kit = $this->support->document('api/adoption-kit.json');
        $entrypoints = $this->support->objectValue($kit['entrypoints'] ?? null);
        $quickstart = $this->support->objectValue($kit['quickstart'] ?? null);
        $steps = $this->support->stringList($quickstart['steps'] ?? null, 16);
        $cards = [
            ['Identity', 'Name the exact release, profile, sender, target, and message identifier.'],
            ['Workflow', 'Keep conversation, delivery mode, expiry, acknowledgement, and task references visible.'],
            ['Trust', 'Declare the channel and references; never place credentials or secret material in the packet.'],
            ['Evidence', 'Attach schema, example, validator result, implementation scope, and release record.'],
        ];
        $description = $context === 'governance'
            ? 'A governance handoff keeps authority, evidence, review state, and support boundaries explicit.'
            : 'Use a self-contained public packet so a receiver can resolve and review the same records independently.';

        $html = $this->support->sectionStart(
            'Handoff packet',
            'A portable UAI-1 review bundle',
            $description,
            $translate
        );
        $html .= '<div class="uai-handoff-grid">';
        foreach ($cards as $card) {
            $html .= $this->support->cardStart('Required', $card[0], $translate);
            $html .= '<p>' . $this->support->translated($translate, $card[1]) . '</p></article>';
        }
        $html .= '</div><article class="institutional-card institutional-card--dense uai-handoff-card">';
        $html .= '<h3>' . $this->support->translated($translate, 'Receiver checklist')
            . '</h3><ol class="institutional-list">';
        foreach ($steps as $step) {
            $html .= '<li>' . $this->support->translated($translate, $step) . '</li>';
        }
        $html .= '</ol>';
        $html .= $this->support->actions(
            [
                [
                    'label' => 'Open Adoption Kit JSON',
                    'url' => $this->support->url($entrypoints['adoption_kit'] ?? null, $locale),
                ],
                ['label' => 'Open validator', 'url' => '/' . $locale->urlTag . '/tools/validator/'],
                [
                    'label' => 'Open mock exchange',
                    'url' => $this->support->url($entrypoints['mock_exchange'] ?? null, $locale),
                ],
            ],
            $translate
        );
        $html .= '</article></section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderReleaseReadinessMap(string $context, Locale $locale, callable $translate): string
    {
        $levelsDocument = $this->support->document('api/conformance-levels.json');
        $levels = $this->support->listOfObjects($levelsDocument['levels'] ?? null, 16);
        $pack = $this->support->document('api/conformance-pack.json');
        $entrypoints = $this->support->objectValue($pack['entrypoints'] ?? null);
        $descriptions = [
            'conformance' => 'Map each support claim to the exact published level and evidence that proves it.',
            'implementation' => 'An implementation is release-ready only when its named scope, checks, '
                . 'and rollback evidence are reviewable.',
            'validator' => 'A passing validation result is evidence for one packet, not certification '
                . 'or an unlimited support claim.',
            'starter' => 'Move from contract selection through validation and named release evidence '
                . 'before publishing support.',
        ];

        $html = $this->support->sectionStart(
            'Release readiness',
            'From first packet to bounded support claim',
            $descriptions[$context],
            $translate,
            'from-first-packet-to-bounded-support-claim'
        );
        $html .= '<div class="uai-readiness-grid">';
        foreach ($levels as $level) {
            $id = $this->support->stringValue($level['id'] ?? null);
            $title = $this->support->stringValue($level['title'] ?? null);
            $summary = $this->support->stringValue($level['summary'] ?? null);
            $claim = $this->support->stringValue($level['claim'] ?? null);
            $html .= '<article class="institutional-card institutional-card--dense uai-readiness-card">';
            $html .= '<p class="uai-readiness-card__stage"><code>' . Escaper::html($id) . '</code></p>';
            $html .= '<h3>' . $this->support->translated($translate, $title) . '</h3>';
            $html .= '<p>' . $this->support->translated($translate, $summary) . '</p>';
            $html .= '<p class="uai-readiness-level__claim"><strong>'
                . $this->support->translated($translate, 'Claim boundary') . ':</strong> '
                . $this->support->translated($translate, $claim) . '</p></article>';
        }
        $html .= '</div>';
        $html .= $this->support->actions(
            [
                [
                    'label' => 'Open conformance levels',
                    'url' => $this->support->url($levelsDocument['route_url'] ?? null, $locale),
                ],
                [
                    'label' => 'Open Conformance Pack JSON',
                    'url' => $this->support->url($entrypoints['conformance_pack'] ?? null, $locale),
                ],
                ['label' => 'Validate a packet', 'url' => '/' . $locale->urlTag . '/tools/validator/'],
            ],
            $translate
        );
        $html .= '</section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderSecurityHeaderPosture(string $context, callable $translate): string
    {
        $headers = [
            [
                'Content-Security-Policy',
                "default-src 'self'; object-src 'none'; frame-ancestors 'self'",
                'Restricts executable and embedded resources to the native publication boundary.',
            ],
            [
                'Strict-Transport-Security',
                'max-age=31536000; includeSubDomains',
                'Keeps supported production traffic on HTTPS after first secure contact.',
            ],
            [
                'X-Content-Type-Options',
                'nosniff',
                'Prevents content-type guessing for JSON, scripts, styles, and downloads.',
            ],
            [
                'Referrer-Policy',
                'strict-origin-when-cross-origin',
                'Limits cross-origin referrer detail while preserving same-origin diagnostics.',
            ],
            [
                'Permissions-Policy',
                'camera=(), geolocation=(), microphone=(), payment=(), usb=()',
                'Disables browser capabilities the publication site does not need.',
            ],
            [
                'Cross-Origin-Opener-Policy',
                'same-origin',
                'Separates the browsing context from unrelated cross-origin windows.',
            ],
        ];
        $description = $context === 'api'
            ? 'API and document responses use explicit media types, no-sniff behavior, '
                . 'and the same origin policy boundary.'
            : 'The native runtime applies a defense-in-depth header set without relying '
                . 'on WordPress hooks or inline code.';

        $html = $this->support->sectionStart('Security posture', 'Response-header baseline', $description, $translate);
        $html .= '<div class="uai-security-grid">';
        foreach ($headers as $header) {
            $html .= '<article class="institutional-card institutional-card--dense uai-security-card">';
            $html .= '<h3><code>' . Escaper::html($header[0]) . '</code></h3>';
            $html .= '<p class="uai-security-card__value"><code>' . Escaper::html($header[1]) . '</code></p>';
            $html .= '<p class="uai-security-card__scope">'
                . $this->support->translated($translate, $header[2]) . '</p>';
            $html .= '</article>';
        }
        $html .= '</div><p class="uai-fit-caption">'
            . $this->support->translated(
                $translate,
                'Content Security Policy uses a per-response nonce only for trusted structured data; '
                    . 'shortcode surfaces add no inline scripts, styles, or event handlers.'
            ) . '</p></section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderFirstMessageGuide(string $context, Locale $locale, callable $translate): string
    {
        $kit = $this->support->document('api/adoption-kit.json');
        $entrypoints = $this->support->objectValue($kit['entrypoints'] ?? null);
        $quickstart = $this->support->objectValue($kit['quickstart'] ?? null);
        $steps = $this->support->stringList($quickstart['steps'] ?? null, 16);
        $firstPacket = $this->support->objectValue($kit['first_packet'] ?? null);
        $packetJson = $this->prettyJsonWithLocalUrls($firstPacket);
        $description = $context === 'validator'
            ? 'Start with a published fixture, validate the exact profile, then keep the result with release evidence.'
            : 'Build the first proof from one published profile, schema, example, and deterministic validation result.';

        $html = $this->support->sectionStart(
            'First message',
            'Run one reproducible UAI-1 proof',
            $description,
            $translate
        );
        $html .= '<div class="uai-launch-flow">';
        foreach ($steps as $index => $step) {
            $html .= '<article class="institutional-card institutional-card--dense uai-flow-step">';
            $html .= '<p class="institutional-card__label">'
                . $this->support->translated($translate, 'Step') . ' ' . Escaper::html($index + 1) . '</p>';
            $html .= '<p>' . $this->support->translated($translate, $step) . '</p></article>';
        }
        $html .= '</div>';
        $html .= $this->codeBlock('Starter packet', 'uai-first-packet.json', $packetJson, $translate);
        $html .= $this->support->actions(
            [
                ['label' => 'Open an example', 'url' => $this->support->url($entrypoints['examples'] ?? null, $locale)],
                ['label' => 'Validate the packet', 'url' => '/' . $locale->urlTag . '/tools/validator/'],
                [
                    'label' => 'Open mock exchange',
                    'url' => $this->support->url($entrypoints['mock_exchange'] ?? null, $locale),
                ],
            ],
            $translate
        );
        $html .= '</section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderClientExamples(string $context, Locale $locale, callable $translate): string
    {
        $kit = $this->support->document('api/adoption-kit.json');
        $entrypoints = $this->support->objectValue($kit['entrypoints'] ?? null);
        $starters = $this->support->objectValue($kit['language_starters'] ?? null);
        $labels = [
            'shell' => ['Shell', 'uai-catalog.sh'],
            'javascript' => ['JavaScript', 'uai-catalog.mjs'],
            'php' => ['PHP', 'uai-catalog.php'],
            'python' => ['Python', 'uai_catalog.py'],
        ];
        $description = $context === 'api'
            ? 'These starter calls resolve the native compatibility API directly from the current site origin.'
            : 'Use the same public catalog from shell, browser, server, or automation clients.';

        $html = $this->support->sectionStart(
            'Client examples',
            'Start from the same public catalog',
            $description,
            $translate
        );
        $html .= '<div class="uai-code-grid">';
        foreach ($labels as $key => $metadata) {
            $code = $this->support->stringValue($starters[$key] ?? null);
            if ($code === '') {
                continue;
            }
            $code = str_replace('https://uaix.org', '', $code);
            $html .= $this->codeBlock($metadata[0], $metadata[1], $code, $translate);
        }
        $html .= '</div>';
        $html .= $this->support->actions(
            [
                [
                    'label' => 'Open REST catalog',
                    'url' => $this->support->url($entrypoints['catalog'] ?? null, $locale),
                ],
                ['label' => 'Open API reference', 'url' => '/' . $locale->urlTag . '/tools/api-reference/'],
            ],
            $translate
        );
        $html .= '</section>';

        return $html;
    }

    /**
     * @param list<array<string, mixed>> $records
     * @param callable(string): string $translate
     */
    private function recordCard(
        string $label,
        string $title,
        array $records,
        string $identifierKey,
        string $descriptionKey,
        string $url,
        string $actionLabel,
        callable $translate
    ): string {
        $html = $this->support->cardStart($label, $title, $translate) . '<ul class="institutional-list">';
        foreach ($records as $record) {
            $identifier = $this->support->stringValue($record[$identifierKey] ?? null);
            $description = $this->support->stringValue($record[$descriptionKey] ?? null);
            $html .= '<li><code>' . Escaper::html($identifier) . '</code>';
            if ($description !== '') {
                $html .= ': ' . $this->support->translated($translate, $description);
            }
            $html .= '</li>';
        }
        $html .= '</ul>'
            . $this->support->actions([['label' => $actionLabel, 'url' => $url]], $translate)
            . '</article>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    private function codeBlock(string $title, string $filename, string $code, callable $translate): string
    {
        return '<article class="document-panel uai-copy-code uai-api-example-panel"><div class="document-panel__meta">'
            . '<div><strong>' . $this->support->translated($translate, $title) . '</strong><small '
            . 'class="uai-copy-code__filename"><code>' . Escaper::html($filename) . '</code></small></div></div>'
            . '<pre tabindex="0"><code>' . Escaper::html($code) . '</code></pre></article>';
    }

    /** @param array<string, mixed> $value */
    private function prettyJsonWithLocalUrls(array $value): string
    {
        $json = json_encode(
            $value,
            JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR
        );

        return str_replace('https://uaix.org', '', $json);
    }
}
