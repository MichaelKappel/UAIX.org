<?php

declare(strict_types=1);

use Uaix\Application;
use Uaix\Domain\Api\ApiCatalogService;
use Uaix\Domain\Api\ArchitectureProposalRepository;
use Uaix\Domain\Api\HashIdGenerator;
use Uaix\Domain\Api\JsonArtifactRepository;
use Uaix\Domain\Api\JsonRequestParser;
use Uaix\Domain\Api\MockExchangeService;
use Uaix\Domain\Api\SystemClock;
use Uaix\Domain\Api\ValidationService;
use Uaix\Domain\Content\SearchService;
use Uaix\Domain\Locale\Locale;
use Uaix\Domain\Locale\LocaleContentService;
use Uaix\Domain\Locale\LocaleRepository;
use Uaix\Domain\Locale\UrlGenerator;
use Uaix\Domain\Seo\SeoService;
use Uaix\Http\Controller\ApiController;
use Uaix\Http\Controller\PageController;
use Uaix\Http\Controller\SearchController;
use Uaix\Http\Controller\SitemapController;
use Uaix\Http\Controller\SystemController;
use Uaix\Http\Controller\ToolController;
use Uaix\Http\ClientIpResolver;
use Uaix\Http\Request;
use Uaix\Http\Response;
use Uaix\Http\RateLimit\FileRateLimiter;
use Uaix\Http\Router;
use Uaix\Http\SecurityHeaders;
use Uaix\Infrastructure\Content\JsonContentRepository;
use Uaix\Infrastructure\Content\ArchitecturePublication;
use Uaix\Infrastructure\Content\PublicationContentRepository;
use Uaix\Infrastructure\Content\ShortcodeSurfaceService;
use Uaix\Infrastructure\Navigation\NavigationRepository;
use Uaix\Infrastructure\Tool\ToolViewService;
use Uaix\Infrastructure\View\PageRenderer;
use Uaix\Infrastructure\View\ViewRenderer;
use Uaix\Support\IntegrityBoundRuntime;
use Uaix\Support\Json;

require_once __DIR__ . '/autoload.php';

$config = Json::object(require dirname(__DIR__) . '/config/app.php');
if ($config === null) {
    throw new RuntimeException('Application configuration must return a string-keyed array.');
}
$scalarString = static function (mixed $value, string $default = ''): string {
    return is_scalar($value) ? (string) $value : $default;
};
$boolean = static function (mixed $value, bool $default = false): bool {
    return is_bool($value) ? $value : $default;
};
$integer = static function (mixed $value, int $default): int {
    return is_int($value) ? $value : $default;
};
$configString = static function (string $key, string $default = '') use ($config, $scalarString): string {
    return $scalarString($config[$key] ?? null, $default);
};

$locales = [];
foreach (Json::list($config['locales'] ?? null) ?? [] as $value) {
    $definition = Json::object($value);
    if ($definition === null) {
        throw new RuntimeException('Every configured locale must be a string-keyed array.');
    }
    $locales[] = new Locale(
        tag: $scalarString($definition['tag'] ?? null),
        urlTag: $scalarString($definition['url_tag'] ?? null),
        language: $scalarString($definition['language'] ?? null),
        nativeName: $scalarString($definition['native_name'] ?? null),
        default: $boolean($definition['default'] ?? null),
        rightToLeft: $boolean($definition['right_to_left'] ?? null)
    );
}
$localeRepository = new LocaleRepository($locales);
$defaultLocaleUrlTag = $localeRepository->default()->urlTag;
$contentRuntime = new IntegrityBoundRuntime($configString('content_runtime_directory'));
$contentRepository = new JsonContentRepository($configString('content_file'), $contentRuntime);
$architecturePublication = new ArchitecturePublication(
    $configString('root') . '/data/api/architecture-proposals/publication.json'
);
$hmcContent = new JsonContentRepository($configString('root') . '/content/hmc-1/content.json');
$governanceHistory = new JsonContentRepository($configString('root') . '/content/governance-history/content.json');
$contentRepository = new PublicationContentRepository(
    $contentRepository,
    $architecturePublication,
    [...$hmcContent->all(), ...$governanceHistory->all()]
);
$localizer = new LocaleContentService(
    $configString('locale_directory'),
    $configString('origin'),
    $contentRuntime
);
$urls = new UrlGenerator($localeRepository);
$seo = new SeoService($configString('origin'), $localeRepository, $localizer);
$navigation = new NavigationRepository($configString('navigation_file'));
$views = new ViewRenderer($configString('view_directory'));
$pageRenderer = new PageRenderer($views, $localeRepository, $urls, $localizer, $navigation, $config);
$searchService = new SearchService($contentRepository, $localizer);
$toolService = new ToolViewService(
    $configString('api_data_directory'),
    $configString('root') . '/data/wizard',
    $configString('origin'),
    array_map(static fn (Locale $locale): string => $locale->urlTag, $localeRepository->all())
);
$shortcodeSurfaces = new ShortcodeSurfaceService(
    $configString('root') . '/data/api/prebuilt',
    $configString('root') . '/data/wizard',
    $configString('root') . '/data/surfaces'
);

$pageController = new PageController(
    $contentRepository,
    $localeRepository,
    $localizer,
    $urls,
    $seo,
    $toolService,
    $shortcodeSurfaces,
    $views,
    $pageRenderer,
    $config,
    $architecturePublication
);
$searchController = new SearchController(
    $searchService,
    $localeRepository,
    $localizer,
    $urls,
    $seo,
    $views,
    $pageRenderer
);
$sitemapController = new SitemapController(
    $contentRepository,
    $localeRepository,
    $localizer,
    $urls,
    $seo,
    $views,
    $pageRenderer,
    $configString('origin')
);
$systemController = new SystemController($config, $contentRuntime, $contentRepository);
$toolController = new ToolController($toolService);

$artifactRepository = new JsonArtifactRepository($configString('api_data_directory'));
$architectureProposals = new ArchitectureProposalRepository(
    $configString('api_data_directory') . '/architecture-proposals'
);
$clock = new SystemClock();
$ids = new HashIdGenerator();
$validator = new ValidationService($artifactRepository, $clock, $ids);
$catalog = new ApiCatalogService($artifactRepository, $clock, $architectureProposals);
$mockExchange = new MockExchangeService($artifactRepository, $validator, $clock, $ids);
$apiController = new ApiController(
    $catalog,
    $validator,
    $mockExchange,
    new JsonRequestParser(),
    $clock,
    $ids,
    $architectureProposals
);
$trustedProxies = [];
foreach (Json::list($config['trusted_proxies'] ?? null) ?? [] as $proxy) {
    if (is_string($proxy)) {
        $trustedProxies[] = $proxy;
    }
}
$clientIps = new ClientIpResolver($trustedProxies);
$apiRateLimiter = new FileRateLimiter($configString('api_rate_limit_file'), $clock);
$apiRateLimit = $integer($config['api_rate_limit'] ?? null, 120);
$apiRateWindow = $integer($config['api_rate_window_seconds'] ?? null, 300);
$apiHandler = static function (
    Request $request,
    array $parameters
) use (
    $apiController,
    $apiRateLimiter,
    $clientIps,
    $apiRateLimit,
    $apiRateWindow
): Response {
    $routeParameters = [];
    foreach ($parameters as $name => $value) {
        if (is_string($name) && is_string($value)) {
            $routeParameters[$name] = $value;
        }
    }
    if ($request->method() !== 'POST') {
        return $apiController->handle($request, $routeParameters);
    }
    try {
        $decision = $apiRateLimiter->consume(
            $clientIps->resolve($request) . '|public-api-post',
            $apiRateLimit,
            $apiRateWindow
        );
    } catch (Throwable) {
        return Response::problem(
            503,
            'API protection unavailable',
            'The bounded public write surface is temporarily unavailable '
                . 'because its shared rate-limit state cannot be secured.',
            'https://uaix.org/problems/rate-limit-state-unavailable',
            headers: ['Cache-Control' => 'no-store', 'Retry-After' => '30', 'Access-Control-Allow-Origin' => '*']
        );
    }
    $headers = [
        'X-RateLimit-Limit' => (string) $decision->limit,
        'X-RateLimit-Remaining' => (string) $decision->remaining,
        'X-RateLimit-Reset' => (string) $decision->resetAt,
    ];
    if (!$decision->allowed) {
        return Response::problem(
            429,
            'Too Many Requests',
            'The public UAIX POST budget has been exhausted for this client. Retry after the current window.',
            'https://uaix.org/problems/rate-limit-exceeded',
            extensions: ['retry_after' => $decision->retryAfter],
            headers: [
                ...$headers,
                'Retry-After' => (string) $decision->retryAfter,
                'Cache-Control' => 'no-store',
                'Access-Control-Allow-Origin' => '*',
            ]
        );
    }

    return $apiController->handle($request, $routeParameters)->withHeaders($headers);
};

$router = new Router();
$retired = static fn (): Response => $systemController->retired();
$router->add(['GET'], '/healthz', static fn (): Response => $systemController->health(), name: 'system.health');
$router->add(['GET'], '/readyz', static fn (): Response => $systemController->readiness(), name: 'system.readiness');
$router->add(['GET'], '/robots.txt', static fn (): Response => $systemController->robots(), name: 'seo.robots');
$router->add(
    ['GET'],
    '/sitemap.html',
    static fn (Request $request): Response => $sitemapController->localeHtml(
        $request,
        ['locale' => $defaultLocaleUrlTag]
    ),
    name: 'seo.html-sitemap-alias'
);
$router->add(
    ['GET', 'HEAD'],
    '/{name}.json/',
    static fn (Request $request, array $parameters): Response => $systemController->rootJsonArtifact($parameters),
    ['name' => '[a-z0-9][a-z0-9-]*'],
    'artifacts.root-json-slash'
);
$router->add(['GET'], '/sitemap.xml', static fn (): Response => $sitemapController->index(), name: 'seo.sitemap-index');
$router->add(
    ['GET'],
    '/wp-sitemap.xml',
    static fn (): Response => $sitemapController->index(),
    name: 'seo.wp-sitemap-index'
);
$router->add(
    ['GET'],
    '/.well-known/{name}.json',
    static fn (Request $request, array $parameters): Response =>
        $systemController->discoveryFile($request, $parameters),
    ['name' => 'ai-agent|uai|uaix'],
    'discovery.well-known'
);
$router->add(['GET'], '/wp-json/', static fn (): Response => $systemController->wpJsonIndex(), name: 'api.index');
$router->add(
    ['GET'],
    '/wp-json',
    static fn (): Response => Response::redirect('/wp-json/', 301),
    name: 'api.index-redirect'
);

// These former bridge/admin endpoints share an API prefix, so they must be
// retired before the native API controller's namespace catch-all is registered.
foreach (
    [
    '/wp-json/uaix/v1/track',
    '/wp-json/uai/v1/track',
    '/wp-json/uaix/v1/bridge-health',
    '/wp-json/uai/v1/bridge-health',
    ] as $path
) {
    $router->add(
        ['GET', 'POST', 'PUT', 'PATCH', 'DELETE'],
        $path,
        $retired,
        name: 'retired.' . md5($path)
    );
}
foreach (
    [
    '/wp-json/uaix/v1/proxy/{path*}',
    '/wp-json/uai/v1/proxy/{path*}',
    ] as $path
) {
    $router->add(
        ['GET', 'POST', 'PUT', 'PATCH', 'DELETE'],
        $path,
        $retired,
        ['path' => '.*'],
        'retired.' . md5($path)
    );
}

foreach (['uaix', 'uai'] as $namespace) {
    $router->add(
        ['GET', 'HEAD', 'OPTIONS'],
        '/wp-json/' . $namespace . '/v1/ai-memory-package-wizard/client',
        static fn (Request $request): Response => $toolController->wizardClientPayload($request),
        name: 'tools.wizard-client-payload.' . $namespace
    );
    $router->add(
        ['GET', 'HEAD', 'OPTIONS'],
        '/wp-json/' . $namespace . '/v1/ai-memory-package-wizard/bundles/{bundle}',
        static fn (Request $request, array $parameters): Response =>
            $toolController->wizardBundlePayload($request, $parameters),
        ['bundle' => '[a-z0-9][a-z0-9-]*'],
        'tools.wizard-bundle-payload.' . $namespace
    );
    $router->add(
        ['GET', 'HEAD', 'OPTIONS'],
        '/wp-json/' . $namespace . '/v1/ai-memory-package-wizard',
        static fn (Request $request): Response => $toolController->wizardPayload($request),
        name: 'tools.wizard-payload.' . $namespace
    );
}

foreach ($apiController->routeDefinitions() as $definition) {
    $router->add(
        $definition['methods'],
        $definition['path'],
        $apiHandler,
        $definition['constraints'],
        $definition['name']
    );
}

foreach (['/wp-login.php', '/xmlrpc.php', '/wp-cron.php', '/wp-comments-post.php'] as $path) {
    $router->add(['GET', 'POST'], $path, $retired, name: 'retired.' . trim(str_replace('.', '-', $path), '/'));
}
$router->add(['GET', 'POST'], '/wp-admin/', $retired, name: 'retired.wp-admin');
$router->add(['GET', 'POST'], '/wp-admin/{path*}', $retired, ['path' => '.*'], 'retired.wp-admin-path');
$router->add(['GET', 'POST'], '/wp-includes/{path*}', $retired, ['path' => '.*'], 'retired.wp-includes');
foreach (
    [
    '/wp-json/wp/v2/',
    '/wp-json/uai1/v1/import',
    '/wp-json/uai1/v1/validate',
    ] as $path
) {
    $router->add(
        ['GET', 'POST', 'PUT', 'PATCH', 'DELETE'],
        $path,
        $retired,
        name: 'retired.' . md5($path)
    );
}
foreach (
    [
    '/wp-json/wp/v2/{path*}',
    '/wp-json/uai1/v1/export/{path*}',
    ] as $path
) {
    $router->add(
        ['GET', 'POST', 'PUT', 'PATCH', 'DELETE'],
        $path,
        $retired,
        ['path' => '.*'],
        'retired.' . md5($path)
    );
}

$supportedLocalePattern = $localeRepository->routePattern();
$router->add(
    ['GET'],
    '/{locale}/sitemap.xml',
    static fn (Request $request, array $parameters): Response => $sitemapController->localeXml($request, $parameters),
    ['locale' => $supportedLocalePattern],
    'seo.locale-xml'
);
$router->add(
    ['GET'],
    '/{locale}/sitemap/',
    static fn (Request $request, array $parameters): Response => $sitemapController->localeHtml($request, $parameters),
    ['locale' => $supportedLocalePattern],
    'seo.locale-html'
);
$router->add(
    ['GET'],
    '/{locale}/sitemap.html',
    static fn (Request $request, array $parameters): Response => $sitemapController->localeHtml($request, $parameters),
    ['locale' => $supportedLocalePattern],
    'seo.locale-html-alias'
);
$router->add(
    ['GET'],
    '/{locale}/search/',
    static fn (Request $request, array $parameters): Response => $searchController($request, $parameters),
    ['locale' => $supportedLocalePattern],
    'content.search'
);
$router->add(
    ['GET'],
    '/{locale}/search/{term}/',
    static fn (Request $request, array $parameters): Response => $searchController($request, $parameters),
    ['locale' => $supportedLocalePattern, 'term' => '[^/]{1,256}'],
    'content.search-clean'
);
$router->add(
    ['GET'],
    '/search/{term}/',
    static fn (Request $request, array $parameters): Response => $searchController(
        $request,
        ['locale' => $defaultLocaleUrlTag, 'term' => $parameters['term'] ?? '']
    ),
    ['term' => '[^/]{1,256}'],
    'content.search-clean-unprefixed'
);

$compatibilityAliases = Json::list($config['locale_compatibility_aliases'] ?? null) ?? [];
foreach ($compatibilityAliases as $value) {
    $alias = Json::object($value);
    $source = is_string($alias['url_tag'] ?? null) ? $alias['url_tag'] : '';
    $target = is_string($alias['target_url_tag'] ?? null) ? $alias['target_url_tag'] : '';
    if ($source === '' || $localeRepository->find($target) === null) {
        throw new RuntimeException('Locale compatibility aliases must target configured locales.');
    }
    $router->add(
        ['GET'],
        '/' . $source . '/sitemap.xml',
        static fn (): Response => Response::redirect('/' . $target . '/sitemap.xml', 301),
        name: 'compat.' . $source . '-sitemap'
    );
    $router->add(['GET'], '/' . $source . '/sample-page/', $retired, name: 'retired.sample-page-' . $source);
    $router->add(
        ['GET'],
        '/' . $source . '/contact/',
        static fn (): Response => Response::redirect('/' . $target . '/about/contact-and-review/', 301),
        name: 'compat.contact-' . $source
    );
    $router->add(
        ['GET'],
        '/' . $source . '/',
        static fn (): Response => Response::redirect('/' . $target . '/', 301),
        name: 'compat.' . $source . '-home'
    );
    $router->add(
        ['GET'],
        '/' . $source . '/{path*}',
        static fn (Request $request, array $parameters): Response => Response::redirect(
            '/' . $target . '/' . trim($parameters['path'] ?? '', '/') . '/',
            301
        ),
        ['path' => '.*'],
        'compat.' . $source
    );
}

$router->add(
    ['GET'],
    '/{locale}/sample-page/',
    $retired,
    ['locale' => $supportedLocalePattern],
    'retired.sample-page'
);
$router->add(['GET'], '/sample-page/', $retired, name: 'retired.sample-page-unprefixed');
$router->add(
    ['GET'],
    '/{locale}/contact/',
    static fn (Request $request, array $parameters): Response => Response::redirect(
        '/' . $parameters['locale'] . '/about/contact-and-review/',
        301
    ),
    ['locale' => $supportedLocalePattern],
    'compat.contact'
);
$router->add(
    ['GET'],
    '/contact/',
    static fn (): Response => Response::redirect('/' . $defaultLocaleUrlTag . '/about/contact-and-review/', 301),
    name: 'compat.contact-unprefixed'
);
$router->add(
    ['GET'],
    '/AI_Memory/',
    static fn (): Response => Response::redirect('/' . $defaultLocaleUrlTag . '/ai-memory/', 301),
    name: 'compat.ai-memory-case'
);

foreach ($toolService->downloadPaths() as $downloadPath) {
    $router->add(
        ['GET', 'HEAD'],
        $downloadPath,
        static fn (Request $request): Response => $toolController->download($request),
        name: 'tools.download.' . md5($downloadPath)
    );
    $router->add(
        ['GET', 'HEAD'],
        '/{locale}' . $downloadPath,
        static fn (Request $request): Response => $toolController->download($request),
        ['locale' => $supportedLocalePattern],
        'tools.download.localized.' . md5($downloadPath)
    );
}

$legacyAliases = [
    'specification/agents-md-uai-linking-specification' => 'specification/agents-md',
    'guides/agent-file-handoff' => 'specification/agent-file-handoff',
    'implementations/wordpress-publication-track' => 'implementations/wordpress-reference',
    'implementations/dotnet-bridge-track' => 'implementations/dotnet-bridge',
];
foreach ($legacyAliases as $source => $target) {
    $router->add(
        ['GET'],
        '/{locale}/' . $source . '/',
        static fn (Request $request, array $parameters): Response => Response::redirect(
            '/' . $parameters['locale'] . '/' . $target . '/',
            301
        ),
        ['locale' => $supportedLocalePattern],
        'compat.legacy-localized.' . str_replace('/', '-', $source)
    );
    $router->add(
        ['GET'],
        '/' . $source . '/',
        static fn (): Response => Response::redirect('/' . $defaultLocaleUrlTag . '/' . $target . '/', 301),
        name: 'compat.legacy.' . str_replace('/', '-', $source)
    );
}

$router->add(
    ['GET'],
    '/{locale}/',
    static fn (Request $request, array $parameters): Response => $pageController->localized($request, $parameters),
    ['locale' => $supportedLocalePattern],
    'content.locale-home'
);
// The historical charter has a dated record, not an intermediate history index.
$router->add(
    ['GET', 'HEAD'],
    '/{locale}/governance/cognitive-liberty-charter/history/',
    static fn (Request $request, array $parameters): Response => Response::redirect(
        '/' . $parameters['locale'] . '/governance/cognitive-liberty-charter/history/2026-06-15/',
        301
    ),
    ['locale' => $supportedLocalePattern],
    'compat.charter-history'
);
$router->add(
    ['GET'],
    '/{locale}/{path*}',
    static fn (Request $request, array $parameters): Response => $pageController->localized($request, $parameters),
    ['locale' => $supportedLocalePattern, 'path' => '.*'],
    'content.localized'
);
$router->add(
    ['GET'],
    '/',
    static fn (Request $request, array $parameters): Response => $pageController->unprefixed($request, $parameters),
    name: 'content.home-alias'
);
$router->add(
    ['GET'],
    '/{path*}',
    static fn (Request $request, array $parameters): Response => $pageController->unprefixed($request, $parameters),
    ['path' => '.*'],
    'content.unprefixed-alias'
);

return new Application(
    $router,
    new SecurityHeaders(),
    (bool) ($config['debug'] ?? false),
    is_string($config['log_level'] ?? null) ? $config['log_level'] : 'info'
);
