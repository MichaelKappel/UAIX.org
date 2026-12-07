<?php

declare(strict_types=1);

use Uaix\Domain\Content\SearchResult;

/** @var list<SearchResult> $results */
/** @var callable(mixed): string $escape */
/** @var callable(string): string $url */
/** @var callable(string): string $t */
$surfaceLabels = [
    'all' => $t('All records'),
    'core-record' => $t('Core record'),
    'launch-kit' => $t('Launch kit'),
    'trust' => $t('Trust surface'),
    'news' => $t('News'),
];
?>
<main id="primary" class="site-content">
    <div class="uaix-container uaix-page-shell">
        <header class="entry-header"><p class="uaix-record-code">SEARCH-01</p><h1><?= $escape($t('Search UAIX')) ?></h1><p><?= $escape($t('Search spans the public UAIX record, including standards pages, launch tools, trust records, and release updates.')) ?></p></header>
        <form class="uaix-search-workbench" role="search" method="get" action="<?= $escape($url('search')) ?>">
            <label for="uaix-search-query"><?= $escape($t('Search terms')) ?></label>
            <input id="uaix-search-query" type="search" name="s" value="<?= $escape($query) ?>" maxlength="<?= (int) $maximumQueryBytes ?>" required>
            <label for="uaix-search-surface"><?= $escape($t('Surface')) ?></label>
            <select id="uaix-search-surface" name="surface">
<?php foreach ($surfaces as $candidate): ?>
                <option value="<?= $escape($candidate) ?>"<?= $candidate === $surface ? ' selected' : '' ?>><?= $escape($surfaceLabels[$candidate] ?? $candidate) ?></option>
<?php endforeach; ?>
            </select>
            <button type="submit"><?= $escape($t('Search')) ?></button>
        </form>
<?php if ($tooLong): ?>
        <p class="uaix-alert uaix-alert--error" role="alert"><?= $escape(sprintf($t('The query exceeds the %1$s-byte limit.'), (string) $maximumQueryBytes)) ?></p>
<?php elseif ($query !== ''): ?>
        <p class="uaix-search-count" role="status"><?= $escape(sprintf($t('%1$s public records matched "%2$s" across the current UAIX surface.'), (string) count($results), $query)) ?></p>
        <ol class="uaix-search-results">
<?php foreach ($results as $result): ?>
            <li class="uaix-search-result">
                <p class="uaix-record-code"><?= $escape($surfaceLabels[$result->surface] ?? $result->surface) ?> · <?= $escape($t('score')) ?> <?= (int) $result->score ?></p>
                <h2><a href="<?= $escape($url($result->content->source->path)) ?>"><?= $escape($result->content->title) ?></a></h2>
                <p><?= $escape(strip_tags($result->content->excerpt)) ?></p>
            </li>
<?php endforeach; ?>
        </ol>
<?php if ($results === []): ?><p><?= $escape($t('No matching content')) ?></p><?php endif; ?>
<?php endif; ?>
    </div>
</main>
