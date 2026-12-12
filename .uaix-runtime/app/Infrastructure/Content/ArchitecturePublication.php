<?php

declare(strict_types=1);

namespace Uaix\Infrastructure\Content;

use Uaix\Domain\Content\ContentRecord;
use Uaix\Exception\ContentException;
use Uaix\Support\Escaper;
use Uaix\Support\Json;
use Uaix\Support\SafeNativeCall;

/** Native, source-owned publication; it never reads the historical site. */
final class ArchitecturePublication
{
    public const PATH = 'specification/architecture-proposals';

    public const API_PATH = '/wp-json/uaix/v1/architecture-proposals';

    /** @var array<string, mixed> */
    private array $data;

    /** @var list<string> */
    private const AFFECTED_PATHS = [
        'get-started', 'specification', 'specification/uai-1', 'specification/standards-fit',
        'schemas', 'registry', 'examples', 'agent-capability-framework', 'uai-1-capability-ladder',
        'spec/capability-adaptive-agent-interoperability', 'spec/capability-surface-matrix',
        'spec/agent-executability-matrix', 'spec/validator-rules', 'spec/implementation-examples',
        'spec/get-action-pattern', 'spec/get-action-security-boundaries', 'spec/no-op-protocol',
        'guides/minimal-access-tier', 'guides/get-action-pattern', 'guides/get-action-security',
        'guides/chatbot-access', 'guides/agent-capability-ladder', 'guides/agent-consent-boundaries',
        'guides/agent-communication-operating-model', 'ai-memory', 'ai-memory/multi-agent-workloads',
        'guides/swarm-failure-and-recovery', 'tools/ai-memory-package-wizard',
        'tools/validator', 'tools/api-reference',
        'tools/conformance-pack', 'specification/agent-file-handoff', 'implementations',
        'implementations/wordpress-reference', 'implementations/dotnet-bridge', 'roadmap',
        'governance/changelog', 'governance/accessibility',
    ];

    public function __construct(string $file)
    {
        $size = SafeNativeCall::fileSize($file);
        if ($size === false || $size < 2 || $size > 262_144 || is_link($file)) {
            throw new ContentException('Architecture publication is unavailable or exceeds its bound.');
        }
        $this->data = Json::readObject($file);
        if ($this->text($this->data, 'route') !== self::PATH || $this->text($this->data, 'status') !== 'PROPOSED') {
            throw new ContentException('Architecture publication identity or status is invalid.');
        }
    }

    public function affects(string $path): bool
    {
        return in_array($path, self::AFFECTED_PATHS, true);
    }

    public function record(): ContentRecord
    {
        $localized = [];
        foreach (['zh-CN', 'fr-FR', 'es-ES'] as $tag) {
            $copy = $this->copy($tag);
            $localized[$tag] = [
                'title' => $this->text($copy, 'title'),
                'excerpt' => $this->text($copy, 'summary'),
                'html' => $this->panel($tag),
                'notice' => $this->text($copy, 'source'),
            ];
        }

        return ContentRecord::fromArray([
            'id' => 'native:architecture-proposals',
            'document_code' => $this->text($this->data, 'document_id'),
            'type' => 'page', 'path' => self::PATH, 'canonical_path' => self::PATH,
            'parent_path' => 'specification', 'slug' => 'architecture-proposals',
            'title' => $this->text($this->data, 'title'),
            'excerpt' => $this->text($this->data, 'summary'), 'html' => $this->publicationHtml(static fn (string $text): string => $text, 'en'),
            'metadata' => ['publication_status' => 'PROPOSED', 'native_locale_summaries' => $localized],
        ]);
    }

    public function panel(string $locale): string
    {
        $copy = $this->copy($locale);
        $html = '<section class="uaix-architecture-proposal-panel uaix-proof-path"'
            . ' aria-labelledby="architecture-proposal-heading" data-proposal-status="PROPOSED">'
            . '<h2 id="architecture-proposal-heading">' . Escaper::html($this->text($copy, 'title')) . '</h2>';
        foreach (['summary', 'status', 'source'] as $field) {
            $html .= '<p>' . Escaper::html($this->text($copy, $field)) . '</p>';
        }

        return $html . '<p><a href="/en-us/' . self::PATH . '/" hreflang="en">'
            . Escaper::html($this->text($copy, 'link')) . '</a> · <a href="' . self::API_PATH . '">'
            . Escaper::html($this->text($copy, 'machine')) . '</a></p></section>';
    }

    /**
     * Display-only full reading aid. Exact canonical source keys are required for the whole
     * publication; a changed or missing source segment falls back to the existing summary.
     * The native summary metadata still governs noindex and alternate eligibility.
     * @param array<string, mixed> $sourceText
     * @return array{title: string, excerpt: string, html: string, notice: string}|null
     */
    public function readingAid(string $locale, array $sourceText): ?array
    {
        if (!in_array($locale, ['zh-CN', 'fr-FR', 'es-ES'], true)) {
            return null;
        }
        $complete = true;
        $translate = static function (string $source) use ($sourceText, &$complete): string {
            $value = $sourceText[$source] ?? null;
            if (!is_string($value) || trim($value) === '' || ($value === $source && $source !== 'Document')) {
                $complete = false;
                return $source;
            }
            return $value;
        };
        $title = $translate($this->text($this->data, 'title'));
        $excerpt = $translate($this->text($this->data, 'summary'));
        $notice = $translate('The English proposal remains the source for normative interpretation. '
            . 'This full reading aid does not constitute an adopted standard, an independent translation approval or interoperability evidence.');
        $body = $this->publicationHtml($translate, $locale);
        if (!$complete) {
            return null;
        }
        $source = '<p class="uaix-localized-authority-note" role="note">' . Escaper::html($notice)
            . ' <a href="/en-us/' . self::PATH . '/" hreflang="en">'
            . Escaper::html($this->text($this->copy($locale), 'link')) . '</a></p>';
        return ['title' => $title, 'excerpt' => $excerpt, 'html' => $source . $body, 'notice' => $notice];
    }

    /** @param callable(string): string $translate */
    private function publicationHtml(callable $translate, string $lang): string
    {
        $html = '<div class="uaix-architecture-proposal" data-proposal-status="PROPOSED" lang="'
            . Escaper::attribute($lang) . '">'
            . '<p><strong>PROPOSED · ' . Escaper::html($this->text($this->data, 'document_id'))
            . ' · ' . Escaper::html($translate('Document')) . ' ' . Escaper::html($this->text($this->data, 'document_version')) . '</strong></p>'
            . '<p>' . Escaper::html($translate($this->text($this->data, 'boundary'))) . '</p>'
            . '<h2 id="status-and-scope">' . Escaper::html($translate('Status and scope')) . '</h2><dl>';
        foreach (Json::objectOrEmpty($this->data['classifications'] ?? null) as $label => $meaning) {
            if (!is_string($meaning)) {
                throw new ContentException('Publication classification must contain text.');
            }
            $html .= '<dt><strong>' . Escaper::html($label) . '</strong></dt><dd>'
                . Escaper::html($translate($meaning)) . '</dd>';
        }
        $html .= '</dl><p><a href="' . self::API_PATH . '">'
            . Escaper::html($translate('Proposal catalog, schemas, fixtures and reference evidence')) . '</a></p>';
        foreach (Json::list($this->data['sections'] ?? null) ?? [] as $value) {
            $section = Json::objectOrEmpty($value);
            $id = Escaper::attribute('proposal-' . $this->text($section, 'id'));
            $html .= '<section aria-labelledby="' . $id . '"><h2 id="' . $id . '">'
                . Escaper::html($translate($this->text($section, 'title'))) . '</h2>';
            foreach (Json::list($section['paragraphs'] ?? null) ?? [] as $paragraph) {
                if (!is_string($paragraph)) {
                    throw new ContentException('Publication paragraph must contain text.');
                }
                $html .= '<p>' . Escaper::html($translate($paragraph)) . '</p>';
            }
            $html .= '</section>';
        }

        return $html . '</div>';
    }

    /** @return array<string, mixed> */
    private function copy(string $locale): array
    {
        $locales = Json::objectOrEmpty($this->data['locales'] ?? null);

        return Json::objectOrEmpty($locales[$locale] ?? $locales['en-US'] ?? null);
    }

    /** @param array<string, mixed> $record */
    private function text(array $record, string $key): string
    {
        $value = $record[$key] ?? null;
        if (!is_string($value) || $value === '') {
            throw new ContentException('Required architecture publication text is missing: ' . $key);
        }

        return $value;
    }
}
