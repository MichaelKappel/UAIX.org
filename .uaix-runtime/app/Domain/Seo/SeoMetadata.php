<?php

declare(strict_types=1);

namespace Uaix\Domain\Seo;

final class SeoMetadata
{
    /**
     * @param array<string, string> $alternates
     * @param list<string> $openGraphLocaleAlternates
     * @param array<string, mixed> $structuredData
     */
    public function __construct(
        public readonly string $title,
        public readonly string $description,
        public readonly string $canonical,
        public readonly array $alternates,
        public readonly string $robots,
        public readonly string $siteName,
        public readonly string $openGraphType,
        public readonly string $openGraphLocale,
        public readonly array $openGraphLocaleAlternates,
        public readonly string $socialImage,
        public readonly string $socialImageAlt,
        public readonly int $socialImageWidth,
        public readonly int $socialImageHeight,
        public readonly string $socialImageType,
        public readonly string $keywords,
        public readonly ?string $articlePublishedTime,
        public readonly ?string $articleModifiedTime,
        public readonly array $structuredData
    ) {
    }
}
