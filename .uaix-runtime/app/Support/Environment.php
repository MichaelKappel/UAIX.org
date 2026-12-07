<?php

declare(strict_types=1);

namespace Uaix\Support;

final class Environment
{
    public static function string(string $name, string $default = ''): string
    {
        $value = getenv($name);

        return $value === false ? $default : trim($value);
    }

    public static function boolean(string $name, bool $default = false): bool
    {
        $value = getenv($name);
        if ($value === false || trim($value) === '') {
            return $default;
        }

        $normalized = strtolower(trim($value));
        if (in_array($normalized, ['1', 'true', 'yes', 'on'], true)) {
            return true;
        }
        if (in_array($normalized, ['0', 'false', 'no', 'off'], true)) {
            return false;
        }

        return $default;
    }

    /**
     * @return list<string>
     */
    public static function commaSeparated(string $name): array
    {
        $value = self::string($name);
        if ($value === '') {
            return [];
        }

        return array_values(
            array_filter(
                array_map('trim', explode(',', $value)),
                static fn (string $item): bool => $item !== ''
            )
        );
    }
}
