<?php

declare(strict_types=1);

namespace Uaix\Domain\Api;

final class HashIdGenerator implements IdGenerator
{
    public function __construct(private readonly string $domain = 'uaix-native-api-v1')
    {
    }

    public function generate(string $prefix, string $seed): string
    {
        $safePrefix = trim((string) preg_replace('/[^A-Za-z0-9._-]+/', '-', $prefix), '-.');
        $safePrefix = $safePrefix === '' ? 'id' : $safePrefix;

        return $safePrefix . '-' . substr(hash('sha256', $this->domain . '|' . $seed), 0, 16);
    }
}
