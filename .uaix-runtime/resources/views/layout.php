<?php

declare(strict_types=1);

use Uaix\Domain\Locale\Locale;
use Uaix\Domain\Locale\LocalizedContent;
use Uaix\Domain\Seo\SeoMetadata;
use Uaix\Infrastructure\Navigation\NavigationRepository;

/** @var string $body */
/** @var LocalizedContent|null $content */
/** @var SeoMetadata $metadata */
/** @var Locale $locale */
/** @var list<Locale> $locales */
/** @var NavigationRepository $navigation */
/** @var callable(string): string $url */
/** @var callable(mixed): string $escape */
/** @var callable(string): string $t */
/** @var array<string, mixed> $site */

$jsonLd = json_encode(
    $metadata->structuredData,
    JSON_UNESCAPED_SLASHES
        | JSON_UNESCAPED_UNICODE
        | JSON_HEX_TAG
        | JSON_HEX_AMP
        | JSON_HEX_APOS
        | JSON_HEX_QUOT
        | JSON_THROW_ON_ERROR
);

$switchPath = trim((string) $requestPath, '/');
$segments = $switchPath === '' ? [] : explode('/', $switchPath);
$localePaths = array_map(static fn (Locale $item): string => $item->urlTag, $locales);
if ($segments !== [] && in_array(strtolower($segments[0]), $localePaths, true)) {
    array_shift($segments);
}
$switchPath = implode('/', $segments);
$currentPath = $switchPath;
$switchSuffix = $switchPath === '' ? '' : $switchPath . '/';
// No-JS language links retain only the existing public setup query vocabulary.
// Keep the raw encoding/order (including repeated keys) so the target parser can reject ambiguity.
// Never copy arbitrary/private note fields into locale links. JS retains the current URL query and hash.
$switchQuery = '';
if (in_array($switchPath, ['tools/ai-memory-setup-url-builder', 'tools/ai-memory-package-wizard'], true)) {
    $rawQuery = (string) ($_SERVER['QUERY_STRING'] ?? '');
    $publicKeys = ['operation','role','project','project-add','project-remove','primary','code','memory','visibility',
        'file-handoff','multi-agent','advanced-persona','persona-safety-overlay','loops'];
    $publicOnly = $rawQuery !== '' && strlen($rawQuery) <= 4096;
    foreach (explode('&', $rawQuery) as $pair) {
        $parts = explode('=', $pair, 2);
        if (count($parts) !== 2 || !in_array(rawurldecode($parts[0]), $publicKeys, true)
            || preg_match('/\A[A-Za-z0-9_.-]*(?:,[A-Za-z0-9_.-]+)*\z/D', rawurldecode($parts[1])) !== 1) {
            $publicOnly = false;
            break;
        }
    }
    if ($publicOnly) { $switchQuery = '?' . $rawQuery; }
}

$containsCurrent = static function (array $item) use (&$containsCurrent, $currentPath): bool {
    $path = is_scalar($item['path'] ?? null) ? (string) $item['path'] : '';
    if (trim($path, '/') === $currentPath) {
        return true;
    }
    $children = isset($item['children']) && is_array($item['children']) ? $item['children'] : [];
    foreach ($children as $child) {
        if (is_array($child) && $containsCurrent($child)) {
            return true;
        }
    }

    return false;
};

$renderItems = static function (
    array $items,
    string $class = ''
) use (
    &$renderItems,
    $containsCurrent,
    $currentPath,
    $url,
    $escape,
    $t
): void {
    echo '<ul' . ($class !== '' ? ' class="' . $escape($class) . '"' : '') . '>';
    foreach ($items as $item) {
        if (!is_array($item)) {
            continue;
        }
        $label = is_scalar($item['label'] ?? null) ? (string) $item['label'] : '';
        $path = is_scalar($item['path'] ?? null) ? (string) $item['path'] : '';
        $children = isset($item['children']) && is_array($item['children']) ? $item['children'] : [];
        $isCurrent = trim($path, '/') === $currentPath;
        $isAncestor = false;
        foreach ($children as $child) {
            if (is_array($child) && $containsCurrent($child)) {
                $isAncestor = true;
                break;
            }
        }
        $itemClasses = ['menu-item'];
        if ($children !== []) {
            $itemClasses[] = 'menu-item-has-children';
        }
        if ($isCurrent) {
            $itemClasses[] = 'current-menu-item';
        } elseif ($isAncestor) {
            $itemClasses[] = 'current-menu-ancestor';
        }
        echo '<li class="' . implode(' ', $itemClasses) . '">';
        echo '<a href="' . $escape($url($path)) . '"'
            . ($isCurrent ? ' aria-current="page"' : '') . '>' . $escape($t($label)) . '</a>';
        if ($children !== []) {
            $renderItems($children, 'sub-menu');
        }
        echo '</li>';
    }
    echo '</ul>';
};
?><!doctype html>
<html lang="<?= $escape($locale->tag) ?>" dir="<?= $locale->rightToLeft ? 'rtl' : 'ltr' ?>">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title><?= $escape($metadata->title) ?></title>
    <meta name="description" content="<?= $escape($metadata->description) ?>">
    <meta name="robots" content="<?= $escape($metadata->robots) ?>">
    <link rel="canonical" href="<?= $escape($metadata->canonical) ?>">
<?php foreach ($metadata->alternates as $language => $href): ?>
    <link rel="alternate" hreflang="<?= $escape($language) ?>" href="<?= $escape($href) ?>">
<?php endforeach; ?>
    <meta property="og:locale" content="<?= $escape($metadata->openGraphLocale) ?>">
<?php foreach ($metadata->openGraphLocaleAlternates as $openGraphLocale): ?>
    <meta property="og:locale:alternate" content="<?= $escape($openGraphLocale) ?>">
<?php endforeach; ?>
    <meta property="og:type" content="<?= $escape($metadata->openGraphType) ?>">
    <meta property="og:site_name" content="<?= $escape($metadata->siteName) ?>">
    <meta property="og:title" content="<?= $escape($metadata->title) ?>">
    <meta property="og:description" content="<?= $escape($metadata->description) ?>">
    <meta property="og:url" content="<?= $escape($metadata->canonical) ?>">
    <meta property="og:image" content="<?= $escape($metadata->socialImage) ?>">
    <meta property="og:image:width" content="<?= $escape((string) $metadata->socialImageWidth) ?>">
    <meta property="og:image:height" content="<?= $escape((string) $metadata->socialImageHeight) ?>">
    <meta property="og:image:type" content="<?= $escape($metadata->socialImageType) ?>">
    <meta property="og:image:alt" content="<?= $escape($metadata->socialImageAlt) ?>">
<?php if ($metadata->articlePublishedTime !== null): ?>
    <meta property="article:published_time" content="<?= $escape($metadata->articlePublishedTime) ?>">
<?php endif; ?>
<?php if ($metadata->articleModifiedTime !== null): ?>
    <meta property="article:modified_time" content="<?= $escape($metadata->articleModifiedTime) ?>">
<?php endif; ?>
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="<?= $escape($metadata->title) ?>">
    <meta name="twitter:description" content="<?= $escape($metadata->description) ?>">
    <meta name="twitter:image" content="<?= $escape($metadata->socialImage) ?>">
    <meta name="twitter:image:alt" content="<?= $escape($metadata->socialImageAlt) ?>">
    <meta name="keywords" content="<?= $escape($metadata->keywords) ?>">
    <link rel="icon" href="/assets/press/favicon-32.png" sizes="32x32" type="image/png">
    <link rel="apple-touch-icon" href="/assets/press/apple-touch-icon.png">
    <link rel="stylesheet" href="/assets/css/site.css?v=<?= $escape((string) ($site['site_style_version'] ?? '')) ?>">
    <link rel="alternate" type="application/json" href="/wp-json/uaix/v1/discovery" title="UAIX discovery">
    <script type="application/ld+json" nonce="<?= $escape($cspNonce ?? '') ?>"><?= $jsonLd ?></script>
</head>
<body class="uaix-native <?= $content !== null ? 'content-' . $escape($content->source->type) : 'content-system' ?>">
<a class="skip-link screen-reader-text" href="#primary" tabindex="0"><?= $escape($t('Skip to content')) ?></a>
<header class="site-header">
    <div class="site-header__utility">
        <div class="uaix-container site-header__utility-inner">
            <div class="site-header__utility-copy">
                <span class="site-header__utility-line site-header__utility-line--primary"><?= $escape($t('UAI-1 is the current public message standard for structured AI-to-AI communication.')) ?></span>
            </div>
            <div class="site-header__utility-tools">
                <div class="site-header__search">
                    <form class="search-form" role="search" method="get" action="<?= $escape($url('search')) ?>" data-search-base="<?= $escape($url('search')) ?>">
                        <label><span class="screen-reader-text"><?= $escape($t('Search for:')) ?></span><input class="search-field" type="search" name="s" placeholder="<?= $escape($t('Search UAIX')) ?>"></label>
                        <button class="search-submit" type="submit"><?= $escape($t('Search')) ?></button>
                    </form>
                </div>
                <div class="site-header__locale-switcher uaix-locale-switcher">
                    <div class="uaixlr-switcher-form">
                        <label for="uaix-locale-switcher" class="screen-reader-text"><?= $escape($t('Change page language')) ?></label>
                        <select id="uaix-locale-switcher" data-locale-switcher>
<?php foreach ($locales as $availableLocale): ?>
                            <option value="<?= $escape($url('/' . $availableLocale->urlTag . '/' . $switchSuffix)) ?>"<?= $availableLocale->tag === $locale->tag ? ' selected' : '' ?>><?= $escape($availableLocale->nativeName) ?></option>
<?php endforeach; ?>
                        </select>
                    </div>
                    <noscript>
<?php foreach ($locales as $availableLocale): ?>
                        <a href="/<?= $escape($availableLocale->urlTag) ?>/<?= $escape($switchSuffix . $switchQuery) ?>"><?= $escape($availableLocale->nativeName) ?></a>
<?php endforeach; ?>
                    </noscript>
                </div>
                <nav class="utility-nav" aria-label="<?= $escape($t('Utility menu')) ?>"><?php $renderItems($navigation->group('utility'), 'utility-nav__list'); ?></nav>
            </div>
        </div>
    </div>
    <div class="site-header__main-sentinel" aria-hidden="true"></div>
    <div class="site-header__main">
        <div class="uaix-container site-header__main-inner">
            <div class="site-branding">
                <a class="site-branding__home" href="<?= $escape($url('/')) ?>" rel="home">
                    <span class="site-branding__mark site-branding__mark--image"><img class="site-branding__mark-image" src="/assets/press/transparent/uaix-shield-thumbnail-192.png" width="192" height="192" alt="<?= $escape($t('UAIX shield mark')) ?>" decoding="async"></span>
                    <span class="site-branding__copy">
                        <span class="site-branding__record"><?= $escape($t('Public interoperability charter')) ?></span>
                        <span class="site-branding__textual"><span class="site-branding__eyebrow">UAIX</span><span class="site-branding__title"><?= $escape(\Uaix\Support\InteroperabilityFoundation::name(is_string($locale) ? $locale : $locale->tag)) ?></span><span class="site-branding__subline"><?= $escape($t('Public standards publication')) ?></span></span>
                    </span>
                </a>
            </div>
            <div class="site-header__navigation">
                <a class="site-header__current-pill" href="<?= $escape($url('governance/changelog')) ?>"><span><?= $escape($t('Current')) ?></span><strong><?= $escape((string) ($site['standard'] ?? 'UAI-1')) ?></strong></a>
                <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="primary-menu" data-open-label="<?= $escape($t('Menu')) ?>" data-close-label="<?= $escape($t('Close menu')) ?>"><?= $escape($t('Menu')) ?></button>
                <nav id="site-navigation" class="primary-nav" aria-label="<?= $escape($t('Primary menu')) ?>"><?php $renderItems($navigation->group('primary'), 'menu'); ?></nav>
            </div>
        </div>
    </div>
    <div class="site-header__record-strip">
        <div class="uaix-container">
            <ul class="site-header__records">
                <li><span><?= $escape($t('Current version')) ?></span><strong><?= $escape((string) ($site['standard'] ?? 'UAI-1')) ?></strong></li>
                <li><span><?= $escape($t('Plain-English definition')) ?></span><strong><?= $escape($t('Open message format for auditable AI-to-AI exchange')) ?></strong></li>
                <li><span><?= $escape($t('Current attribution')) ?></span><strong><?= $escape((string) ($site['attribution'] ?? '')) ?></strong></li>
                <li><span><?= $escape($t('Start here')) ?></span><strong><?= $escape($t('Get Started, Project Handoff, UAI-1, validator, roadmap, and changelog')) ?></strong></li>
            </ul>
        </div>
    </div>
</header>
<?= $body ?>
<footer class="site-footer">
    <div class="uaix-container site-footer__inner">
        <div class="site-footer__intro">
            <p class="site-footer__eyebrow"><?= $escape($t('Public standards site')) ?></p>
            <p class="site-footer__brand">UAIX</p>
            <p class="site-footer__summary"><?= $escape($t('UAIX publishes the UAI-1 message standard, supporting schemas, examples, validator guidance, an API reference, a reusable conformance pack, implementation tracks, governance notes, a public roadmap, and a public changelog.')) ?></p>
            <div class="site-footer__support">
                <h2><?= $escape((['en-US' => 'UAIX Support', 'es-ES' => 'Soporte de UAIX', 'fr-FR' => 'Assistance UAIX', 'zh-CN' => 'UAIX 支持'])[$locale->tag] ?? 'UAIX Support') ?></h2>
                <p><a href="mailto:Support@UAIX.org">Support@UAIX.org</a><br><a href="tel:+17082302304">(708) 230-2304</a></p>
                <p><a href="<?= $escape($url('about/contact-and-review')) ?>"><?= $escape((['en-US' => 'Contact and Review', 'es-ES' => 'Contacto y revisión', 'fr-FR' => 'Contact et révision', 'zh-CN' => '联系与审查'])[$locale->tag] ?? 'Contact and Review') ?></a></p>
            </div>
        </div>
        <div class="site-footer__columns">
            <div class="site-footer__column"><h2><?= $escape($t('Core Record')) ?></h2><?php $renderItems(array_slice($navigation->group('primary'), 0, 8)); ?></div>
            <div class="site-footer__column"><h2><?= $escape($t('Governance and About')) ?></h2><?php $renderItems($navigation->group('footer')); ?><p><a href="<?= $escape($url('governance/source-and-contributions')) ?>"><?= $escape((['en-US' => 'Source and Contributions', 'fr-FR' => 'Code source et contributions', 'es-ES' => 'Código fuente y contribuciones', 'zh-CN' => '源代码与贡献'])[$locale->tag] ?? 'Source and Contributions') ?></a></p></div>
            <div class="site-footer__column">
                <h2><?= $escape($t('Public interfaces')) ?></h2>
                <ul>
                    <li><a href="/wp-json/uaix/v1/discovery">Discovery</a></li>
                    <li><a href="/wp-json/uaix/v1/openapi.json">OpenAPI</a></li>
                    <li>
                        <a href="<?= $escape($url('sitemap')) ?>"<?= in_array(
                            $currentPath,
                            ['sitemap', 'sitemap.html'],
                            true
                        ) ? ' aria-current="page"' : '' ?>><?= $escape($t('Sitemap')) ?></a>
                    </li>
                </ul>
            </div>
        </div>
    </div>
    <div class="site-footer__meta"><div class="uaix-container site-footer__meta-inner"><p><?= $escape($t('UAIX is the public standards and publication site for UAI and the current UAI-1 release.')) ?></p><p><?= $escape($t('Native PHP publication')) ?> · <span data-uaix-package-version="<?= $escape($site['package_version'] ?? '') ?>"><?= $escape($t('Package version')) ?> <?= $escape(($site['package_version'] ?? '') !== '' ? $site['package_version'] : $t('Unavailable')) ?></span><?php if (($site['base_deployment'] ?? '') !== ''): ?> · <span data-uaix-base-deployment="<?= $escape($site['base_deployment']) ?>"><?= $escape($t('Base deployment')) ?> <?= $escape($site['base_deployment']) ?></span><?php endif; ?> · <a href="/uaix-project-types.html"><?= $escape($t('Project types (English)')) ?></a> · <a href="/docs/project-types/agent-discovery.html" lang="en"><?= $escape($t('Agent discovery (English)')) ?></a> · <a href="/docs/project-types/authoritative-answers.html" lang="en"><?= $escape($t('Authoritative answers (English)')) ?></a></p></div></div>
</footer>
<script src="/assets/js/navigation.js?v=<?= $escape((string) ($site['navigation_asset_version'] ?? '')) ?>" defer></script>
</body>
</html>
