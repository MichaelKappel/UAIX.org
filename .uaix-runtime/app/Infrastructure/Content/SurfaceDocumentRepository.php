<?php

declare(strict_types=1);

namespace Uaix\Infrastructure\Content;

use InvalidArgumentException;
use JsonException;
use Uaix\Exception\ContentException;
use Uaix\Support\SafeNativeCall;

/**
 * Loads integrity-bound JSON documents used by native shortcode surfaces.
 */
final class SurfaceDocumentRepository
{
    /** @var array<string, array{bytes: int, maximum_bytes: int, sha256: string}> */
    private array $integrity = [];

    /** @var array<string, array<string, mixed>> */
    private array $documentCache = [];

    public function __construct(
        private readonly string $apiDataDirectory,
        private readonly string $wizardDataDirectory,
        private readonly string $surfaceDataDirectory
    ) {
        if (!is_dir($this->apiDataDirectory)) {
            throw new InvalidArgumentException('The content-surface service requires the prebuilt API data directory.');
        }
        if (!is_dir($this->wizardDataDirectory)) {
            throw new InvalidArgumentException('The content-surface service requires the Wizard data directory.');
        }
        if (!is_dir($this->surfaceDataDirectory)) {
            throw new InvalidArgumentException('The content-surface service requires its integrity data directory.');
        }

        $manifestPath = $this->surfaceDataDirectory . DIRECTORY_SEPARATOR . 'manifest.json';
        $manifest = $this->decodeObject($this->readBoundedFile($manifestPath, 65536), $manifestPath);
        if ($this->stringValue($manifest['schema'] ?? null) !== 'uaix.native-content-surfaces.v1') {
            throw new ContentException('Unsupported native content-surface manifest.');
        }

        $files = $this->objectValue($manifest['files'] ?? null);
        foreach ($files as $key => $metadataValue) {
            if (preg_match('#^(?:api|wizard)/[a-z0-9.-]+\.json$#D', $key) !== 1) {
                throw new ContentException('The content-surface manifest contains an unsafe file key.');
            }
            $metadata = $this->objectValue($metadataValue);
            $bytes = $metadata['bytes'] ?? null;
            $maximumBytes = $metadata['maximum_bytes'] ?? null;
            $sha256 = $this->stringValue($metadata['sha256'] ?? null);
            if (
                !is_int($bytes)
                || !is_int($maximumBytes)
                || $bytes < 2
                || $maximumBytes < $bytes
                || $maximumBytes > 2097152
                || preg_match('/^[a-f0-9]{64}$/D', $sha256) !== 1
            ) {
                throw new ContentException('The content-surface manifest contains invalid integrity metadata.');
            }
            $this->integrity[$key] = [
                'bytes' => $bytes,
                'maximum_bytes' => $maximumBytes,
                'sha256' => $sha256,
            ];
        }

        if ($this->integrity === []) {
            throw new ContentException('The content-surface integrity manifest is empty.');
        }
    }

    /** @return array<string, mixed> */
    public function document(string $key): array
    {
        if (isset($this->documentCache[$key])) {
            return $this->documentCache[$key];
        }
        $integrity = $this->integrity[$key] ?? null;
        if ($integrity === null) {
            throw new ContentException(
                sprintf('No integrity metadata is published for content-surface data: %s.', $key)
            );
        }
        $path = $this->pathForKey($key);
        $size = SafeNativeCall::fileSize($path);
        if (!is_int($size) || $size !== $integrity['bytes'] || $size > $integrity['maximum_bytes']) {
            throw new ContentException(sprintf('Content-surface data size verification failed: %s.', $key));
        }
        $contents = $this->readBoundedFile($path, $integrity['maximum_bytes']);
        if (!hash_equals($integrity['sha256'], hash('sha256', $contents))) {
            throw new ContentException(sprintf('Content-surface data hash verification failed: %s.', $key));
        }

        return $this->documentCache[$key] = $this->decodeObject($contents, $path);
    }

    private function pathForKey(string $key): string
    {
        if (str_starts_with($key, 'api/')) {
            return $this->apiDataDirectory . DIRECTORY_SEPARATOR . substr($key, 4);
        }
        if (str_starts_with($key, 'wizard/')) {
            return $this->wizardDataDirectory . DIRECTORY_SEPARATOR . substr($key, 7);
        }

        throw new ContentException('Content-surface data key has no allowed directory mapping.');
    }

    private function readBoundedFile(string $path, int $maximumBytes): string
    {
        $size = SafeNativeCall::fileSize($path);
        if (!is_int($size) || $size < 2 || $size > $maximumBytes) {
            throw new ContentException(
                sprintf('Content-surface file is missing or outside its size bound: %s.', $path)
            );
        }
        $contents = SafeNativeCall::fileContents($path);
        if (!is_string($contents) || strlen($contents) !== $size) {
            throw new ContentException(sprintf('Unable to read the complete content-surface file: %s.', $path));
        }

        return $contents;
    }

    /** @return array<string, mixed> */
    private function decodeObject(string $contents, string $path): array
    {
        try {
            $decoded = json_decode($contents, true, 128, JSON_THROW_ON_ERROR);
        } catch (JsonException $exception) {
            throw new ContentException(sprintf('Invalid content-surface JSON: %s.', $path), 0, $exception);
        }
        if (!is_array($decoded) || array_is_list($decoded)) {
            throw new ContentException(sprintf('Expected a JSON object in content-surface data: %s.', $path));
        }

        $object = [];
        foreach ($decoded as $key => $value) {
            if (!is_string($key)) {
                throw new ContentException(sprintf('Expected string object keys in content-surface data: %s.', $path));
            }
            $object[$key] = $value;
        }

        return $object;
    }

    /** @return array<string, mixed> */
    private function objectValue(mixed $value): array
    {
        if (!is_array($value) || array_is_list($value)) {
            throw new ContentException('Expected an object in checked-in content-surface data.');
        }

        $object = [];
        foreach ($value as $key => $entry) {
            if (!is_string($key)) {
                throw new ContentException('Expected string keys in checked-in content-surface data.');
            }
            $object[$key] = $entry;
        }

        return $object;
    }

    private function stringValue(mixed $value): string
    {
        if ($value === null) {
            return '';
        }
        if (!is_string($value) && !is_int($value) && !is_float($value)) {
            throw new ContentException('Expected a scalar string value in checked-in content-surface data.');
        }

        return (string) $value;
    }
}
