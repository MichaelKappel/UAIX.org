<?php

declare(strict_types=1);

namespace Uaix\Http;

use InvalidArgumentException;

enum HttpMethod: string
{
    case Delete = 'DELETE';
    case Get = 'GET';
    case Head = 'HEAD';
    case Options = 'OPTIONS';
    case Patch = 'PATCH';
    case Post = 'POST';
    case Put = 'PUT';

    public static function fromInput(string $method): self
    {
        $candidate = self::tryFrom(strtoupper(trim($method)));

        if ($candidate === null) {
            throw new InvalidArgumentException('Unsupported HTTP route method.');
        }

        return $candidate;
    }
}
