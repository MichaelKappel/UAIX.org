<?php

declare(strict_types=1);

namespace Uaix\Domain\Seo;

use UnexpectedValueException;
use Uaix\Domain\Locale\Locale;
use Uaix\Domain\Locale\LocaleContentService;
use Uaix\Domain\Locale\LocaleRepository;
use Uaix\Domain\Locale\LocalizedContent;

final class SeoService
{
    private const FULL_SITE_NAME = 'Universal Artificial Intelligence Exchange';
    private const CURRENT_ATTRIBUTION = 'Michael Joseph Kappel, MCP';
    private const CURRENT_STANDARD = 'UAI-1';
    private const INDEX_ROBOTS =
        'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1';
    private const AVAILABILITY_NOTICE_ROBOTS =
        'noindex, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1';
    private const HOME_DESCRIPTION =
        'UAI-1 is an open exchange contract for auditable, async-capable AI-to-AI communication. '
        . 'UAIX publishes the specification, transport bindings, trust channels, error registry, '
        . 'conformance levels, field registry, examples, validator, conformance pack, public roadmap, '
        . 'implementation evidence checklist, implementation tracks, and changelog for the current public record.';
    private const NEWS_TITLE =
        'UAIX News and Release Notes | Universal Artificial Intelligence Exchange';
    private const NEWS_DESCRIPTION =
        'UAIX news, release notes, implementation updates, and public records covering UAI, UAI-1, '
        . 'and the wider public record.';
    private const HANDOFF_DESCRIPTION =
        'AGENTS.md-triggered local file intake for AI project handoff. Define active drop buckets, '
        . 'direct bucket review, dispositions, trust boundaries, and archive handling for files supplied '
        . 'during AI work.';
    private const UAI_FILES_DESCRIPTION =
        'Public guide to every UAIX .uai memory file, closed required-file-set rules, universal required files, '
        . 'profile-required files, content-triggered required files, out-of-scope handling, and required read order.';
    private const SOCIAL_IMAGE_PATH =
        '/assets/seo/uaix-search-preview-1200x630.png';
    private const SOCIAL_IMAGE_ALT = 'UAIX preview card for the public UAI-1 standards surface.';
    private const SOCIAL_IMAGE_WIDTH = 1200;
    private const SOCIAL_IMAGE_HEIGHT = 630;
    private const SOCIAL_IMAGE_TYPE = 'image/png';

    /** @var list<string> */
    private const TECHNICAL_PATHS = [
        'get-started',
        'ai-ready-web',
        'specification/agent-file-handoff',
        'specification',
        'specification/uai-1',
        'schemas',
        'registry',
        'examples',
        'tools',
        'tools/validator',
        'tools/ai-memory-package-wizard',
        'tools/uai-memory-management',
        'implementations',
        'implementations/wordpress-reference',
        'implementations/dotnet-bridge',
        'implementations/dotnet-nuget',
    ];

    /** @var list<string> */
    private const DOCUMENT_PATHS = [
        'about',
        'about/mission',
        'about/references',
        'about/related-links',
        'governance',
        'governance/changelog',
        'press',
    ];

    /** @var list<string> */
    private const BASE_TOPICS = [
        'UAIX',
        'Universal Advanced Intelligence Exchange',
        'UAI',
        'Universal Advanced Intelligence',
        'UAI-1',
        'AI-to-AI communication',
        'interoperability standards',
        'conformance validation',
        'machine-readable schemas',
        'registry records',
        'validator guidance',
        'API reference',
        'OpenAPI',
        'conformance pack',
        'public roadmap',
        'implementation tracks',
        'implementation evidence',
        'release evidence',
    ];

    /** @var list<string> */
    private const AGENT_FILE_HANDOFF_TOPICS = [
        'Agent File Handoff',
        'File Handoff',
        'AI project handoff',
        'AGENTS.md',
        'AI file intake',
        '.uai',
        'AI agents',
        'AI workflow',
        'AI memory',
        'project context',
        'local file handoff',
        'active bucket review',
        'review disposition',
        'trust boundary',
    ];

    /** @var list<string> */
    private const UAI_FILE_GUIDE_TOPICS = [
        '.uai file guide',
        'AI Memory files',
        'Project Handoff files',
        'closed required file set',
        'universal required file',
        'profile-required file',
        'content-triggered required file',
        'out-of-scope file',
        'UAIX package memory',
    ];

    public function __construct(
        private readonly string $origin,
        private readonly LocaleRepository $locales,
        private readonly LocaleContentService $localizer
    ) {
    }

    public function forContent(LocalizedContent $content, bool $unprefixedAlias = false): SeoMetadata
    {
        $record = $content->source;
        $path = $record->canonicalPath;
        $canonical = $this->localizedUrl($content->locale, $path);
        $pack = $this->localizer->pack($content->locale);
        if ($record->path === '') {
            $title = $this->localizer->literal(
                $pack,
                'UAIX | UAI-1 Open Exchange Contract for AI Systems'
            );
        } elseif ($record->path === 'news') {
            $title = $this->localizer->literal($pack, self::NEWS_TITLE);
        } elseif ($record->type === 'post') {
            $titleTemplate = $this->localizer->literal(
                $pack,
                '%1$s | UAIX News | UAI and UAI-1 Updates'
            );
            $title = sprintf($titleTemplate, $content->title);
        } elseif ($record->path === 'specification/agent-file-handoff') {
            $title = $this->localizer->literal($pack, 'Agent File Handoff Specification | UAIX');
        } else {
            $titleTemplate = $this->localizer->literal(
                $pack,
                '%1$s | UAIX | Universal Artificial Intelligence Exchange'
            );
            $title = sprintf($titleTemplate, $content->title);
        }

        $title = \Uaix\Support\InteroperabilityFoundation::brand($title);
        $description = $record->type === 'post' ? $this->contentDescription($content) : \Uaix\Support\InteroperabilityFoundation::currentCopy($this->contentDescription($content), $record->path);

        $topics = $this->topicsForPath($record->path);
        $pageType = $this->structuredPageType($record->type, $record->path);
        $image = $this->origin . self::SOCIAL_IMAGE_PATH;
        $imageAlt = $this->socialImageAlt($content);
        $articlePublished = $record->type === 'post' && $record->publishedAt !== ''
            ? $record->publishedAt
            : null;
        $articleModified = $record->type === 'post' && $record->sourceModifiedAt !== ''
            ? $record->sourceModifiedAt
            : null;

        return new SeoMetadata(
            title: $title,
            description: $description,
            canonical: $canonical,
            alternates: $content->reviewed ? $this->alternates($path, $record) : [],
            robots: $content->reviewed
                ? self::INDEX_ROBOTS
                : self::AVAILABILITY_NOTICE_ROBOTS,
            siteName: $this->siteName($content->locale),
            openGraphType: $record->type === 'post' ? 'article' : 'website',
            openGraphLocale: $this->openGraphLocale($content->locale),
            openGraphLocaleAlternates: $this->openGraphLocaleAlternates($content->locale),
            socialImage: $image,
            socialImageAlt: $imageAlt,
            socialImageWidth: self::SOCIAL_IMAGE_WIDTH,
            socialImageHeight: self::SOCIAL_IMAGE_HEIGHT,
            socialImageType: self::SOCIAL_IMAGE_TYPE,
            keywords: implode(', ', $topics),
            articlePublishedTime: $articlePublished,
            articleModifiedTime: $articleModified,
            structuredData: $this->structuredData(
                $content->locale,
                $canonical,
                $title,
                $description,
                $pageType,
                $topics,
                $path,
                $content
            )
        );
    }

    public function forPath(
        Locale $locale,
        string $path,
        string $title,
        string $description,
        string $robots = 'noindex, follow'
    ): SeoMetadata {
        $path = trim($path, '/');
        $canonical = $this->localizedUrl($locale, $path);
        $description = $this->truncate(trim($description), 165);
        $topics = self::BASE_TOPICS;
        $image = $this->origin . self::SOCIAL_IMAGE_PATH;
        $imageAlt = $this->translated($locale, self::SOCIAL_IMAGE_ALT);

        return new SeoMetadata(
            title: $title,
            description: $description,
            canonical: $canonical,
            alternates: $this->alternates($path),
            robots: $robots,
            siteName: $this->siteName($locale),
            openGraphType: 'website',
            openGraphLocale: $this->openGraphLocale($locale),
            openGraphLocaleAlternates: $this->openGraphLocaleAlternates($locale),
            socialImage: $image,
            socialImageAlt: $imageAlt,
            socialImageWidth: self::SOCIAL_IMAGE_WIDTH,
            socialImageHeight: self::SOCIAL_IMAGE_HEIGHT,
            socialImageType: self::SOCIAL_IMAGE_TYPE,
            keywords: implode(', ', $topics),
            articlePublishedTime: null,
            articleModifiedTime: null,
            structuredData: $this->structuredData(
                $locale,
                $canonical,
                $title,
                $description,
                'WebPage',
                $topics,
                $path
            )
        );
    }

    /** @return array<string, string> */
    private function alternates(string $path, ?\Uaix\Domain\Content\ContentRecord $record = null): array
    {
        $alternates = [];
        foreach ($this->locales->all() as $locale) {
            if ($record !== null && !$this->localizer->isReviewedPublication($record, $locale)) { continue; }
            $alternates[$locale->tag] = $this->localizedUrl($locale, $path);
        }
        $alternates['x-default'] = $this->localizedUrl($this->locales->default(), $path);

        return $alternates;
    }

    /** @return list<string> */
    private function openGraphLocaleAlternates(Locale $current): array
    {
        $alternates = [];
        foreach ($this->locales->all() as $locale) {
            if ($locale->tag !== $current->tag) {
                $alternates[] = $this->openGraphLocale($locale);
            }
        }

        return $alternates;
    }

    private function openGraphLocale(Locale $locale): string
    {
        return str_replace('-', '_', $locale->tag);
    }

    private function siteName(Locale $locale): string
    {
        $pack = $this->localizer->pack($locale);

        return \Uaix\Support\InteroperabilityFoundation::name($locale->tag) . ' (UAIX)';
    }

    private function localizedUrl(Locale $locale, string $path): string
    {
        $suffix = $path === '' ? '' : trim($path, '/') . '/';

        return rtrim($this->origin, '/') . '/' . $locale->urlTag . '/' . $suffix;
    }

    private function structuredPageType(string $contentType, string $path): string
    {
        if ($contentType === 'post') {
            return 'BlogPosting';
        }
        if ($path === '') {
            return 'WebPage';
        }
        if (
            $path === 'ai-memory/uai-files'
            || str_starts_with($path, 'ai-memory/uai-files/')
            || $path === 'ai-ready-web'
            || str_starts_with($path, 'ai-ready-web/')
            || in_array($path, self::TECHNICAL_PATHS, true)
        ) {
            return 'TechArticle';
        }
        if (in_array($path, self::DOCUMENT_PATHS, true)) {
            return 'DigitalDocument';
        }

        return 'WebPage';
    }

    /** @return list<string> */
    private function topicsForPath(string $path): array
    {
        $topics = self::BASE_TOPICS;
        if ($path === 'specification/agent-file-handoff') {
            $topics = [...$topics, ...self::AGENT_FILE_HANDOFF_TOPICS];
        }
        if ($path === 'ai-memory/uai-files' || str_starts_with($path, 'ai-memory/uai-files/')) {
            $topics = [...$topics, ...self::UAI_FILE_GUIDE_TOPICS];
        }

        return array_values(array_unique($topics));
    }

    /**
     * @param list<string> $topics
     * @return array<string, mixed>
     */
    private function structuredData(
        Locale $locale,
        string $canonical,
        string $title,
        string $description,
        string $pageType,
        array $topics,
        string $path,
        ?LocalizedContent $content = null
    ): array {
        $root = rtrim($this->origin, '/') . '/';
        $organizationId = $root . '#organization';
        $websiteId = $root . '#website';
        $attributionId = $root . '#current-attribution';
        $pageId = $canonical . '#webpage';
        $breadcrumbId = $canonical . '#breadcrumb';
        $image = $this->origin . self::SOCIAL_IMAGE_PATH;
        $imageAlt = $content !== null
            ? $this->socialImageAlt($content)
            : $this->translated($locale, self::SOCIAL_IMAGE_ALT);
        $topicGraph = array_map(
            static fn (string $topic): array => [
                '@type' => 'Thing',
                'name' => $topic,
            ],
            $topics
        );
        $pageNode = [
            '@type' => $pageType,
            '@id' => $pageId,
            'url' => $canonical,
            'name' => $title,
            'description' => $description,
            'about' => $topicGraph,
            'keywords' => implode(', ', $topics),
            'isPartOf' => ['@id' => $websiteId],
            'inLanguage' => $locale->tag,
            'author' => ['@id' => $attributionId],
            'publisher' => ['@id' => $organizationId],
            'primaryImageOfPage' => [
                '@type' => 'ImageObject',
                'url' => $image,
                'contentUrl' => $image,
                'width' => self::SOCIAL_IMAGE_WIDTH,
                'height' => self::SOCIAL_IMAGE_HEIGHT,
                'encodingFormat' => self::SOCIAL_IMAGE_TYPE,
                'caption' => $imageAlt,
            ],
            'breadcrumb' => ['@id' => $breadcrumbId],
        ];
        if ($content !== null) {
            $pageNode['headline'] = $content->title;
            if ($path !== 'news' && $content->source->publishedAt !== '') {
                $pageNode['datePublished'] = $content->source->publishedAt;
            }
            if ($path !== 'news' && $content->source->sourceModifiedAt !== '') {
                $pageNode['dateModified'] = $content->source->sourceModifiedAt;
            }
        }
        if ($pageType === 'TechArticle') {
            $pageNode['version'] = self::CURRENT_STANDARD;
        }

        $graph = [
            [
                '@type' => 'Organization',
                '@id' => $organizationId,
                'name' => \Uaix\Support\InteroperabilityFoundation::name($locale->tag),
                'alternateName' => 'UAIX',
                'url' => $root,
                'description' => $this->translated(
                    $locale,
                    'Public standards and publication site for UAI, with UAI-1 as the current open exchange '
                        . 'contract for auditable, async-capable AI-to-AI communication and a published operating '
                        . 'layer for transport, trust, errors, and conformance.'
                ),
                'knowsAbout' => $topics,
                'logo' => $image,
            ],
            [
                '@type' => 'WebSite',
                '@id' => $websiteId,
                'url' => $root,
                'name' => $this->siteName($locale),
                'alternateName' => 'UAIX',
                'description' => $this->translated(
                    $locale,
                    'UAIX publishes the UAI-1 specification, transport bindings, trust channels, error registry, '
                        . 'conformance levels, field registry, examples, validator guidance, conformance pack, '
                        . 'public roadmap, implementation evidence checklist, implementation tracks, and '
                        . 'changelog for the current public record.'
                ),
                'about' => $topicGraph,
                'publisher' => ['@id' => $organizationId],
                'inLanguage' => $locale->tag,
                'potentialAction' => [
                    '@type' => 'SearchAction',
                    'target' => $this->localizedUrl($locale, 'search') . '{search_term_string}/',
                    'query-input' => 'required name=search_term_string',
                ],
            ],
            [
                '@type' => 'Person',
                '@id' => $attributionId,
                'name' => self::CURRENT_ATTRIBUTION,
                'url' => $this->localizedUrl($locale, 'about/references'),
            ],
            $pageNode,
        ];

        if ($path === 'specification/agent-file-handoff') {
            $graph[] = [
                '@type' => 'DefinedTerm',
                '@id' => $canonical . '#agent-file-handoff-term',
                'name' => 'Agent File Handoff',
                'alternateName' => 'File Handoff',
                'description' => $this->translated(
                    $locale,
                    'AGENTS.md-triggered local file intake for AI project handoff, requiring active dropped files '
                        . 'to become visible, reviewed, and dispositioned before broad work.'
                ),
                'url' => $canonical,
                'inDefinedTermSet' => [
                    '@type' => 'DefinedTermSet',
                    'name' => $this->translated($locale, 'UAIX Specification Terms'),
                    'url' => $this->localizedUrl($locale, 'specification'),
                ],
                'isPartOf' => ['@id' => $pageId],
            ];
        }

        $graph[] = [
            '@type' => 'BreadcrumbList',
            '@id' => $breadcrumbId,
            'itemListElement' => $this->breadcrumbs($locale, $canonical, $path, $title, $content),
        ];

        return [
            '@context' => 'https://schema.org',
            '@graph' => $graph,
        ];
    }

    /** @return list<array<string, mixed>> */
    private function breadcrumbs(
        Locale $locale,
        string $canonical,
        string $path,
        string $title,
        ?LocalizedContent $content
    ): array {
        $items = [[
            '@type' => 'ListItem',
            'position' => 1,
            'name' => $this->translated($locale, 'Home'),
            'item' => $this->localizedUrl($locale, ''),
        ]];
        if ($path === '') {
            return $items;
        }
        if ($path === 'news') {
            return $items;
        }

        $parentPath = $content?->source->parentPath ?? '';
        if ($parentPath === '' && str_contains($path, '/')) {
            $parentPath = substr($path, 0, (int) strrpos($path, '/'));
        }
        $parentSegments = $parentPath === '' ? [] : explode('/', $parentPath);
        $accumulatedPath = '';
        foreach ($parentSegments as $segment) {
            $accumulatedPath = ltrim($accumulatedPath . '/' . $segment, '/');
            $items[] = [
                '@type' => 'ListItem',
                'position' => count($items) + 1,
                'name' => $this->breadcrumbLabel($locale, $segment),
                'item' => $this->localizedUrl($locale, $accumulatedPath),
            ];
        }
        $items[] = [
            '@type' => 'ListItem',
            'position' => count($items) + 1,
            'name' => $content !== null ? $content->title : $title,
            'item' => $canonical,
        ];

        return $items;
    }

    private function breadcrumbLabel(Locale $locale, string $segment): string
    {
        $label = ucwords(str_replace('-', ' ', $segment));
        $label = str_replace(
            ['Ai ', 'Api', 'Uai', 'Dotnet', 'Uaix'],
            ['AI ', 'API', 'UAI', '.NET', 'UAIX'],
            $label
        );

        return $this->translated($locale, $label);
    }

    private function translated(Locale $locale, string $source): string
    {
        return $this->localizer->literal($this->localizer->pack($locale), $source);
    }

    private function contentDescription(LocalizedContent $content): string
    {
        $path = $content->source->path;
        $pack = $this->localizer->pack($content->locale);
        $special = match ($path) {
            '' => self::HOME_DESCRIPTION,
            'news' => self::NEWS_DESCRIPTION,
            'specification/agent-file-handoff' => self::HANDOFF_DESCRIPTION,
            'ai-memory/uai-files' => self::UAI_FILES_DESCRIPTION,
            default => '',
        };
        if ($special !== '') {
            return $this->localizer->literal($pack, $special);
        }

        $description = trim(strip_tags($content->excerpt));
        if ($description === '') {
            $description = trim(preg_replace('/\s+/u', ' ', strip_tags($content->html)) ?? '');
        }

        return $this->truncate($description, 165);
    }

    private function socialImageAlt(LocalizedContent $content): string
    {
        if ($content->source->path === 'news') {
            return $this->translated($content->locale, self::SOCIAL_IMAGE_ALT);
        }

        return sprintf(
            $this->translated($content->locale, '%1$s | UAIX preview card'),
            $content->title
        );
    }

    private function truncate(string $value, int $maximumCharacters): string
    {
        if ($maximumCharacters < 1) {
            return '';
        }
        if (preg_match('//u', $value) !== 1) {
            throw new UnexpectedValueException('SEO text must be valid UTF-8.');
        }

        $byteLength = strlen($value);
        $offset = 0;
        $characters = 0;
        while ($offset < $byteLength && $characters < $maximumCharacters + 1) {
            $leadByte = ord($value[$offset]);
            $offset += match (true) {
                $leadByte <= 0x7f => 1,
                $leadByte <= 0xdf => 2,
                $leadByte <= 0xef => 3,
                default => 4,
            };
            ++$characters;
        }

        if ($offset >= $byteLength && $characters <= $maximumCharacters) {
            return $value;
        }

        $trimmed = substr($value, 0, $offset);
        $space = strrpos($trimmed, ' ');
        if ($space !== false) {
            $trimmed = substr($trimmed, 0, $space);
        }

        return rtrim($trimmed, " \t\n\r\0\x0B.,;:-") . '.';
    }
}
