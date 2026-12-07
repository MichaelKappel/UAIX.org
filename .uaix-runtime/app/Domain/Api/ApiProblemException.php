<?php

declare(strict_types=1);

namespace Uaix\Domain\Api;

use Uaix\Exception\UaixException;

final class ApiProblemException extends UaixException
{
    /**
     * @param array<string, mixed> $extensions
     * @param array<string, string> $headers
     */
    public function __construct(
        public readonly int $status,
        public readonly string $uaixCode,
        public readonly string $category,
        public readonly string $problemTitle,
        public readonly string $detail,
        public readonly bool $retryable = false,
        public readonly array $extensions = [],
        public readonly array $headers = []
    ) {
        parent::__construct($detail, $status);
    }
}
