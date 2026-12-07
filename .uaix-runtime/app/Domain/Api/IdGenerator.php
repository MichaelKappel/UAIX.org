<?php

declare(strict_types=1);

namespace Uaix\Domain\Api;

interface IdGenerator
{
    public function generate(string $prefix, string $seed): string;
}
