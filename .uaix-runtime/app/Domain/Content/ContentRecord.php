<?php

declare(strict_types=1);

namespace Uaix\Domain\Content;

use InvalidArgumentException;
use Uaix\Support\Json;

final class ContentRecord
{
    /**
     * @param list<string> $aliases
     * @param array<string, mixed> $metadata
     */
    public function __construct(
        public readonly string $id,
        public readonly int $wordpressId,
        public readonly string $documentCode,
        public readonly string $type,
        public readonly string $path,
        public readonly string $parentPath,
        public readonly string $slug,
        public readonly string $title,
        public readonly string $excerpt,
        public readonly string $html,
        public readonly string $publishedAt,
        public readonly string $sourceModifiedAt,
        public readonly string $canonicalPath,
        public readonly array $aliases,
        public readonly bool $sitemap,
        public readonly bool $search,
        public readonly array $metadata = []
    ) {
        if (!in_array($type, ['page', 'post'], true)) {
            throw new InvalidArgumentException(sprintf('Unsupported content type: %s', $type));
        }
        if ($id === '' || $title === '') {
            throw new InvalidArgumentException('Content records require an ID and title.');
        }
        foreach ([$path, $parentPath, $canonicalPath, ...$aliases] as $candidate) {
            if ($candidate !== trim($candidate, '/') || str_contains($candidate, '\\')) {
                throw new InvalidArgumentException(sprintf('Content paths must be normalized: %s', $candidate));
            }
        }
    }

    /** @param array<string, mixed> $data */
    public static function fromArray(array $data): self
    {
        $aliases = isset($data['aliases']) && is_array($data['aliases'])
            ? array_values(array_filter($data['aliases'], 'is_string'))
            : [];
        $metadata = Json::objectOrEmpty($data['metadata'] ?? null);

        return new self(
            id: self::string($data, 'id'),
            wordpressId: is_int($data['wp_id'] ?? null) ? $data['wp_id'] : 0,
            documentCode: self::string($data, 'document_code', 'UAIX-DOC-0000'),
            type: self::string($data, 'type'),
            path: trim(self::string($data, 'path'), '/'),
            parentPath: trim(self::string($data, 'parent_path'), '/'),
            slug: self::string($data, 'slug'),
            title: self::string($data, 'title'),
            excerpt: self::string($data, 'excerpt'),
            html: self::string($data, 'html'),
            publishedAt: self::string($data, 'published_at'),
            sourceModifiedAt: self::string($data, 'source_modified_at'),
            canonicalPath: trim(self::string($data, 'canonical_path', self::string($data, 'path')), '/'),
            aliases: array_map(static fn (string $alias): string => trim($alias, '/'), $aliases),
            sitemap: (bool) ($data['sitemap'] ?? true),
            search: (bool) ($data['search'] ?? true),
            metadata: $metadata
        );
    }

    /** @param array<string, mixed> $data */
    private static function string(array $data, string $key, string $default = ''): string
    {
        $value = $data[$key] ?? $default;

        return is_scalar($value) ? (string) $value : $default;
    }
}
