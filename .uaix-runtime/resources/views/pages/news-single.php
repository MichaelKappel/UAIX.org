<?php

declare(strict_types=1);

use Uaix\Domain\Content\ContentRecord;
use Uaix\Domain\Locale\LocalizedContent;

/** @var LocalizedContent $content */
/** @var ContentRecord $record */
/** @var array{datetime: string, label: string} $published */
/** @var array{datetime: string, label: string} $modified */
/**
 * @var list<array{
 *     relation: string,
 *     record: ContentRecord,
 *     content: LocalizedContent,
 *     published: array{datetime: string, label: string}
 * }> $releaseTrail
 */
/** @var list<array{record: ContentRecord, content: LocalizedContent}> $relatedRecords */
/** @var callable(string): string $url */
/** @var callable(string): string $t */
/** @var callable(mixed): string $escape */
?>
<main id="primary" class="site-content site-content--document">
    <div class="uaix-container">
        <nav class="breadcrumbs" aria-label="<?= $escape($t('Breadcrumb')) ?>">
            <a href="<?= $escape($url('')) ?>">UAIX</a>
            <span class="breadcrumbs__separator" aria-hidden="true">/</span>
            <a href="<?= $escape($url('news')) ?>"><?= $escape($t('News')) ?></a>
            <span class="breadcrumbs__separator" aria-hidden="true">/</span>
            <span class="breadcrumbs__current" aria-current="page"><?= $escape($content->title) ?></span>
        </nav>
    </div>
    <div class="content-grid content-grid--single">
        <div class="site-main">
            <article
                class="uaix-entry uaix-entry--post entry-frame entry-frame--document"
                data-document-code="<?= $escape($record->documentCode) ?>"
                data-news-single="<?= $escape($record->path) ?>"
                aria-labelledby="news-entry-title"
            >
                <header class="entry-header">
                    <p class="entry-kicker"><?= $escape($t('Publication record')) ?></p>
                    <p class="uaix-record-code"><?= $escape($record->documentCode) ?></p>
                    <h1 id="news-entry-title" class="entry-title"><?= $escape($content->title) ?></h1>
                    <?php if ($content->excerpt !== '') : ?>
                        <p class="entry-summary"><?= $escape(strip_tags($content->excerpt)) ?></p>
                    <?php endif; ?>
                    <dl class="document-register" aria-label="<?= $escape($t('Publication folio')) ?>">
                        <div class="document-register__row">
                            <dt><?= $escape(trim(sprintf($t('Published %s'), ''))) ?></dt>
                            <dd>
                                <time datetime="<?= $escape($published['datetime']) ?>" data-news-published>
                                    <?= $escape($published['label']) ?>
                                </time>
                            </dd>
                        </div>
                        <div class="document-register__row">
                            <dt><?= $escape(trim(sprintf($t('Updated %1$s'), ''))) ?></dt>
                            <dd>
                                <time datetime="<?= $escape($modified['datetime']) ?>" data-news-modified>
                                    <?= $escape($modified['label']) ?>
                                </time>
                            </dd>
                        </div>
                    </dl>
                    <?php if (!$content->reviewed) : ?>
                        <p class="uaix-translation-state" role="status"><?= $escape($content->translationState) ?></p>
                    <?php endif; ?>
                </header>

                <div class="entry-content" data-news-imported-body>
                    <?= $content->html ?>
                </div>

                <section
                    class="entry-support-panel entry-support-panel--release"
                    aria-labelledby="news-release-context"
                >
                    <div class="entry-support-panel__header">
                        <p class="entry-support-panel__eyebrow"><?= $escape($t('Release context')) ?></p>
                        <h2 id="news-release-context">
                            <?= $escape($t('Read this update as one record inside a wider release trail')) ?>
                        </h2>
                        <p class="entry-support-panel__summary"><?= $escape($t(
                            'This dated post is useful on its own, but launch review depends on the build record, '
                                . 'changed routes, validation links, and public evidence surfaces that travel with it.'
                        )) ?></p>
                    </div>

                    <?php if ($releaseTrail !== []) : ?>
                        <ul class="entry-related-list" aria-label="<?= $escape($t('Release trail support')) ?>">
                            <?php foreach ($releaseTrail as $item) : ?>
                            <li data-release-context-entry="<?= $escape($item['relation']) ?>">
                                <div class="entry-related-list__heading">
                                    <a href="<?= $escape($url($item['record']->path)) ?>">
                                        <?= $escape($item['content']->title) ?>
                                    </a>
                                    <time datetime="<?= $escape($item['published']['datetime']) ?>">
                                        <?= $escape($item['published']['label']) ?>
                                    </time>
                                </div>
                                <p><?= $escape($t($item['relation'])) ?></p>
                            </li>
                            <?php endforeach; ?>
                        </ul>
                    <?php endif; ?>
                </section>

                <?php if ($relatedRecords !== []) : ?>
                    <section class="entry-related-card" aria-labelledby="news-related-records">
                        <p class="entry-kicker"><?= $escape($t('Public records touched')) ?></p>
                        <h2 id="news-related-records">
                            <?= $escape($t('Canonical pages and tools linked from this update')) ?>
                        </h2>
                        <ul class="entry-related-list">
                        <?php foreach ($relatedRecords as $item) : ?>
                            <li data-related-record="<?= $escape($item['record']->path) ?>">
                                <div class="entry-related-list__heading">
                                    <a href="<?= $escape($url($item['record']->path)) ?>">
                                        <?= $escape($item['content']->title) ?>
                                    </a>
                                    <span><?= $escape($item['record']->documentCode) ?></span>
                                </div>
                                <?php if ($item['content']->excerpt !== '') : ?>
                                    <p><?= $escape(strip_tags($item['content']->excerpt)) ?></p>
                                <?php endif; ?>
                            </li>
                        <?php endforeach; ?>
                        </ul>
                    </section>
                <?php endif; ?>

                <footer class="entry-footer">
                    <p><a href="<?= $escape($url('news')) ?>"><?= $escape($t('News and Updates')) ?></a></p>
                </footer>
            </article>
        </div>
    </div>
</main>
