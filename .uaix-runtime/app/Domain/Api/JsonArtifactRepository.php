<?php

declare(strict_types=1);

namespace Uaix\Domain\Api;

use InvalidArgumentException;
use Uaix\Exception\ArtifactException;
use Uaix\Support\Json;

final class JsonArtifactRepository implements ArtifactRepository
{
    /** @var array<string, string> */
    private const DOCUMENTS = [
        'adoption-kit' => 'adoption-kit.json',
        'catalog' => 'catalog.json',
        'conformance-levels' => 'conformance-levels.json',
        'conformance-pack' => 'conformance-pack.json',
        'discovery' => 'discovery.json',
        'error-registry' => 'error-registry.json',
        'examples' => 'examples.json',
        'field-registry' => 'field-registry.json',
        'manifest' => '../manifest.json',
        'modules' => 'modules.json',
        'openapi' => 'openapi.json',
        'registry' => 'registry.json',
        'roadmap' => 'roadmap.json',
        'schemas' => 'schemas.json',
        'status' => 'status.json',
        'transport-bindings' => 'transport-bindings.json',
        'trust-channels' => 'trust-channels.json',
    ];

    /** @var array<string, array<string, mixed>> */
    private array $documents = [];

    /** @var array<string, mixed>|null */
    private ?array $lookup = null;

    public function __construct(private readonly string $dataRoot)
    {
        if (!is_dir($this->dataRoot . '/prebuilt')) {
            throw new InvalidArgumentException('The UAIX API data root does not contain prebuilt artifacts.');
        }
    }

    /** @return array<string, mixed> */
    public function document(string $name): array
    {
        if (!isset(self::DOCUMENTS[$name])) {
            throw new InvalidArgumentException(sprintf('Unknown UAIX API artifact document: %s', $name));
        }
        if (!isset($this->documents[$name])) {
            $this->documents[$name] = Json::readObject(
                $this->dataRoot . '/prebuilt/' . self::DOCUMENTS[$name]
            );
        }

        return $this->documents[$name];
    }

    /** @return array<string, mixed>|null */
    public function schema(string $identifier): ?array
    {
        return $this->detail('schemas', $identifier);
    }

    /** @return array<string, mixed>|null */
    public function example(string $identifier): ?array
    {
        return $this->detail('examples', $identifier);
    }

    /** @return array<string, mixed>|null */
    public function registryEntry(string $identifier): ?array
    {
        $registryLookup = Json::objectOrEmpty($this->lookup()['registry'] ?? null);
        $index = $registryLookup[strtolower(trim($identifier))] ?? null;
        if (!is_int($index)) {
            return null;
        }
        $entries = $this->document('registry')['entries'] ?? [];
        $entry = is_array($entries) ? ($entries[$index] ?? null) : null;

        return Json::object($entry);
    }

    /** @param array<mixed> $message */
    public function profileIdentifier(array $message): string
    {
        $discriminators = Json::objectOrEmpty($this->lookup()['profile_discriminators'] ?? null);
        foreach ($discriminators as $identifier => $field) {
            if (!is_string($field)) {
                continue;
            }
            $value = $message[$field] ?? null;
            if (!is_string($value)) {
                continue;
            }
            $declared = strtolower(trim($value));
            if ($declared !== '' && $declared === $identifier) {
                return $identifier;
            }
        }

        $fields = [];
        foreach ($discriminators as $field) {
            if (is_string($field) && !in_array($field, $fields, true)) {
                $fields[] = $field;
            }
        }
        foreach ($fields as $field) {
            $value = $message[$field] ?? null;
            if (!is_string($value)) {
                continue;
            }
            $declared = strtolower(trim($value));
            if ($declared !== '') {
                return $declared;
            }
        }

        return '';
    }

    /** @return array<string, mixed>|null */
    private function detail(string $kind, string $identifier): ?array
    {
        $identifier = strtolower(trim($identifier));
        if (preg_match('/^[a-z0-9._-]+$/D', $identifier) !== 1) {
            return null;
        }
        $kindLookup = Json::objectOrEmpty($this->lookup()[$kind] ?? null);
        $relative = $kindLookup[$identifier] ?? null;
        if (
            !is_string($relative)
            || preg_match('#^records/(schemas|examples)/[A-Za-z0-9._-]+\.json$#D', $relative) !== 1
        ) {
            return null;
        }
        $cacheKey = $kind . ':' . $identifier;
        if (!isset($this->documents[$cacheKey])) {
            $file = $this->dataRoot . '/prebuilt/' . str_replace('/', DIRECTORY_SEPARATOR, $relative);
            if (!is_file($file)) {
                throw new ArtifactException(sprintf('Indexed UAIX API record is missing: %s', $relative));
            }
            $this->documents[$cacheKey] = Json::readObject($file);
        }

        return $this->documents[$cacheKey];
    }

    /** @return array<string, mixed> */
    private function lookup(): array
    {
        if ($this->lookup === null) {
            $this->lookup = Json::readObject($this->dataRoot . '/prebuilt/lookup.json');
        }

        return $this->lookup;
    }
}
