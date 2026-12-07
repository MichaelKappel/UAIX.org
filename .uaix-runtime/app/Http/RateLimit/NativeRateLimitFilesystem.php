<?php

declare(strict_types=1);

namespace Uaix\Http\RateLimit;

use Uaix\Support\SafeNativeCall;

final class NativeRateLimitFilesystem implements RateLimitFilesystem
{
    /** @phpstan-impure */
    public function isDirectory(string $path): bool
    {
        return is_dir($path);
    }

    public function makeDirectory(string $path, int $permissions, bool $recursive): bool
    {
        return SafeNativeCall::makeDirectory($path, $permissions, $recursive);
    }

    /** @return resource|false */
    public function openFile(string $path, string $mode)
    {
        return SafeNativeCall::openFile($path, $mode);
    }

    /** @param int<0, 7> $operation */
    public function lockFile(mixed $handle, int $operation): bool
    {
        return flock($handle, $operation);
    }

    public function isFile(string $path): bool
    {
        return is_file($path);
    }

    public function fileContents(string $path): string|false
    {
        return SafeNativeCall::fileContents($path);
    }

    public function writeFile(mixed $handle, string $contents): int|false
    {
        return fwrite($handle, $contents);
    }

    public function flushFile(mixed $handle): bool
    {
        return fflush($handle);
    }

    public function synchronizeFile(mixed $handle): bool
    {
        return function_exists('fsync') && fsync($handle);
    }

    public function closeFile(mixed $handle): void
    {
        fclose($handle);
    }

    public function deleteFile(string $path): bool
    {
        return SafeNativeCall::deleteFile($path);
    }

    public function replaceFile(string $source, string $destination): bool
    {
        return SafeNativeCall::replaceFile($source, $destination);
    }
}
