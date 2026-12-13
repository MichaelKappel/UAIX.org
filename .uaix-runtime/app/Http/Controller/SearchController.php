<?php

declare(strict_types=1);

namespace Uaix\Http\Controller;

use Uaix\Domain\Content\SearchService;
use Uaix\Domain\Locale\LocaleRepository;
use Uaix\Domain\Locale\LocaleContentService;
use Uaix\Domain\Locale\UrlGenerator;
use Uaix\Domain\Seo\SeoService;
use Uaix\Http\Request;
use Uaix\Http\Response;
use Uaix\Infrastructure\View\PageRenderer;
use Uaix\Infrastructure\View\ViewRenderer;
use Uaix\Support\Escaper;

final class SearchController
{
    public function __construct(
        private readonly SearchService $search,
        private readonly LocaleRepository $locales,
        private readonly LocaleContentService $localizer,
        private readonly UrlGenerator $urls,
        private readonly SeoService $seo,
        private readonly ViewRenderer $views,
        private readonly PageRenderer $pageRenderer
    ) {
    }

    /** @param array<string, string> $parameters */
    public function __invoke(Request $request, array $parameters): Response
    {
        $locale = $this->locales->find($parameters['locale'] ?? '') ?? $this->locales->default();
        $query = trim(str_replace('+', ' ', $parameters['term'] ?? $request->query('s', $request->query('q'))));
        $surface = $request->query('surface', 'all');
        $tooLong = strlen($query) > SearchService::MAXIMUM_QUERY_BYTES;
        $results = $tooLong ? [] : $this->search->search($query, $surface, $locale);
        $pack = $this->localizer->pack($locale);
        $translate = fn (string $source): string => $this->localizer->literal($pack, $source);
        $body = $this->views->render('search/results.php', [
            'query' => $query,
            'surface' => in_array($surface, SearchService::SURFACES, true) ? $surface : 'all',
            'surfaces' => SearchService::SURFACES,
            'results' => $results,
            'tooLong' => $tooLong,
            'maximumQueryBytes' => SearchService::MAXIMUM_QUERY_BYTES,
            'locale' => $locale,
            'url' => fn (string $target = ''): string => $this->urls->localized($locale, $target),
            't' => $translate,
            'escape' => static fn (mixed $value): string => Escaper::html(is_scalar($value) ? (string) $value : ''),
        ]);
        $titleTemplate = \Uaix\Support\InteroperabilityFoundation::brand($translate('UAIX Search Results for "%1$s" | Universal Artificial Intelligence Exchange'));
        $descriptionTemplate = $translate(
            'Search UAIX for UAI-1 documents, schemas, registry records, examples, validator guidance, '
                . 'implementation tracks, references, news, and press assets related to %1$s.'
        );
        $metadata = $this->seo->forPath(
            $locale,
            'search',
            $query === '' ? $translate('Search') . ' | UAIX' : sprintf($titleTemplate, $query),
            sprintf($descriptionTemplate, $query === '' ? $translate('public records') : $query),
            'noindex, follow'
        );
        $nonce = $request->attribute('csp_nonce', '');

        return $this->pageRenderer->response(
            $body,
            $locale,
            $metadata,
            $request->path(),
            status: $tooLong ? 400 : 200,
            headers: ['Cache-Control' => 'no-store'],
            cspNonce: is_string($nonce) ? $nonce : ''
        );
    }
}
