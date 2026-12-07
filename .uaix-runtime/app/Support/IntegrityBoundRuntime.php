<?php

declare(strict_types=1);

namespace Uaix\Support;

use Uaix\Exception\ArtifactException;

/**
 * Reads generated runtime JSON through a path, size, and SHA-256 boundary.
 *
 * The canonical migration JSON remains outside this directory. Runtime indexes
 * are self-checksummed and every data file referenced by an index is verified
 * before decoding, so partial builds and corrupt shards fail closed.
 */
final class IntegrityBoundRuntime
{
    public function __construct(private readonly string $directory)
    {
        if (trim($directory) === '') {
            throw new ArtifactException('Generated content runtime directory must not be empty.');
        }
    }

    /**
     * @return array<string, mixed>
     */
    public function readIndex(string $relativePath, string $expectedSchema, int $maximumBytes): array
    {
        $document = $this->readDocument($relativePath, $expectedSchema, $maximumBytes);
        $payload = Json::object($document['payload'] ?? null);
        $expectedHash = $document['payload_sha256'] ?? null;
        if ($payload === null || !is_string($expectedHash) || preg_match('/\A[a-f0-9]{64}\z/D', $expectedHash) !== 1) {
            throw new ArtifactException(sprintf(
                'Generated runtime index integrity metadata is invalid: %s',
                $relativePath
            ));
        }

        $actualHash = hash('sha256', Json::encode($payload));
        if (!hash_equals($expectedHash, $actualHash)) {
            throw new ArtifactException(sprintf('Generated runtime index integrity mismatch: %s', $relativePath));
        }

        return $payload;
    }

    /**
     * @return array<string, mixed>
     */
    public function readDocument(string $relativePath, string $expectedSchema, int $maximumBytes): array
    {
        $document = Json::decodeObject(
            $this->readBounded($relativePath, $maximumBytes),
            $this->displayPath($relativePath)
        );
        if (($document['schema'] ?? null) !== $expectedSchema) {
            throw new ArtifactException(sprintf('Generated runtime document schema mismatch: %s', $relativePath));
        }

        return $document;
    }

    /**
     * @return array<string, mixed>
     */
    public function readObject(
        string $relativePath,
        string $expectedHash,
        int $expectedBytes,
        int $maximumBytes
    ): array {
        if (preg_match('/\A[a-f0-9]{64}\z/D', $expectedHash) !== 1) {
            throw new ArtifactException(sprintf('Generated runtime SHA-256 is invalid: %s', $relativePath));
        }
        if ($expectedBytes < 2 || $expectedBytes > $maximumBytes) {
            throw new ArtifactException(sprintf('Generated runtime byte boundary is invalid: %s', $relativePath));
        }

        $contents = $this->readBounded($relativePath, $maximumBytes, $expectedBytes);
        if (!hash_equals($expectedHash, hash('sha256', $contents))) {
            throw new ArtifactException(sprintf('Generated runtime file integrity mismatch: %s', $relativePath));
        }

        return Json::decodeObject($contents, $this->displayPath($relativePath));
    }

    /**
     * Verify a generated file without loading it into PHP memory.
     *
     * Readiness uses this for the locale metadata packs: their bytes remain
     * integrity-bound to the generated indexes, but their JSON is decoded only
     * when a request actually selects that locale.
     */
    public function verifyFile(
        string $relativePath,
        string $expectedHash,
        int $expectedBytes,
        int $maximumBytes
    ): void {
        if (preg_match('/\A[a-f0-9]{64}\z/D', $expectedHash) !== 1) {
            throw new ArtifactException(sprintf('Generated runtime SHA-256 is invalid: %s', $relativePath));
        }
        if ($expectedBytes < 2 || $expectedBytes > $maximumBytes) {
            throw new ArtifactException(sprintf('Generated runtime byte boundary is invalid: %s', $relativePath));
        }

        $path = $this->resolve($relativePath);
        if (SafeNativeCall::fileSize($path) !== $expectedBytes) {
            throw new ArtifactException(sprintf('Generated runtime file size mismatch: %s', $relativePath));
        }
        $actualHash = SafeNativeCall::fileHash('sha256', $path);
        if (!is_string($actualHash) || !hash_equals($expectedHash, $actualHash)) {
            throw new ArtifactException(sprintf('Generated runtime file integrity mismatch: %s', $relativePath));
        }
        if (SafeNativeCall::fileSize($path) !== $expectedBytes) {
            throw new ArtifactException(sprintf('Generated runtime file changed while hashing: %s', $relativePath));
        }
    }

    private function readBounded(string $relativePath, int $maximumBytes, ?int $expectedBytes = null): string
    {
        if ($maximumBytes < 2) {
            throw new ArtifactException('Generated runtime byte limit must be positive.');
        }

        $path = $this->resolve($relativePath);
        $size = SafeNativeCall::fileSize($path);
        if ($size === false) {
            throw new ArtifactException(sprintf('Unable to inspect generated runtime file: %s', $relativePath));
        }
        if ($size > $maximumBytes || ($expectedBytes !== null && $size !== $expectedBytes)) {
            throw new ArtifactException(sprintf('Generated runtime file size mismatch: %s', $relativePath));
        }

        $contents = SafeNativeCall::fileContents($path);
        if ($contents === false) {
            throw new ArtifactException(sprintf('Unable to read generated runtime file: %s', $relativePath));
        }
        if (strlen($contents) !== $size) {
            throw new ArtifactException(sprintf('Generated runtime file changed while reading: %s', $relativePath));
        }

        return $contents;
    }

    private function resolve(string $relativePath): string
    {
        if (
            $relativePath === ''
            || str_contains($relativePath, '\\')
            || str_starts_with($relativePath, '/')
            || preg_match('/\A[A-Za-z]:/', $relativePath) === 1
        ) {
            throw new ArtifactException(sprintf('Unsafe generated runtime path: %s', $relativePath));
        }

        $segments = explode('/', $relativePath);
        if (in_array('', $segments, true) || in_array('.', $segments, true) || in_array('..', $segments, true)) {
            throw new ArtifactException(sprintf('Unsafe generated runtime path: %s', $relativePath));
        }

        $root = realpath($this->directory);
        if ($root === false || !is_dir($root)) {
            throw new ArtifactException(sprintf('Generated content runtime is unavailable: %s', $this->directory));
        }
        $candidate = $root . DIRECTORY_SEPARATOR . implode(DIRECTORY_SEPARATOR, $segments);
        $resolved = realpath($candidate);
        if ($resolved === false || !is_file($resolved) || is_link($candidate)) {
            throw new ArtifactException(sprintf('Generated runtime file is unavailable: %s', $relativePath));
        }

        $rootPrefix = rtrim($root, DIRECTORY_SEPARATOR) . DIRECTORY_SEPARATOR;
        $comparisonRoot = PHP_OS_FAMILY === 'Windows' ? strtolower($rootPrefix) : $rootPrefix;
        $comparisonPath = PHP_OS_FAMILY === 'Windows' ? strtolower($resolved) : $resolved;
        if (!str_starts_with($comparisonPath, $comparisonRoot)) {
            throw new ArtifactException(sprintf('Generated runtime path escaped its root: %s', $relativePath));
        }

        return $resolved;
    }

    private function displayPath(string $relativePath): string
    {
        return rtrim($this->directory, '/\\')
            . DIRECTORY_SEPARATOR
            . str_replace('/', DIRECTORY_SEPARATOR, $relativePath);
    }
}
