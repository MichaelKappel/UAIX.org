<?php

declare(strict_types=1);

namespace Uaix\Domain\Api\Validation;

interface ValidationPolicy
{
    /**
     * @param array<mixed> $message
     * @return list<array<string, string>>
     */
    public function validate(array $message, string $profile): array;
}
