<?php

declare(strict_types=1);

namespace Uaix\Support;

use JsonException;
use Uaix\Exception\ArtifactException;

final class Json
{
    /**
     * @return array<string, mixed>
     */
    public static function readObject(string $path): array
    {
        $contents = SafeNativeCall::fileContents($path);
        if ($contents === false) {
            throw new ArtifactException(sprintf('Unable to read JSON file: %s', $path));
        }

        return self::decodeObject($contents, $path);
    }

    /**
     * @return array<string, mixed>
     */
    public static function decodeObject(string $contents, string $source): array
    {

        try {
            $value = json_decode($contents, true, 128, JSON_THROW_ON_ERROR);
        } catch (JsonException $exception) {
            throw new ArtifactException(
                sprintf('Invalid JSON in %s: %s', $source, $exception->getMessage()),
                previous: $exception
            );
        }

        $object = self::object($value);
        if ($object === null) {
            throw new ArtifactException(sprintf('Expected a JSON object in: %s', $source));
        }

        return $object;
    }

    /**
     * Narrows a decoded JSON value to an object without trusting its keys.
     * Empty JSON objects and arrays are indistinguishable after associative
     * decoding, so an empty array is accepted as an empty object.
     *
     * @return array<string, mixed>|null
     */
    public static function object(mixed $value): ?array
    {
        if (!is_array($value)) {
            return null;
        }

        $object = [];
        foreach ($value as $key => $item) {
            if (!is_string($key)) {
                return null;
            }
            $object[$key] = $item;
        }

        return $object;
    }

    /** @return array<string, mixed> */
    public static function objectOrEmpty(mixed $value): array
    {
        return self::object($value) ?? [];
    }

    /** @return list<mixed>|null */
    public static function list(mixed $value): ?array
    {
        return is_array($value) && array_is_list($value) ? $value : null;
    }

    public static function encode(mixed $value, bool $pretty = false): string
    {
        return json_encode(
            $value,
            JSON_UNESCAPED_SLASHES
                | JSON_UNESCAPED_UNICODE
                | JSON_PRESERVE_ZERO_FRACTION
                | JSON_THROW_ON_ERROR
                | ($pretty ? JSON_PRETTY_PRINT : 0)
        );
    }
}
