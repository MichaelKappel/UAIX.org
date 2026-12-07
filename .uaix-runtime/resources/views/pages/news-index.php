<?php

declare(strict_types=1);

use Uaix\Domain\Content\ContentRecord;
use Uaix\Domain\Locale\LocalizedContent;

/** @var LocalizedContent $archive */
/**
 * @var list<array{
 *     record: ContentRecord,
 *     content: LocalizedContent,
 *     published: array{datetime: string, label: string}
 * }> $posts
 */
/** @var callable(string): string $url */
/** @var callable(string): string $t */
/** @var callable(mixed): string $escape */
?>
<main id="primary" class="site-content site-content--document">
    <div class="uaix-container">
        <nav class="breadcrumbs" aria-label="<?= $escape($t('Breadcrumb')) ?>">
            <a href="<?= $escape($url('')) ?>">UAIX</a>
        </nav>
    </div>
    <div class="content-grid content-grid--single">
        <div class="site-main">
            <header class="archive-header archive-frame">
                <p class="entry-kicker"><?= $escape($t('Publication Index')) ?></p>
                <h1 class="page-title"><?= $escape($archive->title) ?></h1>
                <?php if ($archive->excerpt !== '') : ?>
                    <p class="page-subtitle"><?= $escape(strip_tags($archive->excerpt)) ?></p>
                <?php endif; ?>
                <p class="entry-meta">
                    <strong><?= $escape((string) count($posts)) ?></strong>
                    <span><?= $escape($t('News and Updates')) ?></span>
                </p>
            </header>

            <?php if ($archive->html !== '') : ?>
                <div class="archive-frame entry-content" data-news-archive-introduction>
                    <?= $archive->html ?>
                </div>
            <?php endif; ?>

            <section aria-labelledby="news-publication-records">
                <header class="archive-frame">
                    <p class="entry-kicker"><?= $escape($t('News and Updates')) ?></p>
                    <h2 id="news-publication-records"><?= $escape($t('Current build records come first')) ?></h2>
                </header>
                <div
                    class="post-list uaix-news-list"
                    role="list"
                    aria-label="<?= $escape($t('News and Updates')) ?>"
                    data-news-count="<?= $escape((string) count($posts)) ?>"
                >
<?php foreach ($posts as $post) : ?>
                    <article
                        id="news-entry-<?= $escape((string) $post['record']->wordpressId) ?>"
                        class="post-card"
                        role="listitem"
                        data-news-entry="<?= $escape($post['record']->path) ?>"
                    >
                        <header class="entry-header">
                            <div class="post-card__badges">
                                <span class="post-card__badge post-card__badge--code">
                                    <?= $escape($post['record']->documentCode) ?>
                                </span>
                            </div>
                            <h3 class="entry-title">
                                <a href="<?= $escape($url($post['record']->path)) ?>">
                                    <?= $escape($post['content']->title) ?>
                                </a>
                            </h3>
                            <p class="entry-meta post-card__meta">
                                <time
                                    datetime="<?= $escape($post['published']['datetime']) ?>"
                                    data-news-published="<?= $escape($post['published']['label']) ?>"
                                ><?= $escape($post['published']['label']) ?></time>
                            </p>
                        </header>
                        <?php if ($post['content']->excerpt !== '') : ?>
                            <div class="entry-content">
                                <p><?= $escape(strip_tags($post['content']->excerpt)) ?></p>
                            </div>
                        <?php endif; ?>
                        <?php if (!$post['content']->reviewed) : ?>
                            <p class="uaix-translation-state" role="status">
                                <?= $escape($post['content']->translationState) ?>
                            </p>
                        <?php endif; ?>
                    </article>
<?php endforeach; ?>
                </div>
            </section>
        </div>
    </div>
</main>
