<?php

declare(strict_types=1);

namespace Uaix\Infrastructure\Content;

use Uaix\Domain\Locale\Locale;
use Uaix\Exception\ContentException;
use Uaix\Support\Escaper;

final class CatalogSurfaceRenderer
{
    public function __construct(private readonly SurfaceRenderSupport $support)
    {
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderSchemaCatalog(Locale $locale, callable $translate): string
    {
        $document = $this->support->document('api/schemas.json');
        $schemas = $this->support->listOfObjects($document['schemas'] ?? null, 128);
        $html = $this->support->sectionStart(
            'Schema catalog',
            'Published UAI-1 schema records',
            'Each profile links to its current schema, example, and registry record.',
            $translate
        );
        $html .= '<div class="listing-table">';
        foreach ($schemas as $schema) {
            $html .= $this->catalogRow(
                $this->support->stringValue($schema['profile_id'] ?? null),
                $this->support->stringValue($schema['title'] ?? null),
                $this->support->stringValue($schema['summary'] ?? null),
                [
                    ['label' => 'Schema', 'url' => $this->support->url($schema['route_url'] ?? null, $locale)],
                    ['label' => 'Example', 'url' => $this->support->url($schema['example_route_url'] ?? null, $locale)],
                    [
                        'label' => 'Registry',
                        'url' => $this->support->url($schema['registry_route_url'] ?? null, $locale),
                    ],
                ],
                $translate
            );
        }
        $html .= '</div></section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderRegistryCatalog(Locale $locale, callable $translate): string
    {
        $document = $this->support->document('api/registry.json');
        $entries = $this->support->listOfObjects($document['entries'] ?? null, 128);
        $html = $this->support->sectionStart(
            'Registry catalog',
            'Stable profile identifiers',
            'Registry entries bind record codes and profile IDs to schemas, examples, compatibility, and status.',
            $translate
        );
        $html .= '<div class="listing-table">';
        foreach ($entries as $entry) {
            $code = $this->support->stringValue($entry['record_code'] ?? null);
            $profile = $this->support->stringValue($entry['profile_id'] ?? null);
            $identifier = trim($code . ($profile === '' ? '' : ' · ' . $profile));
            $html .= $this->catalogRow(
                $identifier,
                $this->support->stringValue($entry['title'] ?? null),
                $this->support->stringValue($entry['summary'] ?? null),
                [
                    ['label' => 'Registry', 'url' => $this->support->url($entry['route_url'] ?? null, $locale)],
                    ['label' => 'Schema', 'url' => $this->support->url($entry['schema_route_url'] ?? null, $locale)],
                    ['label' => 'Example', 'url' => $this->support->url($entry['example_route_url'] ?? null, $locale)],
                ],
                $translate
            );
        }
        $html .= '</div></section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderExampleCatalog(Locale $locale, callable $translate): string
    {
        $document = $this->support->document('api/examples.json');
        $examples = $this->support->listOfObjects($document['examples'] ?? null, 128);
        $html = $this->support->sectionStart(
            'Example catalog',
            'Published validator fixtures',
            'Use these records as reproducible keyed and keyless examples, not as private runtime messages.',
            $translate
        );
        $html .= '<div class="uai-example-list">';
        foreach ($examples as $example) {
            $status = strtoupper($this->support->stringValue($example['expected_status'] ?? null));
            $summary = $this->support->stringValue($example['summary'] ?? null);
            if ($status !== '') {
                $summary .= ' [' . $status . ']';
            }
            $html .= $this->catalogRow(
                $this->support->stringValue($example['profile_id'] ?? null),
                $this->support->stringValue($example['title'] ?? null),
                trim($summary),
                [
                    ['label' => 'Example', 'url' => $this->support->url($example['route_url'] ?? null, $locale)],
                    ['label' => 'Schema', 'url' => $this->support->url($example['schema_route_url'] ?? null, $locale)],
                ],
                $translate,
                'uai-example-card'
            );
        }
        $html .= '</div></section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderFieldRegistry(Locale $locale, callable $translate): string
    {
        $document = $this->support->document('api/field-registry.json');
        $rootFields = $this->support->listOfObjects($document['root_fields'] ?? null, 64);
        $orders = $this->support->objectValue($document['profile_body_orders'] ?? null);
        if (count($orders) > 128) {
            throw new ContentException('Field registry profile count exceeds the native surface bound.');
        }

        $html = $this->support->sectionStart(
            'Field registry',
            'Canonical keyed and keyless order',
            $this->support->stringValue($document['description'] ?? null),
            $translate
        );
        $html .= '<div class="uai-fit-table-wrapper"><table class="uai-fit-table"><thead><tr>';
        foreach (['Position', 'Root field', 'Required', 'Meaning'] as $heading) {
            $html .= '<th scope="col">' . $this->support->translated($translate, $heading) . '</th>';
        }
        $html .= '</tr></thead><tbody>';
        foreach ($rootFields as $field) {
            $html .= '<tr><td>' . Escaper::html($this->support->displayInteger($field['position'] ?? null)) . '</td>';
            $html .= '<th scope="row"><code>' . Escaper::html($this->support->stringValue($field['path'] ?? null))
                . '</code></th>';
            $html .= '<td>' . $this->support->translated(
                $translate,
                ($field['required'] ?? false) === true ? 'Yes' : 'No'
            ) . '</td>';
            $html .= '<td>' . $this->support->translated(
                $translate,
                $this->support->stringValue($field['description'] ?? null)
            ) . '</td></tr>';
        }
        $html .= '</tbody></table></div>';
        $html .= '<div class="uai-protocol-grid">';
        foreach ($orders as $profile => $fieldsValue) {
            $fields = $this->support->stringList($fieldsValue, 128);
            $html .= '<details class="institutional-card institutional-card--dense uai-protocol-card">';
            $html .= '<summary><code>' . Escaper::html($profile) . '</code></summary><ol class="institutional-list">';
            foreach ($fields as $field) {
                $html .= '<li><code>' . Escaper::html($field) . '</code></li>';
            }
            $html .= '</ol></details>';
        }
        $html .= '</div>';
        $html .= $this->support->actions(
            [[
                'label' => 'Open field registry JSON',
                'url' => $this->support->url($document['route_url'] ?? null, $locale),
            ]],
            $translate
        );
        $html .= '</section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderApiReference(Locale $locale, callable $translate): string
    {
        $openApi = $this->support->document('api/openapi.json');
        $info = $this->support->objectValue($openApi['info'] ?? null);
        $paths = $this->support->objectValue($openApi['paths'] ?? null);
        $servers = $this->support->listOfObjects($openApi['servers'] ?? null, 8);
        if (count($paths) > 128) {
            throw new ContentException('OpenAPI path count exceeds the native surface bound.');
        }

        $canonicalApiBase = '';
        foreach ($servers as $server) {
            if ($this->support->stringValue($server['x-uaix-namespace'] ?? null) !== 'uaix/v1') {
                continue;
            }
            $canonicalApiBase = rtrim($this->support->url($server['url'] ?? null, $locale), '/');
            break;
        }
        if ($canonicalApiBase === '') {
            throw new ContentException('OpenAPI is missing its canonical UAIX server URL.');
        }

        $html = $this->support->sectionStart(
            'API reference',
            $this->support->stringValue($info['title'] ?? null),
            $this->support->stringValue($info['description'] ?? null),
            $translate
        );
        $html .= $this->support->registerRows(
            [
                'OpenAPI' => $this->support->stringValue($openApi['openapi'] ?? null),
                'Version' => $this->support->stringValue($info['version'] ?? null),
                'Canonical namespace' => $this->support->stringValue($openApi['x-uaix-canonical-namespace'] ?? null),
                'Compatibility namespace' => $this->support->stringValue($openApi['x-uaix-alias-namespace'] ?? null),
            ],
            $translate
        );
        $html .= '<div class="uai-api-route-list">';
        foreach ($paths as $path => $operationsValue) {
            $operations = $this->support->objectValue($operationsValue);
            foreach (['get', 'post', 'head'] as $method) {
                if (!array_key_exists($method, $operations)) {
                    continue;
                }
                $operation = $this->support->objectValue($operations[$method]);
                $summary = $this->support->stringValue($operation['summary'] ?? null);
                $html .= '<article class="institutional-card institutional-card--dense uai-protocol-card">';
                $html .= '<div class="uai-api-route-head"><h3><code>' . Escaper::html($path) . '</code></h3>';
                $html .= '<span class="uai-method-pill uai-method-pill--' . Escaper::attribute($method) . '">'
                    . Escaper::html(strtoupper($method)) . '</span></div>';
                if ($summary !== '') {
                    $html .= '<p>' . $this->support->translated($translate, $summary) . '</p>';
                }
                if ($method === 'get' && !str_contains($path, '{')) {
                    $html .= $this->support->actions(
                        [[
                            'label' => 'Open JSON',
                            'url' => $this->support->url(
                                $canonicalApiBase . ($path === '/' ? '/' : '/' . ltrim($path, '/')),
                                $locale
                            ),
                        ]],
                        $translate
                    );
                }
                $html .= '</article>';
            }
        }
        $html .= '</div>';
        $html .= $this->support->actions(
            [[
                'label' => 'Open OpenAPI JSON',
                'url' => $this->support->url($openApi['x-uaix-download-url'] ?? null, $locale),
            ]],
            $translate
        );
        $html .= '</section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderAdoptionKit(Locale $locale, callable $translate): string
    {
        $kit = $this->support->document('api/adoption-kit.json');
        $summary = $this->support->objectValue($kit['summary'] ?? null);
        $entrypoints = $this->support->objectValue($kit['entrypoints'] ?? null);
        $quickstart = $this->support->objectValue($kit['quickstart'] ?? null);
        $steps = $this->support->stringList($quickstart['steps'] ?? null, 16);
        $files = $this->support->listOfObjects($kit['starter_files'] ?? null, 16);

        $html = $this->support->sectionStart(
            'Adoption kit',
            'Published first-proof bundle',
            'Use one machine-readable onboarding packet to move from the public contract to a validator-backed proof.',
            $translate
        );
        $html .= '<div class="uai-pack-grid">';
        $html .= $this->support->cardStart(
            'Current release',
            $this->support->stringValue($kit['current_release'] ?? null),
            $translate
        );
        $html .= $this->support->registerRows(
            [
                'Generated' => $this->support->stringValue($kit['generated_at'] ?? null),
                'Profiles' => $this->support->displayInteger($summary['profile_count'] ?? null),
                'Schemas' => $this->support->displayInteger($summary['schema_count'] ?? null),
                'Examples' => $this->support->displayInteger($summary['example_count'] ?? null),
            ],
            $translate
        );
        $html .= '</article>';
        $html .= $this->support->cardStart('Starter files', 'Minimal public proof packet', $translate);
        $html .= '<ul class="institutional-list">';
        foreach ($files as $file) {
            $label = $this->support->stringValue($file['label'] ?? null);
            $filename = $this->support->stringValue($file['filename'] ?? null);
            $html .= '<li>' . $this->support->translated($translate, $label) . ' <code>' . Escaper::html($filename)
                . '</code></li>';
        }
        $html .= '</ul></article></div>';
        $html .= '<article class="institutional-card institutional-card--dense uai-pack-steps"><h3>'
            . $this->support->translated($translate, 'How to use the kit') . '</h3><ol class="institutional-list">';
        foreach ($steps as $step) {
            $html .= '<li>' . $this->support->translated($translate, $step) . '</li>';
        }
        $html .= '</ol></article>';
        $html .= $this->support->actions(
            [
                [
                    'label' => 'Open Adoption Kit JSON',
                    'url' => $this->support->url($entrypoints['adoption_kit'] ?? null, $locale),
                ],
                ['label' => 'Open validator', 'url' => '/' . $locale->urlTag . '/tools/validator/'],
                ['label' => 'Open conformance pack', 'url' => '/' . $locale->urlTag . '/tools/conformance-pack/'],
            ],
            $translate
        );
        $html .= '</section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderConformancePack(Locale $locale, callable $translate): string
    {
        $pack = $this->support->document('api/conformance-pack.json');
        $summary = $this->support->objectValue($pack['summary'] ?? null);
        $entrypoints = $this->support->objectValue($pack['entrypoints'] ?? null);
        $quickstart = $this->support->objectValue($pack['quickstart'] ?? null);
        $steps = $this->support->stringList($quickstart['steps'] ?? null, 16);
        $profiles = $this->support->listOfObjects($pack['profiles'] ?? null, 128);

        $html = $this->support->sectionStart(
            'Conformance pack',
            'Reusable release packet',
            'The pack keeps current schemas, examples, policy records, checks, and release evidence together.',
            $translate
        );
        $html .= $this->support->registerRows(
            [
                'Release' => $this->support->stringValue($pack['current_release'] ?? null),
                'Generated' => $this->support->stringValue($pack['generated_at'] ?? null),
                'Profiles' => $this->support->displayInteger($summary['profile_count'] ?? null),
                'Schemas' => $this->support->displayInteger($summary['schema_count'] ?? null),
                'Examples' => $this->support->displayInteger($summary['example_count'] ?? null),
            ],
            $translate
        );
        $html .= '<article class="institutional-card institutional-card--dense uai-pack-steps"><h3>'
            . $this->support->translated($translate, 'Release sequence') . '</h3><ol class="institutional-list">';
        foreach ($steps as $step) {
            $html .= '<li>' . $this->support->translated($translate, $step) . '</li>';
        }
        $html .= '</ol></article><div class="listing-table">';
        foreach ($profiles as $profile) {
            $html .= $this->catalogRow(
                $this->support->stringValue($profile['profile_id'] ?? null),
                $this->support->stringValue($profile['title'] ?? null),
                $this->support->stringValue($profile['summary'] ?? null),
                [
                    ['label' => 'Schema', 'url' => $this->support->url($profile['schema_url'] ?? null, $locale)],
                    ['label' => 'Example', 'url' => $this->support->url($profile['example_url'] ?? null, $locale)],
                    ['label' => 'Registry', 'url' => $this->support->url($profile['registry_url'] ?? null, $locale)],
                ],
                $translate
            );
        }
        $html .= '</div>';
        $html .= $this->support->actions(
            [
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
     * @param list<array{label: string, url: string}> $actions
     * @param callable(string): string $translate
     */
    private function catalogRow(
        string $identifier,
        string $title,
        string $summary,
        array $actions,
        callable $translate,
        string $additionalClass = ''
    ): string {
        $class = trim('listing-table__row uai-registry-row ' . $additionalClass);
        $html = '<article class="' . Escaper::attribute($class)
            . '"><div><p class="institutional-card__label"><code>'
            . Escaper::html($identifier) . '</code></p><h3>'
            . $this->support->translated($translate, $title) . '</h3><p>'
            . $this->support->translated($translate, $summary) . '</p></div>';
        $html .= $this->support->actions($actions, $translate) . '</article>';

        return $html;
    }
}
