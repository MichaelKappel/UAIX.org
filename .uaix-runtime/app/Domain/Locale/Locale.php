<?php

declare(strict_types=1);

namespace Uaix\Domain\Locale;

final class Locale
{
    public function __construct(
        public readonly string $tag,
        public readonly string $urlTag,
        public readonly string $language,
        public readonly string $nativeName,
        public readonly bool $default = false,
        public readonly bool $rightToLeft = false
    ) {
    }
}
