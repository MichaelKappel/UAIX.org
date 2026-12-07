<?php

declare(strict_types=1);

use Uaix\Support\Escaper;
use Uaix\Support\Json;

if (!isset($setupOptions) || !is_array($setupOptions)) {
    throw new RuntimeException('The Setup URL Builder view requires setup options.');
}

$translate = isset($t) && is_callable($t)
    ? $t
    : static fn (string $source): string => $source;
$text = static fn (string $source): string => Escaper::html((string) $translate($source));
$attribute = static fn (mixed $value): string => Escaper::attribute(
    is_scalar($value) ? (string) $value : ''
);
foreach ($setupOptions['prompt_builder']['modes'] ?? [] as $i => $mode) {
    if (($mode['id'] ?? '') === 'create') {
        $setupOptions['prompt_builder']['modes'][$i]['description'] = 'Inspect actual project artifacts, create missing required memory records, and apply code requirements only to actual code-bearing work.';
    }
}
$promptContract = is_array($setupOptions['prompt_builder'] ?? null)
    ? $setupOptions['prompt_builder']
    : [];
$memoryOptions = is_array($setupOptions['long_term_memory_options'] ?? null)
    ? $setupOptions['long_term_memory_options']
    : [];
$featureOptions = is_array($setupOptions['feature_options'] ?? null)
    ? $setupOptions['feature_options']
    : [];
$promptModes = is_array($promptContract['modes'] ?? null) ? $promptContract['modes'] : [];
$defaultPromptMode = is_scalar($promptContract['default_mode'] ?? null)
    ? (string) $promptContract['default_mode']
    : 'create';
?>
<section
    class="uaix-memory-setup-url-builder"
    data-memory-setup-url-builder
    data-memory-setup-options="<?= Escaper::attribute(Json::encode($setupOptions)) ?>"
    data-wizard-target-url="<?= $attribute($wizardUrl ?? '') ?>"
    data-copy-success="<?= $attribute($translate('Copied')) ?>"
    data-copy-failed="<?= $attribute($translate('Copy unavailable')) ?>"
    data-prompt-copy-success="<?= $attribute($translate('Prompt copied')) ?>"
    data-prompt-copy-failed="<?= $attribute($translate('Prompt copy unavailable')) ?>"
    aria-label="<?= $attribute($translate('AI Memory Setup URL Builder')) ?>"
>
    <p class="uaix-project-type-documentation"><strong>Your agent creates your memory.</strong> Copy the setup prompt to your authorized agent. It inspects your project and creates or updates the actual files locally; no UAIX-generated project ZIP is required. If you need a ZIP, your agent prepares it from its own reviewed project files.</p>
    <div class="uaix-memory-wizard__setup-url-composer" data-memory-setup-url-controls>
        <?php require __DIR__ . "/project-selector.php"; ?>
        <fieldset class="uaix-memory-wizard__setup-url-memory">
            <legend><?= $text('Long-term memory') ?></legend>
            <div class="uaix-memory-wizard__setup-url-options">
                <?php foreach ($memoryOptions as $memoryOption) : ?>
                    <?php
                    if (!is_array($memoryOption)) {
                        continue;
                    }
                    $memoryId = is_scalar($memoryOption['id'] ?? null)
                        ? (string) $memoryOption['id']
                        : '';
                    $queryValue = is_scalar($memoryOption['query_value'] ?? null)
                        ? (string) $memoryOption['query_value']
                        : '';
                    ?>
                    <label>
                        <input
                            type="radio"
                            name="uaix-memory-setup-url-memory"
                            value="<?= $attribute($queryValue) ?>"
                            data-memory-url-memory="<?= $attribute($memoryId) ?>"
                            <?= $memoryId === 'none' ? 'checked' : '' ?>
                        >
                        <span>
                            <strong><?= $text((string) ($memoryOption['label'] ?? $memoryId)) ?></strong>
                            <small><?= $text((string) ($memoryOption['description'] ?? '')) ?></small>
                        </span>
                    </label>
                <?php endforeach; ?>
            </div>
        </fieldset>

        <fieldset class="uaix-memory-wizard__setup-url-features">
            <legend><?= $text('Setup behaviors') ?></legend>
            <div class="uaix-memory-wizard__setup-url-options uaix-memory-wizard__setup-url-options--features">
                <?php foreach ($featureOptions as $featureOption) : ?>
                    <?php
                    if (!is_array($featureOption)) {
                        continue;
                    }
                    $featureId = is_scalar($featureOption['id'] ?? null)
                        ? (string) $featureOption['id']
                        : '';
                    ?>
                    <label>
                        <input
                            type="checkbox"
                            value="<?= $attribute($featureId) ?>"
                            data-memory-url-feature="<?= $attribute($featureId) ?>"
                            <?= !empty($featureOption['default_selected']) ? 'checked' : '' ?>
                        >
                        <span>
                            <strong><?= $text((string) ($featureOption['label'] ?? $featureId)) ?></strong>
                            <small><?= $text((string) ($featureOption['description'] ?? '')) ?></small>
                        </span>
                    </label>
                <?php endforeach; ?>
            </div>
        </fieldset>

        <fieldset class="uaix-memory-setup-url-builder__prompt-mode">
            <legend><?= $text('Agent prompt intent') ?></legend>
            <div class="uaix-memory-wizard__setup-url-options uaix-memory-setup-url-builder__prompt-mode-options">
                <?php foreach ($promptModes as $promptMode) : ?>
                    <?php
                    if (!is_array($promptMode)) {
                        continue;
                    }
                    $modeId = is_scalar($promptMode['id'] ?? null) ? (string) $promptMode['id'] : '';
                    ?>
                    <label>
                        <input
                            type="radio"
                            name="uaix-memory-setup-prompt-mode"
                            value="<?= $attribute($modeId) ?>"
                            data-memory-prompt-mode="<?= $attribute($modeId) ?>"
                            <?= $modeId === $defaultPromptMode ? 'checked' : '' ?>
                        >
                        <span>
                            <strong><?= $text((string) ($promptMode['label'] ?? $modeId)) ?></strong>
                            <small><?= $text((string) ($promptMode['description'] ?? '')) ?></small>
                        </span>
                    </label>
                <?php endforeach; ?>
            </div>
            <p class="uaix-memory-wizard__hint">
                <?= $text('Create and Update produce different tailored prompts. This choice never changes the generated setup URL.') ?>
            </p>
        </fieldset>

        <label class="uaix-memory-wizard__setup-url-output">
            <span><?= $text('Agent setup URL') ?></span>
            <span class="uaix-memory-wizard__setup-url-copy-row">
                <input
                    type="url"
                    readonly
                    data-memory-setup-url
                    value="<?= $attribute($defaultWizardUrl ?? '') ?>"
                >
                <button type="button" class="uaix-memory-setup-url-builder__copy" data-memory-copy-setup-url>
                    <?= $text('Copy setup URL') ?>
                </button>
            </span>
            <small><?= $text('This exact URL is written to .uai/readme.human, AGENTS.md, and .uai/agent-pickup.uai so future updates do not require guessing.') ?></small>
        </label>

        <label class="uaix-memory-setup-url-builder__prompt-output">
            <span><?= $text('Tailored agent prompt') ?></span>
            <textarea readonly rows="24" wrap="soft" spellcheck="false" data-memory-setup-prompt></textarea>
            <small><?= $text('The prompt follows the selected memory target and behaviors, then changes its inspection and merge instructions for Create or Update. Review it before giving it to an agent.') ?></small>
        </label>

        <div class="uaix-memory-setup-url-builder__actions">
            <a
                class="uaix-memory-setup-url-builder__open"
                data-memory-open-wizard
                href="<?= $attribute($defaultWizardUrl ?? '') ?>"
            ><?= $text('Open configured wizard') ?></a>
            <button type="button" class="uaix-memory-setup-url-builder__copy" data-memory-copy-setup-prompt>
                <?= $text('Copy prompt') ?>
            </button>
            <p class="uaix-memory-wizard__hint uaix-memory-setup-url-builder__status" aria-live="polite">
                <span data-memory-setup-url-status></span>
                <span data-memory-setup-prompt-status></span>
            </p>
        </div>
    </div>
<p><a href="/docs/project-types/agent-memory-setup.html">UAIX Memory Setup for compatible AI agents</a></p></section>
<p class="uaix-project-type-documentation"><a href="/docs/project-types/project-member-strategy.html">Existing project member tools</a> · <a href="/docs/project-types/existing-project-work-prompt.html">Work prompt</a> · <a href="/uaix-project-types.html">Universal project types</a> · <a href="/docs/project-types/book-workspace/index.html">Book writing workspace</a> · <a href="/assets/project-types/project-types.json">Project type registry (JSON)</a> · deployment 2026.12.06.26</p>
<link rel="stylesheet" href="/assets/project-types/profile.css?v=2026.12.06.26">
<script src="/assets/project-types/registry.js?v=2026.12.06.26" defer></script>
<script src="/assets/project-types/project-profile.js?v=2026.12.06.26" defer></script>
<script src="/assets/project-types/book-workspace.js?v=2026.12.06.16" defer></script>
<script src="/assets/project-types/book-ui.js?v=2026.12.06.26" defer></script>
<script src="/assets/project-types/native-interface.js?v=2026.12.06.26" defer></script>
<script src="/assets/js/ai-memory-setup-url-builder.js?v=2026.12.06.26" defer></script>
