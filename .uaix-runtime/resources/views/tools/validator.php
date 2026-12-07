<?php

declare(strict_types=1);

use Uaix\Support\Escaper;
use Uaix\Support\Json;

if (!isset($examples) || !is_array($examples) || $examples === []) {
    throw new RuntimeException('The Validator view requires published examples.');
}
if (!isset($embeddedExamples) || !is_array($embeddedExamples)) {
    throw new RuntimeException('The Validator view requires its starter example payload.');
}

$translate = isset($t) && is_callable($t)
    ? $t
    : static fn (string $source): string => $source;
$text = static fn (string $source): string => Escaper::html((string) $translate($source));
$attribute = static fn (mixed $value): string => Escaper::attribute(
    is_scalar($value) ? (string) $value : ''
);
$routePath = static function (mixed $url): string {
    if (!is_string($url) || $url === '') {
        return '';
    }
    $path = parse_url($url, PHP_URL_PATH);

    return is_string($path) && $path !== '' ? $path : $url;
};
$messageInputId = 'uai-validator-message';
$scenarioSelectId = 'uai-validator-scenario';
$recordCodeId = 'uai-validator-record';
$mockResponseId = 'uai-mock-response';
?>
<link rel="stylesheet" href="/assets/css/uai-validator.css">
<section class="institutional-section uai-protocol-surface">
    <div class="institutional-section__header">
        <p class="section__eyebrow"><?= $text('Validator') ?></p>
        <h2><?= $text('UAI-1 validator workbench') ?></h2>
        <p><?= $text('Paste a candidate message, load a published fixture, choose keyed or keyless normalization, and validate it against the current public UAI-1 profile schemas. The validator now checks the richer envelope, async task-state records, typed error details, field-registry alignment, trace context, delivery expiry, capability-declared transport bindings, conformance levels, and trust-policy hints before deployment.') ?></p>
    </div>

    <div
        class="uai-validator-workbench"
        data-validator-state="idle"
        data-validator-mock-state="idle"
        data-validate-endpoint="<?= $attribute($validateEndpoint ?? '') ?>"
        data-mock-endpoint="<?= $attribute($mockEndpoint ?? '') ?>"
        data-api-reference-page="<?= $attribute($apiReferencePage ?? '') ?>"
        data-conformance-pack-page="<?= $attribute($conformancePackPage ?? '') ?>"
        data-implementations-page="<?= $attribute($implementationsPage ?? '') ?>"
        data-examples-page="<?= $attribute($examplesPage ?? '') ?>"
        data-default-example="<?= $attribute($defaultExampleId ?? '') ?>"
        data-validator-examples="<?= Escaper::attribute(Json::encode($embeddedExamples)) ?>"
    >
        <div class="institutional-card institutional-card--accent">
            <p class="institutional-card__label"><?= $text('Conformance input') ?></p>
            <h3><?= $text('Validate a UAI message') ?></h3>
            <p><?= $text('Use the published fixtures below as known-good starting points or paste a candidate payload from your own integration. Each validation run can also be exported as a `uai.conformance.result.v1` record for CI logs, release evidence, or audit trails.') ?></p>
            <p><?= $text('Use this page as the human-facing validation workflow. The REST validate route is a machine-facing POST endpoint for JSON payloads, not a browsable report page.') ?></p>
            <div class="uai-validator-toolbar">
                <div class="uai-validator-example-grid">
                    <?php foreach ($examples as $index => $example) : ?>
                        <?php
                        if (!is_array($example)) {
                            continue;
                        }
                        $profileId = is_scalar($example['profile_id'] ?? null)
                            ? (string) $example['profile_id']
                            : '';
                        ?>
                        <button
                            class="uai-validator-example<?= $index === 0 ? ' is-active' : '' ?> uai-validator-load-example"
                            type="button"
                            data-example="<?= $attribute($profileId) ?>"
                            data-example-url="<?= $attribute($example['route_url'] ?? '') ?>"
                            aria-pressed="<?= $index === 0 ? 'true' : 'false' ?>"
                        >
                            <span><?= $text('Fixture') ?></span>
                            <strong><?= $text((string) ($example['title'] ?? $profileId)) ?></strong>
                            <code><?= Escaper::html($profileId) ?></code>
                        </button>
                    <?php endforeach; ?>
                </div>
            </div>

            <form class="uai-validator-form">
                <div class="uai-validator-editor-bar">
                    <label for="<?= $messageInputId ?>" class="uai-validator-label"><?= $text('Message JSON') ?></label>
                    <div class="uai-validator-editor-tools">
                        <button class="uaix-button uaix-button--ghost uai-validator-format-json" type="button"><?= $text('Format JSON') ?></button>
                        <button class="uaix-copy-button" type="button" data-copy-target="<?= $messageInputId ?>" data-copied-label="<?= $attribute($translate('Copied')) ?>"><?= $text('Copy input') ?></button>
                        <button class="uaix-button uaix-button--ghost uai-validator-reset-input" type="button"><?= $text('Reset to starter') ?></button>
                    </div>
                </div>
                <textarea id="<?= $messageInputId ?>" class="uai-validator-textarea" spellcheck="false"><?= Escaper::html((string) ($defaultMessage ?? '{}')) ?></textarea>

                <div class="uai-validator-mock-controls">
                    <div>
                        <label for="<?= $messageInputId ?>-normalization" class="uai-validator-label"><?= $text('Normalization mode') ?></label>
                        <select id="<?= $messageInputId ?>-normalization" class="uai-validator-normalization-mode">
                            <option value="keyed-json"><?= $text('Keyed JSON') ?></option>
                            <option value="minified-keyed-json"><?= $text('Minified keyed JSON') ?></option>
                            <option value="keyless-json"><?= $text('Keyless JSON') ?></option>
                        </select>
                    </div>
                    <div>
                        <label for="<?= $scenarioSelectId ?>" class="uai-validator-label"><?= $text('Mock exchange scenario') ?></label>
                        <select id="<?= $scenarioSelectId ?>" class="uai-validator-mock-scenario">
                            <option value="accepted-task"><?= $text('Accepted async task') ?></option>
                            <option value="completed-response"><?= $text('Completed response') ?></option>
                            <option value="typed-error"><?= $text('Typed error') ?></option>
                        </select>
                    </div>
                    <p class="uai-validator-mock-note"><?= $text('Validate first, then run the same packet against the live mock exchange to inspect one conforming response shape before you widen support claims.') ?></p>
                </div>

                <div class="uai-protocol-actions uai-validator-primary-actions">
                    <button class="uaix-button uaix-button--secondary" type="submit" data-validator-submit><?= $text('Validate message') ?></button>
                    <button class="uaix-button uaix-button--ghost uai-validator-run-mock" type="button" data-validator-run-mock disabled><?= $text('Run live mock exchange') ?></button>
                    <button class="uaix-button uaix-button--ghost uai-validator-download-record" type="button" data-validator-download disabled><?= $text('Download conformance record') ?></button>
                </div>

                <div class="uai-route-pill-grid uai-route-pill-grid--compact" aria-label="<?= $attribute($translate('Validator support routes')) ?>">
                    <?php foreach (($supportRoutes ?? []) as $supportRoute) : ?>
                        <?php if (!is_array($supportRoute) || empty($supportRoute['url'])) : ?>
                            <?php continue; ?>
                        <?php endif; ?>
                        <a class="uai-route-pill" href="<?= $attribute($supportRoute['url']) ?>">
                            <span><?= $text('Open') ?></span>
                            <strong><?= $text((string) ($supportRoute['label'] ?? '')) ?></strong>
                            <code><?= Escaper::html($routePath($supportRoute['url'])) ?></code>
                        </a>
                    <?php endforeach; ?>
                </div>
            </form>
        </div>

        <div class="uai-validator-output-stack">
            <div class="institutional-card institutional-card--dense uai-validator-results" data-validator-state="idle" aria-live="polite" aria-atomic="true">
                <p class="institutional-card__label"><?= $text('Conformance result') ?></p>
                <h3 data-validator-summary tabindex="-1"><?= $text('Ready to validate') ?></h3>
                <p data-validator-meta><?= $text('Load a fixture or paste a candidate message, then run the validator.') ?></p>
                <div class="uai-validator-summary-grid">
                    <div class="uai-validator-stat"><span><?= $text('Status') ?></span><strong data-validator-stat-status><?= $text('Awaiting input') ?></strong></div>
                    <div class="uai-validator-stat"><span><?= $text('Profile') ?></span><strong data-validator-stat-profile><?= $text('Not checked yet') ?></strong></div>
                    <div class="uai-validator-stat"><span><?= $text('Errors') ?></span><strong data-validator-stat-errors>0</strong></div>
                    <div class="uai-validator-stat"><span><?= $text('Warnings') ?></span><strong data-validator-stat-warnings>0</strong></div>
                    <div class="uai-validator-stat"><span><?= $text('Normalization') ?></span><strong data-validator-stat-normalization><?= $text('Keyed JSON') ?></strong></div>
                    <div class="uai-validator-stat"><span><?= $text('Checked at') ?></span><strong data-validator-stat-checked><?= $text('Not run yet') ?></strong></div>
                </div>

                <div class="uai-validator-issue-stack">
                    <section class="uai-validator-issue-section uai-validator-issue-section--empty" data-validator-empty-panel>
                        <h4><?= $text('What will appear here') ?></h4>
                        <p><?= $text('Run the validator to group issues by severity, resolve the exact public artifacts used during the check, and export a reusable conformance record.') ?></p>
                    </section>
                    <section class="uai-validator-issue-section uai-validator-issue-section--errors" data-validator-errors-panel hidden>
                        <div class="uai-validator-section-head"><h4><?= $text('Errors') ?></h4><span class="uai-validator-count" data-validator-errors-count>0</span></div>
                        <ul class="uai-validation-list uai-validator-issue-list" data-validator-errors-list></ul>
                    </section>
                    <section class="uai-validator-issue-section uai-validator-issue-section--warnings" data-validator-warnings-panel hidden>
                        <div class="uai-validator-section-head"><h4><?= $text('Warnings') ?></h4><span class="uai-validator-count" data-validator-warnings-count>0</span></div>
                        <ul class="uai-validation-list uai-validator-issue-list" data-validator-warnings-list></ul>
                    </section>
                </div>

                <div class="uai-validator-artifacts" data-validator-artifacts-panel hidden>
                    <div class="uai-validator-section-head"><h4><?= $text('Resolved public artifacts') ?></h4></div>
                    <p><?= $text('Carry these exact records with the validation result so another reviewer can reproduce the same proof packet without private context.') ?></p>
                    <div class="uai-validator-artifact-grid" data-validator-artifacts></div>
                </div>

                <div class="uai-validator-next-steps" data-validator-next-steps-panel hidden>
                    <div class="uai-validator-section-head"><h4><?= $text('Carry the right next step') ?></h4></div>
                    <p><?= $text('Use the next action cards below to move from a local result into the current public support, release, or debugging lane without overclaiming the rest of the stack.') ?></p>
                    <div class="uai-validator-action-grid" data-validator-next-steps></div>
                </div>

                <div class="uai-validator-record" data-validator-record-panel hidden>
                    <div class="document-panel__meta uai-copy-code__meta">
                        <div><p class="institutional-card__label"><?= $text('Exportable record') ?></p><strong><?= $text('Validator conformance result') ?></strong></div>
                        <button class="uaix-copy-button" type="button" data-copy-target="<?= $recordCodeId ?>" data-copied-label="<?= $attribute($translate('Copied')) ?>"><?= $text('Copy record') ?></button>
                    </div>
                    <pre><code id="<?= $recordCodeId ?>" data-validator-record><?= $text('Run the validator to generate a conformance record.') ?></code></pre>
                </div>
            </div>

            <div class="institutional-card institutional-card--dense uai-validator-mock" data-validator-mock-state="idle" aria-live="polite" aria-atomic="true">
                <p class="institutional-card__label"><?= $text('Live response proof') ?></p>
                <h3 data-validator-mock-summary><?= $text('Ready when the packet is validated') ?></h3>
                <p data-validator-mock-meta><?= $text('Run a passing packet through the live mock exchange to inspect one deterministic response shape before a runtime-specific track exists.') ?></p>
                <div class="uai-validator-summary-grid uai-validator-summary-grid--mock">
                    <div class="uai-validator-stat"><span><?= $text('Scenario') ?></span><strong data-validator-mock-scenario><?= $text('Accepted async task') ?></strong></div>
                    <div class="uai-validator-stat"><span><?= $text('HTTP') ?></span><strong data-validator-mock-http><?= $text('Not run yet') ?></strong></div>
                    <div class="uai-validator-stat"><span><?= $text('Response profile') ?></span><strong data-validator-mock-profile><?= $text('No response yet') ?></strong></div>
                    <div class="uai-validator-stat"><span><?= $text('Response check') ?></span><strong data-validator-mock-validation><?= $text('Awaiting proof run') ?></strong></div>
                </div>

                <div class="uai-validator-issue-stack">
                    <section class="uai-validator-issue-section uai-validator-issue-section--empty" data-validator-mock-empty-panel>
                        <h4><?= $text('Use the mock exchange after a passing validation') ?></h4>
                        <p><?= $text('The live reference route returns deterministic accepted, completed, and typed-error envelopes so you can inspect one conforming response shape before a runtime track publishes its own server behavior.') ?></p>
                    </section>
                    <section class="uai-validator-issue-section uai-validator-issue-section--warnings" data-validator-mock-issues-panel hidden>
                        <div class="uai-validator-section-head"><h4><?= $text('Mock response validation notes') ?></h4><span class="uai-validator-count" data-validator-mock-issues-count>0</span></div>
                        <ul class="uai-validation-list uai-validator-issue-list" data-validator-mock-issues></ul>
                    </section>
                </div>

                <div class="uai-validator-next-steps" data-validator-mock-links-panel hidden>
                    <div class="uai-validator-section-head"><h4><?= $text('Response proof links') ?></h4></div>
                    <p><?= $text('Use these links to compare the returned envelope against the published route, the matching example, and the validator-backed support surfaces around it.') ?></p>
                    <div class="uai-validator-action-grid" data-validator-mock-links></div>
                </div>

                <div class="uai-validator-record" data-validator-mock-response-panel hidden>
                    <div class="document-panel__meta uai-copy-code__meta">
                        <div><p class="institutional-card__label"><?= $text('Mock response') ?></p><strong><?= $text('Deterministic live response envelope') ?></strong></div>
                        <div class="uai-validator-inline-actions">
                            <button class="uaix-copy-button" type="button" data-copy-target="<?= $mockResponseId ?>" data-copied-label="<?= $attribute($translate('Copied')) ?>"><?= $text('Copy response') ?></button>
                            <button class="uaix-button uaix-button--ghost" type="button" data-validator-download-mock disabled><?= $text('Download response') ?></button>
                        </div>
                    </div>
                    <pre><code id="<?= $mockResponseId ?>" data-validator-mock-response><?= $text('Run the mock exchange to capture a deterministic response envelope.') ?></code></pre>
                </div>
            </div>
        </div>
    </div>
</section>
<script src="/assets/js/core/http.js" defer></script>
<script src="/assets/js/uai-validator.js" defer></script>
