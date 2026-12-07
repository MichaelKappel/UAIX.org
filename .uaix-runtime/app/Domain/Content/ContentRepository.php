<?php

declare(strict_types=1);

namespace Uaix\Domain\Content;

interface ContentRepository
{
    public function find(string $path): ?ContentRecord;

    public function findByAlias(string $path): ?ContentRecord;

    /** @return list<ContentRecord> */
    public function all(): array;

    /** @return list<ContentRecord> */
    public function news(): array;
}
