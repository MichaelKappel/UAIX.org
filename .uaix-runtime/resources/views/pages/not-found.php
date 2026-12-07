<?php

declare(strict_types=1);

use Uaix\Domain\Locale\Locale;

/** @var Locale $locale */
/** @var callable(string): string $url */
/** @var callable(string): string $t */
/** @var callable(mixed): string $escape */
?>
<main id="primary" class="site-content">
    <div class="uaix-container uaix-page-shell">
        <article class="uaix-entry uaix-entry--error">
            <header class="entry-header">
                <p class="uaix-record-code">HTTP 404</p>
                <h1><?= $escape($t('Page not found')) ?></h1>
            </header>
            <div class="entry-content">
                <p><?= $escape($t(
                    'The requested UAIX, UAI, or UAI-1 page could not be found. Browse Get Started, '
                        . 'Specification, References, News, Press, or the implementation records instead.'
                )) ?></p>
                <nav aria-label="<?= $escape($t('Page not found')) ?>">
                    <ul class="resource-links resource-links--stacked">
                        <li><a href="<?= $escape($url('search')) ?>"><?= $escape($t('Search')) ?></a></li>
                        <li><a href="<?= $escape($url('get-started')) ?>"><?= $escape($t('Get Started')) ?></a></li>
                        <li><a href="<?= $escape($url('specification')) ?>"><?= $escape($t('Specification')) ?></a></li>
                        <li><a href="<?= $escape($url('tools')) ?>"><?= $escape($t('Tools')) ?></a></li>
                        <li><a href="<?= $escape($url('sitemap')) ?>"><?= $escape($t('HTML Sitemap')) ?></a></li>
                    </ul>
                </nav>
            </div>
        </article>
    </div>
</main>
