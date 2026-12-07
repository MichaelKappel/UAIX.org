<?php

declare(strict_types=1);

namespace Uaix\Domain\Api;

use DateTimeImmutable;

interface Clock
{
    public function now(): DateTimeImmutable;
}
