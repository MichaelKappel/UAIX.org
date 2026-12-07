<?php

declare(strict_types=1);

namespace Uaix\Support;

final class Escaper
{
    public static function html(string|int|float|null $value): string
    {
        return htmlspecialchars((string) $value, ENT_QUOTES | ENT_SUBSTITUTE | ENT_HTML5, 'UTF-8');
    }

    public static function attribute(string|int|float|null $value): string
    {
        return self::html($value);
    }

    public static function jsonForHtml(mixed $value): string
    {
        return json_encode(
            $value,
            JSON_HEX_TAG
                | JSON_HEX_AMP
                | JSON_HEX_APOS
                | JSON_HEX_QUOT
                | JSON_UNESCAPED_SLASHES
                | JSON_UNESCAPED_UNICODE
                | JSON_THROW_ON_ERROR
        );
    }
}
