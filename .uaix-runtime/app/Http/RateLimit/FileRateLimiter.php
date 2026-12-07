<?php

declare(strict_types=1);

namespace Uaix\Http\RateLimit;

use JsonException;
use stdClass;
use Uaix\Domain\Api\Clock;
use Uaix\Exception\StorageException;
use Uaix\Support\Json;

final class FileRateLimiter
{
    private const MAX_STATE_ENTRIES = 10_000;

    private readonly RateLimitFilesystem $filesystem;

    public function __construct(
        private readonly string $stateFile,
        private readonly Clock $clock,
        ?RateLimitFilesystem $filesystem = null
    ) {
        $this->filesystem = $filesystem ?? new NativeRateLimitFilesystem();
    }

    public function consume(string $key, int $limit, int $windowSeconds): RateLimitDecision
    {
        if ($limit < 1 || $windowSeconds < 1) {
            throw new StorageException('Rate limit and window must be positive.');
        }
        $directory = dirname($this->stateFile);
        if (
            !$this->filesystem->isDirectory($directory)
            && !$this->filesystem->makeDirectory($directory, 0770, true)
            && !$this->filesystem->isDirectory($directory)
        ) {
            throw new StorageException('Unable to create the API rate-limit state directory.');
        }
        $lockHandle = $this->filesystem->openFile($this->stateFile . '.lock', 'c+b');
        if ($lockHandle === false) {
            throw new StorageException('Unable to open the API rate-limit lock file.');
        }
        try {
            if (!$this->filesystem->lockFile($lockHandle, LOCK_EX)) {
                throw new StorageException('Unable to lock the API rate-limit state file.');
            }
            $raw = $this->filesystem->isFile($this->stateFile)
                ? $this->filesystem->fileContents($this->stateFile)
                : '';
            if (!is_string($raw)) {
                throw new StorageException('Unable to read the API rate-limit state file.');
            }
            $state = $this->decodeState($raw);
            $now = $this->clock->now()->getTimestamp();
            foreach ($state as $hash => $entry) {
                if ($entry['reset_at'] < $now - $windowSeconds) {
                    unset($state[$hash]);
                }
            }
            $hash = hash('sha256', $key);
            $entry = $state[$hash] ?? ['count' => 0, 'reset_at' => 0];
            $resetAt = $entry['reset_at'];
            $count = $entry['count'];
            if ($resetAt <= $now) {
                $resetAt = $now + $windowSeconds;
                $count = 0;
            }
            $allowed = $count < $limit;
            if ($allowed) {
                ++$count;
            }
            $state[$hash] = ['count' => $count, 'reset_at' => $resetAt];
            if (count($state) > self::MAX_STATE_ENTRIES) {
                $currentEntry = $state[$hash];
                unset($state[$hash]);
                uasort(
                    $state,
                    static fn (array $left, array $right): int =>
                        ((int) $left['reset_at']) <=> ((int) $right['reset_at'])
                );
                $state = array_slice($state, -(self::MAX_STATE_ENTRIES - 1), null, true);
                $state[$hash] = $currentEntry;
            }
            $this->persistState(Json::encode($state));

            return new RateLimitDecision(
                $allowed,
                $limit,
                max(0, $limit - $count),
                $resetAt,
                $allowed ? 0 : max(1, $resetAt - $now)
            );
        } finally {
            $this->filesystem->lockFile($lockHandle, LOCK_UN);
            $this->filesystem->closeFile($lockHandle);
        }
    }

    private function persistState(string $encoded): void
    {
        $temporary = $this->stateFile . '.tmp-' . bin2hex(random_bytes(16));
        $handle = $this->filesystem->openFile($temporary, 'x+b');
        if ($handle === false) {
            throw new StorageException('Unable to create a temporary API rate-limit state file.');
        }

        $complete = false;
        try {
            $remaining = $encoded;
            while ($remaining !== '') {
                $written = $this->filesystem->writeFile($handle, $remaining);
                if (!is_int($written) || $written < 1) {
                    throw new StorageException('Unable to write the complete API rate-limit state.');
                }
                $remaining = substr($remaining, $written);
            }
            if (!$this->filesystem->flushFile($handle)) {
                throw new StorageException('Unable to flush the API rate-limit state.');
            }
            if (!$this->filesystem->synchronizeFile($handle)) {
                throw new StorageException('Unable to synchronize the API rate-limit state.');
            }
            $complete = true;
        } finally {
            $this->filesystem->closeFile($handle);
            if (!$complete && $this->filesystem->isFile($temporary)) {
                $this->filesystem->deleteFile($temporary);
            }
        }

        if (!$this->filesystem->replaceFile($temporary, $this->stateFile)) {
            $this->filesystem->deleteFile($temporary);
            throw new StorageException('Unable to atomically replace the API rate-limit state.');
        }
    }

    /** @return array<string, array<string, int>> */
    private function decodeState(string $raw): array
    {
        if (trim($raw) === '') {
            return [];
        }

        try {
            $decoded = json_decode($raw, false, 512, JSON_THROW_ON_ERROR);
        } catch (JsonException $exception) {
            throw new StorageException(
                'Invalid API rate-limit state file.',
                previous: $exception
            );
        }
        if (!$decoded instanceof stdClass) {
            throw new StorageException('Invalid API rate-limit state file.');
        }

        $state = [];
        foreach (get_object_vars($decoded) as $hash => $value) {
            if (
                !is_string($hash)
                || preg_match('/^[a-f0-9]{64}$/D', $hash) !== 1
                || !$value instanceof stdClass
            ) {
                throw new StorageException('Invalid API rate-limit state file.');
            }
            $entry = get_object_vars($value);
            $count = $entry['count'] ?? null;
            $resetAt = $entry['reset_at'] ?? null;
            if (
                !is_int($count)
                || $count < 0
                || !is_int($resetAt)
                || $resetAt < 0
            ) {
                throw new StorageException('Invalid API rate-limit state file.');
            }
            $state[$hash] = ['count' => $count, 'reset_at' => $resetAt];
        }

        return $state;
    }
}
