<?php

declare(strict_types=1);

namespace Uaix\Domain\Locale;

use Uaix\Domain\Content\ContentRecord;

final class LocalizedContent
{
    public function __construct(
        public readonly ContentRecord $source,
        public readonly Locale $locale,
        public readonly string $title,
        public readonly string $excerpt,
        public readonly string $html,
        public readonly bool $reviewed,
        public readonly string $translationState
    ) {
    }
}
