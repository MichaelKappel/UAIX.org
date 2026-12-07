<?php

declare(strict_types=1);

namespace Uaix\Http\Controller;

use Uaix\Domain\Content\ContentRecord;
use Uaix\Domain\Content\ContentRepository;
use Uaix\Domain\Locale\Locale;
use Uaix\Domain\Locale\LocaleContentService;
use Uaix\Domain\Locale\LocaleRepository;
use Uaix\Domain\Locale\UrlGenerator;
use Uaix\Domain\Seo\SeoService;
use Uaix\Http\Request;
use Uaix\Http\Response;
use Uaix\Infrastructure\View\PageRenderer;
use Uaix\Infrastructure\View\ViewRenderer;
use Uaix\Support\Escaper;

final class SitemapController
{
    public function __construct(
        private readonly ContentRepository $content,
        private readonly LocaleRepository $locales,
        private readonly LocaleContentService $localizer,
        private readonly UrlGenerator $urls,
        private readonly SeoService $seo,
        private readonly ViewRenderer $views,
        private readonly PageRenderer $pageRenderer,
        private readonly string $origin
    ) {
    }

    public function index(): Response
    {
        $items = [];
        foreach ($this->locales->all() as $locale) {
            $items[] = sprintf(
                "\t<sitemap><loc>%s/%s/sitemap.xml</loc></sitemap>",
                Escaper::html($this->origin),
                Escaper::html($locale->urlTag)
            );
        }
        $items[] = sprintf("<sitemap><loc>%s/sitemap-project-tools.xml</loc></sitemap>", Escaper::html($this->origin));
        $xml = "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n"
            . "<sitemapindex xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n"
            . implode("\n", $items)
            . "\n</sitemapindex>\n";

        return new Response($xml, 200, [
            'Content-Type' => 'application/xml; charset=UTF-8',
            'Cache-Control' => 'public, max-age=3600, stale-while-revalidate=86400',
        ]);
    }

    /** @param array<string, string> $parameters */
    public function localeXml(Request $request, array $parameters): Response
    {
        $locale = $this->locales->find($parameters['locale'] ?? '');
        if ($locale === null) {
            return Response::problem(404, 'Not Found', 'The requested locale sitemap is not supported.');
        }
        $items = [];
        foreach ($this->content->all() as $record) {
            if (!$record->sitemap || !$this->localizer->isReviewedPublication($record, $locale) || $record->canonicalPath !== $record->path) {
                continue;
            }
            $items[] = $this->urlXml($record, $locale);
        }
        $xml = "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n"
            . "<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\" "
            . "xmlns:xhtml=\"http://www.w3.org/1999/xhtml\">\n"
            . implode("\n", $items)
            . "\n</urlset>\n";

        return new Response($xml, 200, [
            'Content-Type' => 'application/xml; charset=UTF-8',
            'Cache-Control' => 'public, max-age=3600, stale-while-revalidate=86400',
            'Content-Language' => $locale->tag,
        ]);
    }

    /** @param array<string, string> $parameters */
    public function localeHtml(Request $request, array $parameters): Response
    {
        $locale = $this->locales->find($parameters['locale'] ?? '');
        if ($locale === null) {
            return Response::problem(404, 'Not Found', 'The requested locale sitemap is not supported.');
        }
        $records = array_values(array_filter(
            $this->content->all(),
            static fn (ContentRecord $record): bool => $record->sitemap
        ));
        // The HTML sitemap deliberately localizes the complete publication.
        // Use the verified canonical bulk map rather than 210 shard reads.
        $this->localizer->prepareBulk($locale);
        $items = array_map(
            fn (ContentRecord $record): array => [
                'record' => $record,
                'title' => $this->localizer->localize($record, $locale)->title,
            ],
            $records
        );
        $pack = $this->localizer->pack($locale);
        $translate = fn (string $source): string => $this->localizer->literal($pack, $source);
        $body = $this->views->render('sitemap/html.php', [
            'items' => $items,
            'locale' => $locale,
            'url' => fn (string $target = ''): string => $this->urls->localized($locale, $target),
            't' => $translate,
        ]);
        $metadata = $this->seo->forPath(
            $locale,
            'sitemap',
            $translate('Sitemap') . ' | UAIX',
            $translate('Browse every indexed page in the UAIX public standards publication.')
        );
        $nonce = $request->attribute('csp_nonce', '');

        return $this->pageRenderer->response(
            $body,
            $locale,
            $metadata,
            $request->path(),
            cspNonce: is_string($nonce) ? $nonce : ''
        );
    }

    private function urlXml(ContentRecord $record, Locale $current): string
    {
        $path = $record->path;
        $location = $this->origin . $this->urls->localized($current, $path);
        $alternates = [];
        foreach ($this->locales->all() as $locale) {
            if (!$this->localizer->isReviewedPublication($record, $locale)) { continue; }
            $alternates[] = sprintf(
                '<xhtml:link rel="alternate" hreflang="%s" href="%s" />',
                Escaper::attribute($locale->tag),
                Escaper::attribute($this->origin . $this->urls->localized($locale, $path))
            );
        }
        $alternates[] = sprintf(
            '<xhtml:link rel="alternate" hreflang="x-default" href="%s" />',
            Escaper::attribute($this->origin . $this->urls->localized($this->locales->default(), $path))
        );
        $lastModified = $record->sourceModifiedAt !== ''
            ? "\n\t\t<lastmod>" . Escaper::html(substr($record->sourceModifiedAt, 0, 10)) . '</lastmod>'
            : '';

        return "\t<url>\n\t\t<loc>" . Escaper::html($location) . '</loc>'
            . $lastModified . "\n" . implode("\n", $alternates) . "\n\t</url>";
    }
}
