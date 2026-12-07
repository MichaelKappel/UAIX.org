<?php

declare(strict_types=1);

namespace Uaix\Infrastructure\Content;

use Uaix\Domain\Content\ContentRecord;
use Uaix\Domain\Content\ContentRepository;
use Uaix\Exception\ContentException;

/** Adds native-owned publication records without rewriting the frozen import corpus. */
final class PublicationContentRepository implements ContentRepository
{
    /** @var array<string, ContentRecord> */
    private readonly array $publications;

    /** @param list<ContentRecord> $additionalRecords */
    public function __construct(
        private readonly ContentRepository $base,
        ArchitecturePublication $publication,
        array $additionalRecords = []
    ) {
        $records = [];
        $ids = [];
        foreach ([$publication->record(), ...$additionalRecords] as $record) {
            if (
                isset($records[$record->path])
                || isset($ids[$record->id])
                || $this->base->find($record->path) !== null
                || $this->base->findByAlias($record->path) !== null
                || $record->aliases !== []
            ) {
                throw new ContentException('Native publication has a duplicate identity, path or unsupported alias.');
            }
            $records[$record->path] = $record;
            $ids[$record->id] = true;
        }
        $this->publications = $records;
    }

    public function find(string $path): ?ContentRecord
    {
        return $this->publications[trim($path, '/')] ?? $this->base->find($path);
    }

    public function findByAlias(string $path): ?ContentRecord
    {
        return $this->base->findByAlias($path);
    }

    public function all(): array
    {
        return [...$this->base->all(), ...array_values($this->publications)];
    }

    public function news(): array
    {
        return $this->base->news();
    }
}
