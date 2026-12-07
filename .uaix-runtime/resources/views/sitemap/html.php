<?php

declare(strict_types=1);

/** @var list<array{record: Uaix\Domain\Content\ContentRecord, title: string}> $items */
/** @var callable(string): string $url */
/** @var callable(string): string $t */
?>
<main id="primary" class="site-content">
    <div class="uaix-container uaix-page-shell">
        <header class="entry-header"><p class="uaix-record-code">MAP-01</p><h1><?= htmlspecialchars($t('UAIX sitemap'), ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8') ?></h1><p><?= htmlspecialchars($t('Indexed public publication records for this language route.'), ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8') ?></p></header>
        <ul class="uaix-sitemap-list">
<?php foreach ($items as $item): $record = $item['record']; ?>
            <li><a href="<?= htmlspecialchars($url($record->canonicalPath), ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8') ?>"><?= htmlspecialchars($item['title'], ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8') ?></a><?php if ($record->documentCode !== ''): ?> <span class="uaix-record-code"><?= htmlspecialchars($record->documentCode, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8') ?></span><?php endif; ?></li>
<?php endforeach; ?>
        </ul>
    </div>
</main>
