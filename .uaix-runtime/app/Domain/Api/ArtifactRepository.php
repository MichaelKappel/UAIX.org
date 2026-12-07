<?php

declare(strict_types=1);

namespace Uaix\Domain\Api;

interface ArtifactRepository
{
    /** @return array<string, mixed> */
    public function document(string $name): array;

    /** @return array<string, mixed>|null */
    public function schema(string $identifier): ?array;

    /** @return array<string, mixed>|null */
    public function example(string $identifier): ?array;

    /** @return array<string, mixed>|null */
    public function registryEntry(string $identifier): ?array;

    /** @param array<mixed> $message */
    public function profileIdentifier(array $message): string;
}
