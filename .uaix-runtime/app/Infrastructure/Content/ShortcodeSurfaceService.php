<?php

declare(strict_types=1);

namespace Uaix\Infrastructure\Content;

use Uaix\Domain\Locale\Locale;
use Uaix\Exception\ContentException;

/**
 * Parses and dispatches bounded static UAIX publication shortcodes.
 *
 * Interactive tools are deliberately delegated to ToolViewService. Everything
 * rendered here is server-side HTML and requires no WordPress runtime, network,
 * database, inline event handler, or inline script/style block.
 */
final class ShortcodeSurfaceService
{
    private const MAXIMUM_INPUT_BYTES = 524288;
    private const MAXIMUM_OUTPUT_BYTES = 4194304;
    private const MAXIMUM_SHORTCODES = 64;

    /** @var list<string> */
    private const MAIN_TOOL_SHORTCODES = [
        'ai_memory_package_wizard',
        'ai_memory_setup_url_builder',
        'validator_workbench',
    ];

    /** @var list<string> */
    private const SUPPORTED_SHORTCODES = [
        'adoption_kit',
        'ai_memory_bundle',
        'ai_memory_bundle_catalog',
        'ai_memory_wizard_entry_paths',
        'api_reference',
        'client_examples',
        'conformance_pack',
        'example_catalog',
        'field_registry_catalog',
        'first_message_guide',
        'handoff_packet',
        'protocol_discovery',
        'protocol_fit_chart',
        'protocol_reference',
        'public_operating_layer',
        'registry_catalog',
        'release_readiness_map',
        'schema_catalog',
        'security_header_posture',
        'stack_map',
    ];

    /** @var array<string, list<string>> */
    private const ALLOWED_ATTRIBUTES = [
        'ai_memory_bundle' => ['variant'],
        'client_examples' => ['context'],
        'first_message_guide' => ['context'],
        'handoff_packet' => ['context'],
        'protocol_fit_chart' => ['context'],
        'public_operating_layer' => ['context'],
        'release_readiness_map' => ['context'],
        'security_header_posture' => ['context'],
        'stack_map' => ['context'],
    ];

    /** @var array<string, list<string>> */
    private const ALLOWED_CONTEXTS = [
        'client_examples' => ['default', 'api'],
        'first_message_guide' => ['default', 'validator'],
        'handoff_packet' => ['governance', 'references'],
        'protocol_fit_chart' => ['starter', 'spec'],
        'public_operating_layer' => ['governance', 'references'],
        'release_readiness_map' => ['conformance', 'implementation', 'starter', 'validator'],
        'security_header_posture' => ['api', 'policy'],
        'stack_map' => ['starter', 'spec'],
    ];

    /** @var array<string, string> */
    private const DEFAULT_CONTEXTS = [
        'client_examples' => 'default',
        'first_message_guide' => 'default',
        'handoff_packet' => 'references',
        'protocol_fit_chart' => 'starter',
        'public_operating_layer' => 'references',
        'release_readiness_map' => 'starter',
        'security_header_posture' => 'policy',
        'stack_map' => 'starter',
    ];

    /** @var array<string, string> */
    private array $renderCache = [];

    private readonly ProtocolSurfaceRenderer $protocol;
    private readonly CatalogSurfaceRenderer $catalog;
    private readonly MemorySurfaceRenderer $memory;

    public function __construct(
        string $apiDataDirectory,
        string $wizardDataDirectory,
        string $surfaceDataDirectory
    ) {
        $documents = new SurfaceDocumentRepository(
            $apiDataDirectory,
            $wizardDataDirectory,
            $surfaceDataDirectory
        );
        $support = new SurfaceRenderSupport($documents);
        $this->protocol = new ProtocolSurfaceRenderer($support);
        $this->catalog = new CatalogSurfaceRenderer($support);
        $this->memory = new MemorySurfaceRenderer($support);
    }

    /**
     * @param callable(string): string $translate
     */
    public function expand(string $html, Locale $locale, callable $translate): string
    {
        if (strlen($html) > self::MAXIMUM_INPUT_BYTES) {
            throw new ContentException('Content HTML exceeds the shortcode expansion input bound.');
        }
        if (!str_contains($html, '[uaix_')) {
            return $html;
        }

        $count = 0;
        $result = preg_replace_callback(
            '/\[uaix_([a-z0-9_]{1,64})([^\]\r\n]{0,256})\]/',
            function (array $matches) use ($locale, $translate, &$count): string {
                ++$count;
                if ($count > self::MAXIMUM_SHORTCODES) {
                    throw new ContentException('Content contains too many UAIX shortcodes.');
                }

                $token = $matches[1];
                $source = $matches[0];
                if (in_array($token, self::MAIN_TOOL_SHORTCODES, true)) {
                    return $source;
                }
                if (!in_array($token, self::SUPPORTED_SHORTCODES, true)) {
                    throw new ContentException(sprintf('Unsupported UAIX shortcode: uaix_%s.', $token));
                }

                $rawAttributes = $matches[2];
                $attributes = $this->parseAttributes($token, $rawAttributes);
                $cacheKey = $locale->tag . '|' . $token . '|' . json_encode($attributes, JSON_THROW_ON_ERROR);

                return $this->renderCache[$cacheKey] ??= $this->render($token, $attributes, $locale, $translate);
            },
            $html
        );
        if (!is_string($result)) {
            throw new ContentException('UAIX shortcode expansion failed.');
        }
        if (strlen($result) > self::MAXIMUM_OUTPUT_BYTES) {
            throw new ContentException('Expanded content exceeds the native page output bound.');
        }

        $remaining = [];
        if (preg_match_all('/\[uaix_([a-z0-9_]{1,64})[^\]\r\n]*\]/', $result, $remaining) !== false) {
            foreach ($remaining[1] as $name) {
                if (!in_array($name, self::MAIN_TOOL_SHORTCODES, true)) {
                    throw new ContentException('A UAIX shortcode remained after native surface expansion.');
                }
            }
        }

        return $result;
    }

    /** @return list<string> */
    public function supportedShortcodes(): array
    {
        return array_map(
            static fn (string $name): string => 'uaix_' . $name,
            self::SUPPORTED_SHORTCODES
        );
    }

    /**
     * @param array<string, string> $attributes
     * @param callable(string): string $translate
     */
    private function render(string $token, array $attributes, Locale $locale, callable $translate): string
    {
        $context = $attributes['context'] ?? self::DEFAULT_CONTEXTS[$token] ?? '';

        return match ($token) {
            'adoption_kit' => $this->catalog->renderAdoptionKit($locale, $translate),
            'ai_memory_bundle' => $this->memory->renderMemoryBundle($attributes['variant'] ?? '', $locale, $translate),
            'ai_memory_bundle_catalog' => $this->memory->renderMemoryBundleCatalog($locale, $translate),
            'ai_memory_wizard_entry_paths' => $this->memory->renderWizardEntryPaths($locale, $translate),
            'api_reference' => $this->catalog->renderApiReference($locale, $translate),
            'client_examples' => $this->protocol->renderClientExamples($context, $locale, $translate),
            'conformance_pack' => $this->catalog->renderConformancePack($locale, $translate),
            'example_catalog' => $this->catalog->renderExampleCatalog($locale, $translate),
            'field_registry_catalog' => $this->catalog->renderFieldRegistry($locale, $translate),
            'first_message_guide' => $this->protocol->renderFirstMessageGuide($context, $locale, $translate),
            'handoff_packet' => $this->protocol->renderHandoffPacket($context, $locale, $translate),
            'protocol_discovery' => $this->protocol->renderProtocolDiscovery($locale, $translate),
            'protocol_fit_chart' => $this->protocol->renderProtocolFitChart($context, $translate),
            'protocol_reference' => $this->protocol->renderProtocolReference($locale, $translate),
            'public_operating_layer' => $this->protocol->renderPublicOperatingLayer($context, $locale, $translate),
            'registry_catalog' => $this->catalog->renderRegistryCatalog($locale, $translate),
            'release_readiness_map' => $this->protocol->renderReleaseReadinessMap($context, $locale, $translate),
            'schema_catalog' => $this->catalog->renderSchemaCatalog($locale, $translate),
            'security_header_posture' => $this->protocol->renderSecurityHeaderPosture($context, $translate),
            'stack_map' => $this->protocol->renderStackMap($context, $locale, $translate),
            default => throw new ContentException(sprintf('Unsupported native surface renderer: %s.', $token)),
        };
    }

    /** @return array<string, string> */
    private function parseAttributes(string $token, string $raw): array
    {
        if ($raw === '') {
            return [];
        }
        if (preg_match('/^(?:\s+[a-z][a-z0-9_-]{0,31}="[a-z0-9-]{1,64}")*$/D', $raw) !== 1) {
            throw new ContentException(sprintf('Malformed attributes on uaix_%s.', $token));
        }

        $matches = [];
        if (preg_match_all('/\s+([a-z][a-z0-9_-]{0,31})="([a-z0-9-]{1,64})"/', $raw, $matches) === false) {
            throw new ContentException(sprintf('Unable to parse attributes on uaix_%s.', $token));
        }
        $names = $matches[1];
        $values = $matches[2];
        if (count($names) !== count($values)) {
            throw new ContentException(sprintf('Malformed attributes on uaix_%s.', $token));
        }

        $allowed = self::ALLOWED_ATTRIBUTES[$token] ?? [];
        $attributes = [];
        foreach ($names as $index => $nameValue) {
            $name = $nameValue;
            $value = $values[$index];
            if (!in_array($name, $allowed, true) || array_key_exists($name, $attributes)) {
                throw new ContentException(sprintf('Unsupported or duplicate attribute on uaix_%s.', $token));
            }
            $attributes[$name] = $value;
        }

        if (isset($attributes['context'])) {
            $contexts = self::ALLOWED_CONTEXTS[$token] ?? [];
            if (!in_array($attributes['context'], $contexts, true)) {
                throw new ContentException(sprintf('Unsupported context on uaix_%s.', $token));
            }
        }
        if (isset($attributes['variant']) && preg_match('/^[a-z0-9-]{1,64}$/D', $attributes['variant']) !== 1) {
            throw new ContentException('Unsupported AI Memory bundle variant syntax.');
        }

        return $attributes;
    }
}
