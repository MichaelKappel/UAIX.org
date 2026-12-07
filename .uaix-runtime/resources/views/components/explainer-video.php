<?php

declare(strict_types=1);

/** @var string $videoLocale */
/** @var callable(mixed): string $escape */
/** @var array<string, array<string, string>> $videoCopy */
$videoCopy = require dirname(__DIR__, 3) . '/config/explainer-video.php';
$videoLabels = $videoCopy[$videoLocale] ?? $videoCopy['en-US'];
?>
<section id="uaix-explainer" class="uaix-explainer" aria-labelledby="uaix-explainer-title" data-uaix-explainer>
    <div class="uaix-explainer__copy">
        <h2 id="uaix-explainer-title"><?= $escape($videoLabels['title']) ?></h2>
        <p><?= $escape($videoLabels['description']) ?></p>
        <p><a href="https://www.youtube.com/watch?v=Ecgfx2GwxTA"><?= $escape($videoLabels['watch']) ?></a></p>
        <p class="uaix-explainer__note"><?= $escape($videoLabels['language']) ?></p>
        <p class="uaix-explainer__note" id="uaix-explainer-privacy"><?= $escape($videoLabels['privacy']) ?></p>
    </div>
    <div class="uaix-explainer__player" data-explainer-player>
        <div class="uaix-explainer__poster" aria-hidden="true">
            <img src="/assets/images/uaix-explainer-thumbnail-c07c0492485a89c3.png" width="1672" height="941" alt="" loading="lazy" decoding="async">
        </div>
        <button class="uaix-explainer__load" type="button" hidden data-load-explainer
            data-player-title="<?= $escape($videoLabels['player']) ?>"
            data-player-language="<?= $escape($videoLabels['interface']) ?>"
            data-caption-language="<?= $escape($videoLabels['captions']) ?>"
            aria-describedby="uaix-explainer-privacy"><?= $escape($videoLabels['load']) ?></button>
    </div>
</section>
