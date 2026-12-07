<?php

declare(strict_types=1);

namespace Uaix\Domain\Api;

use DateTimeImmutable;

final class FrozenClock implements Clock
{
    public function __construct(private readonly DateTimeImmutable $instant)
    {
    }

    public function now(): DateTimeImmutable
    {
        return $this->instant;
    }
}
