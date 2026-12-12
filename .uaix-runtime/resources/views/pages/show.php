<?php

declare(strict_types=1);

use Uaix\Domain\Content\ContentRecord;
use Uaix\Domain\Locale\Locale;
use Uaix\Domain\Locale\LocalizedContent;
use Uaix\Infrastructure\View\PageRenderer;

/** @var LocalizedContent $content */
/** @var ContentRecord $record */
/** @var Locale $locale */
/** @var callable(string): string $url */
/** @var callable(mixed): string $escape */
/** @var callable(string): string $t */

$labels = PageRenderer::documentLabels($locale->tag);
$documentPath = $url($record->path);
$documentKey = $record->wordpressId > 0 ? (string) $record->wordpressId : $record->id;
$prepared = PageRenderer::prepareDocumentContent(
    $content->html,
    $documentKey,
    $documentPath,
    $labels
);
$headings = $prepared['headings'];
$breadcrumbs = PageRenderer::documentBreadcrumbs($record->path, $content->title, $labels, $record->parentPath);
$sectionLabel = isset($breadcrumbs[1]) ? $breadcrumbs[1]['label'] : $content->title;
$sectionHeadings = array_values(
    array_filter(
        $headings,
        static fn (array $heading): bool => $heading['level'] === 2
    )
);
$guidance = sprintf($labels['dossier_guidance'], $content->title);
$isProposal = ($record->metadata['publication_status'] ?? '') === 'PROPOSED';
$isHmcDraft = $isProposal && ($record->metadata['standard_identifier'] ?? '') === 'HMC-1';
$isCharterDraft = $isProposal && ($record->metadata['governance_identifier'] ?? '') === 'UAIX-GOVR-3098';
$isWizardIntroduction = $locale->tag === 'en-US' && $record->path === 'tools/ai-memory-package-wizard';
$introductionParagraphs = [$content->excerpt];
if ($isWizardIntroduction && is_array($record->metadata['intro_paragraphs'] ?? null)) {
    $introductionParagraphs = array_values(array_filter($record->metadata['intro_paragraphs'], 'is_string'));
}
if ($isProposal) {
    $guidance = $content->excerpt;
    $labels['canonical_record'] = 'PROPOSED';
    $labels['public_standards_page'] = 'PROPOSED';
    $labels['status_detail'] = $content->excerpt;
    if ($isHmcDraft) {
        // Localize display labels only; the metadata's proposal state and version remain exact.
        [$proposalLabel, $draftLabel] = match ($locale->tag) {
            'fr-FR' => ['Projet proposé — examen public', 'HMC-1, projet '],
            'es-ES' => ['Borrador propuesto — revisión pública', 'HMC-1, borrador '],
            'zh-CN' => ['提议草案 — 公众审查', 'HMC-1 草案 '],
            default => ['Proposed Draft — Public Review', 'HMC-1 Draft '],
        };
        $labels['public_standards_page'] = $proposalLabel;
        $labels['canonical_record'] = $draftLabel . (string) ($record->metadata['draft_version'] ?? '');
    }
    if ($isCharterDraft) {
        $labels['public_standards_page'] = $t('Proposed Draft — Public Review');
        $labels['canonical_record'] = $t('Charter Draft v0.2');
    }
}
if (($record->metadata['historical'] ?? false) === true) {
    $labels['public_standards_page'] = $t('Historical draft');
    $labels['canonical_record'] = $t('Historical record — superseded');
    $labels['status_detail'] = $content->excerpt;
}
?>
<main id="primary" class="site-content site-content--document" data-uaix-document-surface<?= $isHmcDraft ? ' data-publication="hmc-1"' : '' ?><?= $isWizardIntroduction ? ' data-wizard-introduction' : '' ?>>
    <div class="uaix-container">
        <nav class="breadcrumbs" aria-label="<?= $escape($labels['breadcrumb']) ?>">
<?php foreach ($breadcrumbs as $index => $breadcrumb): ?>
<?php if ($index > 0): ?>
            <span class="breadcrumbs__separator" aria-hidden="true">/</span>
<?php endif; ?>
<?php if ($breadcrumb['current']): ?>
            <span class="breadcrumbs__current" aria-current="page"><?= $escape($breadcrumb['label']) ?></span>
<?php else: ?>
            <a href="<?= $escape($url($breadcrumb['path'])) ?>"><?= $escape($breadcrumb['label']) ?></a>
<?php endif; ?>
<?php endforeach; ?>
        </nav>
    </div>

    <header class="document-header">
        <div class="uaix-container document-header__inner">
            <div class="document-header__copy">
                <p class="entry-kicker"><?= $escape($sectionLabel) ?></p>
                <h1 class="page-title"><?= $escape($content->title) ?></h1>
<?php if ($isHmcDraft || $isCharterDraft): ?>
                <p class="entry-kicker"><?= $escape($labels['canonical_record']) ?> · <?= $escape($labels['public_standards_page']) ?></p>
<?php endif; ?>
<?php if ($content->excerpt !== ''): ?>
<?php foreach ($introductionParagraphs as $paragraph): ?>
                <p class="page-subtitle"><?= $escape(strip_tags($paragraph)) ?></p>
<?php endforeach; ?>
<?php endif; ?>
<?php if ($isWizardIntroduction): ?>
                <p><a class="uaix-button uaix-button--primary" href="#wizard-workflow">Start the Wizard</a> <a href="#wizard-how-it-works">How it works</a> · <a href="#wizard-technical-capabilities">Technical Capabilities</a></p>
<?php endif; ?>
<?php if (in_array($record->path, ['ai-memory', 'human-machine-communication', 'specification/hmc-1', 'governance/cognitive-liberty-charter'], true)): ?>
<?php
/** @var array<string, array<string, string>> $overviewCopy */
$overviewCopy = require dirname(__DIR__, 3) . '/config/explainer-video.php';
$overviewLabels = $overviewCopy[$locale->tag] ?? $overviewCopy['en-US'];
?>
                <p><a href="<?= $escape($url('') . '#uaix-explainer') ?>"><?= $escape($overviewLabels['overview']) ?></a></p>
<?php endif; ?>
<?php if (!$content->reviewed): ?>
                <p class="uaix-translation-state" role="status"><?= $escape($content->translationState) ?></p>
<?php endif; ?>
                <ul class="document-folio" aria-label="<?= $escape($labels['document_folio']) ?>">
                    <li>
                        <span><?= $escape($labels['record']) ?></span>
                        <strong><?= $escape($record->documentCode) ?></strong>
                    </li>
                    <li>
                        <span><?= $escape($labels['path']) ?></span>
                        <strong><?= $escape($documentPath) ?></strong>
                    </li>
                    <li>
                        <span><?= $escape($labels['use']) ?></span>
                        <strong><?= $escape($labels['canonical_record']) ?></strong>
                    </li>
                </ul>
            </div>

            <div class="document-status">
                <p class="document-status__label"><?= $escape($labels['document_status']) ?></p>
                <strong><?= $escape($labels['public_standards_page']) ?></strong>
                <span><?= $escape($labels['status_detail']) ?></span>
                <dl class="document-register">
                    <div class="document-register__row">
                        <dt><?= $escape($labels['code']) ?></dt>
                        <dd><?= $escape($record->documentCode) ?></dd>
                    </div>
                    <div class="document-register__row">
                        <dt><?= $escape($labels['surface']) ?></dt>
                        <dd><?= $escape($sectionLabel) ?></dd>
                    </div>
                    <div class="document-register__row">
                        <dt><?= $escape($labels['access']) ?></dt>
                        <dd><?= $escape($labels['public_linkable']) ?></dd>
                    </div>
                </dl>
            </div>
        </div>
    </header>

    <div class="uaix-container document-shell">
        <aside class="section-sidebar" aria-label="<?= $escape($labels['in_this_section']) ?>">
            <div class="section-sidebar__stack">
                <nav class="section-nav" aria-label="<?= $escape($labels['in_this_section']) ?>">
                    <p class="section-nav__eyebrow"><?= $escape($labels['in_this_section']) ?></p>
                    <ul class="section-nav__list">
<?php foreach (array_slice($breadcrumbs, 1) as $breadcrumb): ?>
                        <li class="section-nav__item<?= $breadcrumb['current'] ? ' section-nav__item--current' : '' ?>">
<?php if ($breadcrumb['current']): ?>
                            <a href="<?= $escape($documentPath) ?>" aria-current="page"><?= $escape($breadcrumb['label']) ?></a>
<?php else: ?>
                            <a href="<?= $escape($url($breadcrumb['path'])) ?>"><?= $escape($breadcrumb['label']) ?></a>
<?php endif; ?>
                        </li>
<?php endforeach; ?>
                    </ul>
                </nav>

<?php if (count($headings) > 1): ?>
                <nav class="section-nav section-nav--toc" aria-label="<?= $escape($labels['on_this_page']) ?>">
                    <p class="section-nav__eyebrow"><?= $escape($labels['on_this_page']) ?></p>
                    <ul class="section-nav__list section-nav__list--toc">
<?php foreach ($headings as $heading): ?>
                        <li class="section-nav__item section-nav__item--toc section-nav__item--toc-level-<?= $escape($heading['level']) ?>">
                            <a href="#<?= $escape(rawurlencode($heading['id'])) ?>"><?= $escape($heading['label']) ?></a>
                        </li>
<?php endforeach; ?>
                    </ul>
                </nav>
<?php endif; ?>
            </div>
        </aside>

        <article class="uaix-entry uaix-entry--<?= $escape($record->type) ?> entry-frame entry-frame--document"
            data-document-code="<?= $escape($record->documentCode) ?>">
            <section class="entry-dossier" aria-labelledby="entry-dossier-title">
                <div class="entry-dossier__copy">
                    <p id="entry-dossier-title" class="entry-dossier__label"><?= $escape($labels['how_to_use']) ?></p>
                    <p class="entry-dossier__text"><?= $escape($guidance) ?></p>
                    <p class="entry-dossier__agent-note"><?= $escape($labels['agent_note']) ?></p>
                </div>
            </section>

<?php if (count($sectionHeadings) > 1): ?>
            <nav class="entry-outline" aria-label="<?= $escape($labels['jump_to_section']) ?>">
                <p class="entry-outline__eyebrow"><?= $escape($labels['jump_to_section']) ?></p>
                <div class="entry-outline__scroller" tabindex="0">
<?php foreach ($sectionHeadings as $heading): ?>
                    <a class="entry-outline__link" href="#<?= $escape(rawurlencode($heading['id'])) ?>"><?= $escape($heading['label']) ?></a>
<?php endforeach; ?>
                </div>
            </nav>
<?php endif; ?>

            <div class="entry-content">
<?php if ($record->path === 'get-started'): ?>
<?php $videoLocale = $locale->tag; require dirname(__DIR__) . '/components/explainer-video.php'; ?>
<?php endif; ?>
                <?= $prepared['content'] ?>
            </div>
        </article>
    </div>
</main>
