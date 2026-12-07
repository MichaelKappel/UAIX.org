<?php

declare(strict_types=1);

namespace Uaix\Support;

use Closure;
use ErrorException;

/**
 * Executes warning-prone PHP functions without relying on the error-control
 * operator. Warnings become an explicit false result for the caller to handle.
 */
final class SafeNativeCall
{
    public static function fileContents(string $path): string|false
    {
        return self::attempt(static fn (): string|false => file_get_contents($path));
    }

    public static function fileSize(string $path): int|false
    {
        return self::attempt(static fn (): int|false => filesize($path));
    }

    public static function fileHash(string $algorithm, string $path): string|false
    {
        return self::attempt(static fn (): string|false => hash_file($algorithm, $path));
    }

    public static function makeDirectory(string $directory, int $permissions, bool $recursive): bool
    {
        return self::attempt(static fn (): bool => mkdir($directory, $permissions, $recursive));
    }

    /** @return resource|false */
    public static function openFile(string $path, string $mode)
    {
        return self::attempt(static fn () => fopen($path, $mode));
    }

    public static function regexMatch(string $pattern, string $subject): int|false
    {
        return self::attempt(static fn (): int|false => preg_match($pattern, $subject));
    }

    public static function replaceFile(string $source, string $destination): bool
    {
        return self::attempt(static fn (): bool => rename($source, $destination));
    }

    public static function deleteFile(string $path): bool
    {
        return self::attempt(static fn (): bool => unlink($path));
    }

    /**
     * @template T
     * @param Closure(): T $operation
     * @return T|false
     */
    private static function attempt(Closure $operation): mixed
    {
        set_error_handler(
            static function (int $severity, string $message, string $file, int $line): never {
                throw new ErrorException($message, 0, $severity, $file, $line);
            },
            E_WARNING
        );

        try {
            return $operation();
        } catch (ErrorException) {
            return false;
        } finally {
            restore_error_handler();
        }
    }
}
