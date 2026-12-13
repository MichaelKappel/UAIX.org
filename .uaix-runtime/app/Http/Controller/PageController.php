<?php

declare(strict_types=1);

namespace Uaix\Http\Controller;

use Uaix\Domain\Content\ContentRecord;
use Uaix\Domain\Content\ContentRepository;
use Uaix\Domain\Locale\Locale;
use Uaix\Domain\Locale\LocaleContentService;
use Uaix\Domain\Locale\LocaleRepository;
use Uaix\Domain\Locale\LocalizedContent;
use Uaix\Domain\Locale\UrlGenerator;
use Uaix\Domain\Seo\SeoService;
use Uaix\Http\Request;
use Uaix\Http\Response;
use Uaix\Infrastructure\Content\ShortcodeSurfaceService;
use Uaix\Infrastructure\Content\ArchitecturePublication;
use Uaix\Infrastructure\Tool\ToolViewService;
use Uaix\Infrastructure\View\PageRenderer;
use Uaix\Infrastructure\View\ViewRenderer;
use Uaix\Support\Escaper;
use Uaix\Support\Json;

final class PageController
{
    /** @param array<string, mixed> $site */
    public function __construct(
        private readonly ContentRepository $content,
        private readonly LocaleRepository $locales,
        private readonly LocaleContentService $localizer,
        private readonly UrlGenerator $urls,
        private readonly SeoService $seo,
        private readonly ToolViewService $tools,
        private readonly ShortcodeSurfaceService $surfaces,
        private readonly ViewRenderer $views,
        private readonly PageRenderer $pageRenderer,
        private readonly array $site,
        private readonly ?ArchitecturePublication $architecturePublication = null
    ) {
    }

    /** @param array<string, string> $parameters */
    public function localized(Request $request, array $parameters): Response
    {
        $locale = $this->locales->find($parameters['locale'] ?? '');
        if ($locale === null) {
            return $this->notFound($request, $this->locales->default());
        }

        return $this->show($request, $locale, $parameters['path'] ?? '', false);
    }

    /** @param array<string, string> $parameters */
    public function unprefixed(Request $request, array $parameters): Response
    {
        if (($parameters['path'] ?? '') === '') {
            $legacy = $this->legacyWordPressQuery($request);
            if ($legacy !== null) {
                return $legacy;
            }
        }

        return $this->show($request, $this->locales->default(), $parameters['path'] ?? '', true);
    }

    private function legacyWordPressQuery(Request $request): ?Response
    {
        $raw = '';
        foreach (['page_id', 'p', 'attachment_id'] as $key) {
            if (array_key_exists($key, $request->queryParameters())) {
                $raw = $request->query($key);
                break;
            }
        }
        if ($raw === '') {
            return null;
        }
        if (!ctype_digit($raw) || (int) $raw < 1) {
            return Response::problem(404, 'Not Found', 'The requested legacy WordPress record was not found.');
        }

        $wordpressId = (int) $raw;
        if ($wordpressId === 2) {
            return Response::problem(
                410,
                'Content retired',
                'The default WordPress Sample Page is not part of the UAIX publication contract.'
            );
        }
        if ($wordpressId === 470) {
            return Response::redirect(
                $this->urls->localized($this->locales->default(), 'about/contact-and-review'),
                301
            );
        }
        foreach ($this->content->all() as $record) {
            if ($record->wordpressId === $wordpressId) {
                return Response::redirect($this->urls->localized($this->locales->default(), $record->path), 301);
            }
        }

        return Response::problem(404, 'Not Found', 'The requested legacy WordPress record was not found.');
    }

    private function show(Request $request, Locale $locale, string $path, bool $unprefixed): Response
    {
        $path = $this->normalizePath($path);
        if ($path === null) {
            return $this->notFound($request, $locale);
        }
        $record = $this->content->find($path);
        if ($record === null) {
            $alias = $this->content->findByAlias($path);
            if ($alias !== null) {
                return Response::redirect($this->urls->localized($locale, $alias->path), 301);
            }

            return $this->notFound($request, $locale);
        }

        $localized = $this->expandToolViews($this->localizer->localize($record, $locale), $locale);
        $pack = $this->localizer->pack($locale);
        $translate = fn (string $source): string => $this->localizer->literal($pack, $source);
        if ($record->path === ArchitecturePublication::PATH && !$locale->default) {
            $aid = $this->architecturePublication?->readingAid($locale->tag, Json::objectOrEmpty($pack['sourceText'] ?? null));
            if ($aid !== null) {
                // Full local reading aid, not a change in the proposal's publication/indexing policy.
                $localized = new LocalizedContent(
                    $record, $locale, $aid['title'], $aid['excerpt'], $aid['html'], false, $aid['notice']
                );
            }
        }
        $hmcRelatedPaths = [
            'specification', 'specification/uai-1', 'guides/agent-communication-operating-model',
        ];
        if (in_array($record->path, $hmcRelatedPaths, true)) {
            $localized = new LocalizedContent(
                $record,
                $locale,
                $localized->title,
                $localized->excerpt,
                $localized->html . '<p lang="' . Escaper::attribute($locale->default ? 'en' : $locale->tag)
                    . '"><a href="/en-us/human-machine-communication/" hreflang="en">'
                    . Escaper::html($translate('Human–Machine Communication: HMC-1 (English proposed draft)')) . '</a>. '
                    . Escaper::html($translate('Separate human communication principles; stable UAI-1 remains unchanged.')) . '</p>',
                $localized->reviewed,
                $localized->translationState
            );
        }
        if ($this->architecturePublication?->affects($record->path)) {
            $localized = new LocalizedContent(
                $record,
                $locale,
                $localized->title,
                $localized->excerpt,
                $localized->html . $this->architecturePublication->panel($locale->tag),
                $localized->reviewed,
                $localized->translationState
            );
        }
        // Interim safety advisory: do not present superseded unsafe examples as current guidance.
        if (\Uaix\Support\InteroperabilityFoundation::isLegacyGetPage($record->path)) {
            $localized = new LocalizedContent($record, $locale, $localized->title,
                'RFC 9110 — GET / HEAD: safe retrieval; authorized mutation requires an appropriate method.',
                \Uaix\Support\InteroperabilityFoundation::safeGetAdvisory($locale->tag), false, 'notice');
        } elseif ($record->type !== 'post' && \Uaix\Support\InteroperabilityFoundation::consumerMigrationPage($record->path)) {
            $localized = new LocalizedContent($record, $locale,
                \Uaix\Support\InteroperabilityFoundation::currentCopy($localized->title,$record->path),
                \Uaix\Support\InteroperabilityFoundation::currentCopy($localized->excerpt,$record->path),
                \Uaix\Support\InteroperabilityFoundation::consumerMigrationCopy(\Uaix\Support\InteroperabilityFoundation::currentCopy($localized->html,$record->path),$record->path,$locale->tag), false, 'notice');
        } elseif ($record->type !== 'post' && \Uaix\Support\InteroperabilityFoundation::isCurrentBrandPage($record->path)) {
            $localized = new LocalizedContent($record, $locale,
                \Uaix\Support\InteroperabilityFoundation::currentCopy($localized->title, $record->path), \Uaix\Support\InteroperabilityFoundation::currentCopy($localized->excerpt, $record->path),
                \Uaix\Support\InteroperabilityFoundation::currentCopy($localized->html, $record->path), $localized->reviewed, $localized->translationState);
        }
        $metadata = $this->seo->forContent($localized, $unprefixed);
        $body = match (true) {
            $record->path === '' => $this->renderHome($locale),
            $record->path === 'news' => $this->renderNewsIndex($localized, $locale),
            $record->type === 'post' => $this->renderNewsSingle($localized, $record, $locale),
            default => $this->views->render('pages/show.php', [
                'content' => $localized,
                'record' => $record,
                'locale' => $locale,
                't' => $translate,
                'url' => fn (string $target = ''): string => $this->urls->localized($locale, $target),
                'escape' => static fn (mixed $value): string => Escaper::html(is_scalar($value) ? (string) $value : ''),
            ]),
        };

        return $this->pageRenderer->response(
            $body,
            $locale,
            $metadata,
            $request->path(),
            $localized,
            $unprefixed,
            cspNonce: $this->cspNonce($request)
        );
    }

    private function expandToolViews(LocalizedContent $content, Locale $locale): LocalizedContent
    {
        $html = $content->html;
        if (!str_contains($html, '[uaix_')) {
            return $content;
        }
        $pack = $this->localizer->pack($locale);
        $translate = fn (string $source): string => $this->localizer->literal($pack, $source);
        $html = $this->surfaces->expand($html, $locale, $translate);
        $tools = [
            '[uaix_ai_memory_package_wizard]' => fn (): string => $this->views->render(
                'tools/wizard.php',
                [...$this->tools->wizardContext($locale), 't' => $translate]
            ),
            '[uaix_ai_memory_setup_url_builder]' => fn (): string => $this->views->render(
                'tools/setup-builder.php',
                [...$this->tools->setupBuilderContext($locale), 't' => $translate]
            ),
            '[uaix_validator_workbench]' => fn (): string => $this->views->render(
                'tools/validator.php',
                [...$this->tools->validatorContext($locale), 't' => $translate]
            ),
        ];
        foreach ($tools as $token => $render) {
            if (!str_contains($html, $token)) {
                continue;
            }
            $html = str_replace($token, $render(), $html);
        }
        if (str_contains($html, 'data-memory-setup-url-builder')) {
            $html = str_replace([
                'Build one exact, shareable setup URL and a tailored agent prompt before opening the full AI Memory Package Wizard.',
                'Choose the durable-memory shape and project behaviors, then copy either a Create prompt for inspected first-time setup or an Update prompt that preserves unspecified settings and applies explicit desired changes after local verification.',
                'verify the created ZIP by exact path, byte, and hash readback',
                'After choosing the URL options, open the',
                'to complete package metadata, credential inventory, source authority, receiver guidance, review, and export.',
            ], [
                'Review the setup form and copy its generated prompt into your AI agent.',
                'Keep or change the defaults; the generated prompt includes the appropriate configuration and instructions.',
                'verify actual agent-authored files by exact path, byte, and hash readback where applicable',
                'For optional advanced reference guidance, open the',
                'for applicable profile requirements. The receiving agent authors and validates the actual project files in the authorized environment.',
            ], $html);

            $html = str_replace([
                'Choose the durable-memory shape and project behaviors',
                'A Create prompt tells the receiving agent to inspect the codebase deeply, infer the actual stack, populate architecture and coding standards from repository evidence, create only required files, and merge any useful existing memory.',
                'Keep prompt intent out of URL state and tailor repository inspection',
            ], [
                'Choose your project type and code scope first, then the durable-memory shape and project behaviors',
                'A Create prompt tells the receiving agent to inspect actual project artifacts, establish source authority, create only required files, and apply software-specific guidance only to actual code-bearing work.',
                'Keep prompt intent out of URL state and tailor project inspection',
            ], $html);
        }
        if ($html === $content->html) {
            return $content;
        }

        return new LocalizedContent(
            $content->source,
            $content->locale,
            $content->title,
            $content->excerpt,
            $html,
            $content->reviewed,
            $content->translationState
        );
    }

    private function renderHome(Locale $locale): string
    {
        $pack = $this->localizer->pack($locale);
        $homepageMods = $pack['homepageMods'] ?? [];
        if (!is_array($homepageMods)) {
            $homepageMods = [];
        }

        return $this->views->render('pages/home.php', [
            'architecturePanel' => $this->architecturePublication?->panel($locale->tag) ?? '',
            'locale' => $locale->tag,
            'homepageMods' => $homepageMods,
            'url' => fn (string $target = ''): string => $this->urls->localized($locale, $target),
            't' => fn (string $source): string => $this->localizer->literal($pack, $source),
            'escape' => static fn (mixed $value): string => Escaper::html(is_scalar($value) ? (string) $value : ''),
            'json' => static fn (mixed $value): string => Escaper::jsonForHtml($value),
            'api' => [
                'base' => '/wp-json/uaix/v1',
                'catalog' => '/wp-json/uaix/v1/catalog',
                'discovery' => '/wp-json/uaix/v1/discovery',
                'validator' => '/wp-json/uaix/v1/validate',
                'mock_exchange' => '/wp-json/uaix/v1/mock-exchange',
            ],
            'build' => [
                'version' => $this->siteString('version'),
                'standard' => $this->siteString('standard', 'UAI-1'),
                'attribution' => $this->siteString('attribution'),
            ],
        ]);
    }

    private function renderNewsIndex(LocalizedContent $archive, Locale $locale): string
    {
        $posts = [];
        foreach ($this->content->news() as $post) {
            $posts[] = [
                'record' => $post,
                'content' => $this->expandToolViews($this->localizer->localize($post, $locale), $locale),
                'published' => $this->newsDate($post->publishedAt),
            ];
        }
        $pack = $this->localizer->pack($locale);

        return $this->views->render('pages/news-index.php', [
            'archive' => $archive,
            'posts' => $posts,
            'url' => fn (string $target = ''): string => $this->urls->localized($locale, $target),
            't' => fn (string $source): string => $this->localizer->literal($pack, $source),
            'escape' => static fn (mixed $value): string => Escaper::html(
                is_scalar($value) ? (string) $value : ''
            ),
        ]);
    }

    private function renderNewsSingle(
        LocalizedContent $content,
        ContentRecord $record,
        Locale $locale
    ): string {
        $pack = $this->localizer->pack($locale);

        return $this->views->render('pages/news-single.php', [
            'content' => $content,
            'record' => $record,
            'published' => $this->newsDate($record->publishedAt),
            'modified' => $this->newsDate($record->sourceModifiedAt),
            'releaseTrail' => $this->releaseTrail($record, $locale),
            'relatedRecords' => $this->relatedPublicRecords($record, $locale),
            'url' => fn (string $target = ''): string => $this->urls->localized($locale, $target),
            't' => fn (string $source): string => $this->localizer->literal($pack, $source),
            'escape' => static fn (mixed $value): string => Escaper::html(
                is_scalar($value) ? (string) $value : ''
            ),
        ]);
    }

    /**
     * @return list<array{
     *     relation: string,
     *     record: ContentRecord,
     *     content: LocalizedContent,
     *     published: array{datetime: string, label: string}
     * }>
     */
    private function releaseTrail(ContentRecord $current, Locale $locale): array
    {
        $news = $this->content->news();
        $currentIndex = null;
        foreach ($news as $index => $record) {
            if ($record->id === $current->id) {
                $currentIndex = $index;
                break;
            }
        }
        if ($currentIndex === null) {
            return [];
        }

        $trail = [];
        $neighbors = [
            'Newer release record' => $currentIndex - 1,
            'Earlier release record' => $currentIndex + 1,
        ];
        foreach ($neighbors as $relation => $index) {
            if (!isset($news[$index])) {
                continue;
            }
            $record = $news[$index];
            $trail[] = [
                'relation' => $relation,
                'record' => $record,
                'content' => $this->expandToolViews($this->localizer->localize($record, $locale), $locale),
                'published' => $this->newsDate($record->publishedAt),
            ];
        }

        return $trail;
    }

    /**
     * @return list<array{
     *     record: ContentRecord,
     *     content: LocalizedContent
     * }>
     */
    private function relatedPublicRecords(ContentRecord $current, Locale $locale): array
    {
        if (preg_match_all('/\bhref\s*=\s*(["\'])(?<href>.*?)\1/i', $current->html, $matches) === false) {
            return [];
        }

        $related = [];
        $seen = [];
        foreach ($matches['href'] as $href) {
            if (!str_starts_with($href, '/')) {
                continue;
            }
            $path = parse_url(html_entity_decode($href, ENT_QUOTES | ENT_HTML5, 'UTF-8'), PHP_URL_PATH);
            if (!is_string($path)) {
                continue;
            }
            $path = $this->withoutLocalePrefix(trim($path, '/'));
            if ($path === '' || str_starts_with($path, 'wp-json/')) {
                continue;
            }
            $record = $this->content->find($path) ?? $this->content->findByAlias($path);
            if ($record === null || $record->type !== 'page' || isset($seen[$record->id])) {
                continue;
            }
            $seen[$record->id] = true;
            $related[] = [
                'record' => $record,
                'content' => $this->expandToolViews($this->localizer->localize($record, $locale), $locale),
            ];
            if (count($related) === 6) {
                break;
            }
        }

        return $related;
    }

    private function withoutLocalePrefix(string $path): string
    {
        $lowerPath = strtolower($path);
        foreach ($this->locales->all() as $locale) {
            if ($lowerPath === $locale->urlTag) {
                return '';
            }
            $prefix = $locale->urlTag . '/';
            if (str_starts_with($lowerPath, $prefix)) {
                return substr($path, strlen($prefix));
            }
        }

        return $path;
    }

    /** @return array{datetime: string, label: string} */
    private function newsDate(string $value): array
    {
        $label = preg_match('/\A\d{4}-\d{2}-\d{2}/D', $value) === 1 ? substr($value, 0, 10) : $value;

        return ['datetime' => $value, 'label' => $label];
    }

    private function notFound(Request $request, Locale $locale): Response
    {
        $pack = $this->localizer->pack($locale);
        $translate = fn (string $source): string => $this->localizer->literal($pack, $source);
        $body = $this->views->render('pages/not-found.php', [
            'locale' => $locale,
            'url' => fn (string $target = ''): string => $this->urls->localized($locale, $target),
            't' => $translate,
            'escape' => static fn (mixed $value): string => Escaper::html(
                is_scalar($value) ? (string) $value : ''
            ),
        ]);
        $description = $translate(
            'The requested UAIX, UAI, or UAI-1 page could not be found. Browse Get Started, Specification, '
                . 'References, News, Press, or the implementation records instead.'
        );
        $logicalPath = trim($request->path(), '/');
        $localePrefix = $locale->urlTag . '/';
        if (strtolower($logicalPath) === $locale->urlTag) {
            $logicalPath = '';
        } elseif (str_starts_with(strtolower($logicalPath), $localePrefix)) {
            $logicalPath = substr($logicalPath, strlen($localePrefix));
        }

        $metadata = $this->seo->forPath(
            $locale,
            $logicalPath,
            $translate('Page not found') . ' | UAIX',
            $description,
            'noindex, nofollow'
        );

        return $this->pageRenderer->response(
            $body,
            $locale,
            $metadata,
            $request->path(),
            status: 404,
            headers: ['Cache-Control' => 'no-store'],
            cspNonce: $this->cspNonce($request)
        );
    }

    private function cspNonce(Request $request): string
    {
        $nonce = $request->attribute('csp_nonce', '');

        return is_string($nonce) ? $nonce : '';
    }

    private function siteString(string $key, string $default = ''): string
    {
        $value = $this->site[$key] ?? null;

        return is_scalar($value) ? (string) $value : $default;
    }

    private function normalizePath(string $path): ?string
    {
        $path = trim($path, '/');
        if (
            str_contains($path, "\0")
            || str_contains($path, '\\')
            || preg_match('~(?:^|/)\.\.?(/|$)~', $path) === 1
        ) {
            return null;
        }

        return $path;
    }
}
