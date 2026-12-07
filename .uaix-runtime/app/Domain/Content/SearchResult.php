<?php

declare(strict_types=1);

namespace Uaix\Domain\Content;

use Uaix\Domain\Locale\LocalizedContent;

final class SearchResult
{
    public function __construct(
        public readonly LocalizedContent $content,
        public readonly int $score,
        public readonly string $surface
    ) {
    }
}
