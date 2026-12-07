<?php

declare(strict_types=1);

namespace Uaix\Infrastructure\Content;

use Uaix\Exception\ContentException;
use Uaix\Domain\Content\ContentRecord;
use Uaix\Domain\Content\ContentRepository;
use Uaix\Support\IntegrityBoundRuntime;
use Uaix\Support\Json;

final class JsonContentRepository implements ContentRepository
{
    private const RUNTIME_INDEX_SCHEMA = 'uaix.native.content-runtime-index.v1';

    private const MAXIMUM_INDEX_BYTES = 2_097_152;

    private const MAXIMUM_RECORD_BYTES = 1_048_576;

    /** @var array<string, ContentRecord>|null */
    private ?array $byPath = null;

    /** @var array<string, ContentRecord> */
    private array $byAlias = [];

    /** @var list<ContentRecord> */
    private array $records = [];

    /** @var array<string, mixed>|null */
    private ?array $runtimeIndex = null;

    /** @var array<string, ContentRecord> */
    private array $runtimeRecords = [];

    public function __construct(
        private readonly string $contentFile,
        private readonly ?IntegrityBoundRuntime $runtime = null
    ) {
    }

    public function find(string $path): ?ContentRecord
    {
        $path = $this->normalizePath($path);
        if ($this->runtime !== null) {
            return $this->findRuntime($path);
        }

        $this->loadCanonical();

        return $this->byPath[$path] ?? null;
    }

    public function findByAlias(string $path): ?ContentRecord
    {
        $path = $this->normalizePath($path);
        if ($this->runtime !== null) {
            $index = $this->runtimeIndex();
            $aliases = Json::objectOrEmpty($index['aliases'] ?? null);
            $canonicalPath = $aliases[$path] ?? null;

            return is_string($canonicalPath) ? $this->findRuntime($canonicalPath) : null;
        }

        $this->loadCanonical();

        return $this->byAlias[$path] ?? null;
    }

    public function all(): array
    {
        $this->loadCanonical();

        return $this->records;
    }

    public function news(): array
    {
        $records = array_values(
            array_filter($this->all(), static fn (ContentRecord $record): bool => $record->type === 'post')
        );
        usort(
            $records,
            static fn (ContentRecord $left, ContentRecord $right): int => strcmp(
                $right->publishedAt,
                $left->publishedAt
            )
        );

        return $records;
    }

    private function findRuntime(string $path): ?ContentRecord
    {
        if (isset($this->runtimeRecords[$path])) {
            return $this->runtimeRecords[$path];
        }

        $index = $this->runtimeIndex();
        $entries = Json::objectOrEmpty($index['records'] ?? null);
        $entry = Json::object($entries[$path] ?? null);
        if ($entry === null) {
            return null;
        }

        $id = $this->requiredString($entry, 'id', 'content runtime record');
        $file = $this->requiredString($entry, 'file', $id);
        $hash = $this->requiredHash($entry, 'sha256', $id);
        $bytes = $this->requiredPositiveInteger($entry, 'bytes', $id);
        $expectedFile = 'content/records/' . $hash . '.json';
        if ($file !== $expectedFile) {
            throw new ContentException(sprintf('Content runtime record path mismatch: %s', $id));
        }

        $document = $this->runtime?->readObject($file, $hash, $bytes, self::MAXIMUM_RECORD_BYTES);
        if ($document === null || ($document['id'] ?? null) !== $id) {
            throw new ContentException(sprintf('Content runtime record identity mismatch: %s', $id));
        }
        $recordData = Json::object($document['record'] ?? null);
        if ($recordData === null) {
            throw new ContentException(sprintf('Content runtime record payload is invalid: %s', $id));
        }

        $record = ContentRecord::fromArray($recordData);
        if ($record->id !== $id || $record->path !== $path) {
            throw new ContentException(sprintf('Content runtime route binding mismatch: %s', $id));
        }
        $this->runtimeRecords[$path] = $record;

        return $record;
    }

    /** @return array<string, mixed> */
    private function runtimeIndex(): array
    {
        if ($this->runtimeIndex !== null) {
            return $this->runtimeIndex;
        }
        if ($this->runtime === null) {
            throw new ContentException('Generated content runtime was not configured.');
        }

        $index = $this->runtime->readIndex(
            'content/index.json',
            self::RUNTIME_INDEX_SCHEMA,
            self::MAXIMUM_INDEX_BYTES
        );
        $source = Json::object($index['source'] ?? null);
        $entries = Json::object($index['records'] ?? null);
        $aliases = Json::object($index['aliases'] ?? null);
        if (
            $source === null
            || ($source['canonical_path'] ?? null) !== 'content/en-US/content.json'
            || $entries === null
            || $aliases === null
        ) {
            throw new ContentException('Generated content runtime index structure is invalid.');
        }
        $this->requiredHash($source, 'sha256', 'canonical content source');
        $this->requiredPositiveInteger($source, 'bytes', 'canonical content source');

        foreach ($entries as $path => $value) {
            if ($path !== $this->normalizePath($path)) {
                throw new ContentException(sprintf('Generated content runtime path is not normalized: %s', $path));
            }
            $entry = Json::object($value);
            if ($entry === null) {
                throw new ContentException(sprintf('Generated content runtime entry is invalid: %s', $path));
            }
            $id = $this->requiredString($entry, 'id', $path);
            $file = $this->requiredString($entry, 'file', $id);
            $hash = $this->requiredHash($entry, 'sha256', $id);
            if ($file !== 'content/records/' . $hash . '.json') {
                throw new ContentException(sprintf('Generated content runtime filename is invalid: %s', $id));
            }
            $this->requiredPositiveInteger($entry, 'bytes', $id);
        }

        foreach ($aliases as $alias => $canonicalPath) {
            if (
                $alias !== $this->normalizePath($alias)
                || !is_string($canonicalPath)
                || !array_key_exists($canonicalPath, $entries)
                || array_key_exists($alias, $entries)
            ) {
                throw new ContentException(sprintf('Generated content runtime alias is invalid: %s', $alias));
            }
        }

        $declaredCount = $index['record_count'] ?? null;
        if (!is_int($declaredCount) || $declaredCount !== count($entries)) {
            throw new ContentException('Generated content runtime record count mismatch.');
        }

        $this->runtimeIndex = $index;

        return $index;
    }

    private function loadCanonical(): void
    {
        if ($this->byPath !== null) {
            return;
        }

        $document = Json::readObject($this->contentFile);
        $items = $document['records'] ?? null;
        if (!is_array($items)) {
            throw new ContentException(sprintf('Content file has no records array: %s', $this->contentFile));
        }

        $this->byPath = [];
        foreach ($items as $item) {
            $recordData = Json::object($item);
            if ($recordData === null) {
                throw new ContentException(sprintf(
                    'Content file contains a non-object record: %s',
                    $this->contentFile
                ));
            }
            $record = ContentRecord::fromArray($recordData);
            if (isset($this->byPath[$record->path])) {
                throw new ContentException(sprintf('Duplicate content path: %s', $record->path));
            }
            $this->byPath[$record->path] = $record;
            $this->records[] = $record;
        }

        foreach ($this->records as $record) {
            foreach ($record->aliases as $alias) {
                if ($alias === $record->path) {
                    continue;
                }
                if (isset($this->byAlias[$alias]) || isset($this->byPath[$alias])) {
                    throw new ContentException(sprintf('Duplicate content alias: %s', $alias));
                }
                $this->byAlias[$alias] = $record;
            }
        }
    }

    /** @param array<string, mixed> $value */
    private function requiredString(array $value, string $key, string $label): string
    {
        $candidate = $value[$key] ?? null;
        if (!is_string($candidate) || $candidate === '') {
            throw new ContentException(sprintf('Generated runtime %s has no valid %s.', $label, $key));
        }

        return $candidate;
    }

    /** @param array<string, mixed> $value */
    private function requiredHash(array $value, string $key, string $label): string
    {
        $candidate = $this->requiredString($value, $key, $label);
        if (preg_match('/\A[a-f0-9]{64}\z/D', $candidate) !== 1) {
            throw new ContentException(sprintf('Generated runtime %s has an invalid %s.', $label, $key));
        }

        return $candidate;
    }

    /** @param array<string, mixed> $value */
    private function requiredPositiveInteger(array $value, string $key, string $label): int
    {
        $candidate = $value[$key] ?? null;
        if (!is_int($candidate) || $candidate < 1) {
            throw new ContentException(sprintf('Generated runtime %s has no valid %s.', $label, $key));
        }

        return $candidate;
    }

    private function normalizePath(string $path): string
    {
        return trim($path, '/');
    }
}
