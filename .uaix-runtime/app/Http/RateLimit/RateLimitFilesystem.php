<?php

declare(strict_types=1);

namespace Uaix\Http\RateLimit;

interface RateLimitFilesystem
{
    /** @phpstan-impure */
    public function isDirectory(string $path): bool;

    public function makeDirectory(string $path, int $permissions, bool $recursive): bool;

    /** @return resource|false */
    public function openFile(string $path, string $mode);

    /**
     * @param resource $handle
     * @param int<0, 7> $operation
     */
    public function lockFile(mixed $handle, int $operation): bool;

    public function isFile(string $path): bool;

    public function fileContents(string $path): string|false;

    /** @param resource $handle */
    public function writeFile(mixed $handle, string $contents): int|false;

    /** @param resource $handle */
    public function flushFile(mixed $handle): bool;

    /** @param resource $handle */
    public function synchronizeFile(mixed $handle): bool;

    /** @param resource $handle */
    public function closeFile(mixed $handle): void;

    public function deleteFile(string $path): bool;

    public function replaceFile(string $source, string $destination): bool;
}
