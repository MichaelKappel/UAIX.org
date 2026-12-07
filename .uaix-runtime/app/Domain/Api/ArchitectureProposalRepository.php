<?php

declare(strict_types=1);

namespace Uaix\Domain\Api;

use JsonException;
use Uaix\Exception\ArtifactException;
use Uaix\Support\Json;
use Uaix\Support\SafeNativeCall;

/** Separate, explicitly selected proposal publication; never a stable schema registry. */
final class ArchitectureProposalRepository
{
    private const INDEXES = [
        'index-core.json', 'index-reliability.json', 'index-memory-access.json', 'index-publication.json',
    ];
    private const MAX_BYTES = 16777216;
    private const BASE = 'https://uaix.org/wp-json/uaix/v1/architecture-proposals';

    /** @var array<string, mixed>|null */
    private ?array $catalog = null;

    /** @var array<string, string> */
    private array $filesById = [];

    public function __construct(private readonly string $directory)
    {
    }

    /** @return array<string, mixed> */
    public function catalog(): array
    {
        if ($this->catalog !== null) {
            return $this->catalog;
        }
        $artifacts = [];
        $issues = [];
        $seen = [];
        foreach (self::INDEXES as $index) {
            $entries = $this->decode($this->read($index), $index);
            if (!is_array($entries) || !array_is_list($entries) || count($entries) > 256) {
                throw new ArtifactException('Invalid architecture proposal index: ' . $index);
            }
            foreach ($entries as $entry) {
                $entry = $this->descriptor($entry);
                if ($entry === null) {
                    $issues[] = ['code' => 'invalid_proposal_descriptor', 'index' => $index];
                    continue;
                }
                $id = $entry['id'];
                if (isset($seen[$id])) {
                    $issues[] = ['code' => 'duplicate_proposal_descriptor', 'id' => $id];
                    continue;
                }
                $bytes = $this->read($entry['file']);
                $record = $this->decode($bytes, $entry['file']);
                if ($entry['status'] === 'VERIFIED-BY-TEST' && !$this->validEvidence($record)) {
                    $issues[] = ['code' => 'invalid_scoped_proposal_evidence', 'id' => $id];
                    continue;
                }
                $seen[$id] = true;
                $this->filesById[$id] = $entry['file'];
                $artifacts[] = [...$entry, 'route_url' => self::BASE . '/' . $id,
                    'source_sha256' => hash('sha256', $bytes), 'source_byte_length' => strlen($bytes),
                    'digest_scope' => 'Exact UTF-8 source bytes, also served without JSON reserialization.'];
            }
        }
        $this->catalog = ['profile' => 'uaix.architecture-proposals.catalog.v0.1', 'status' => 'PROPOSED',
            'route_url' => self::BASE,
            'public_page_url' => 'https://uaix.org/en-us/specification/architecture-proposals/',
            'support_boundary' => 'Separate proposed schemas and local reference records. Receipt shape checks '
                . 'do not rerun tests, grant authority, establish deployment or prove independent interoperability.',
            'artifacts' => $artifacts, 'issues' => $issues];

        return $this->catalog;
    }

    /** Exact bytes preserve empty objects, lists, numeric representations and nested schema keywords. */
    public function artifact(string $identifier): ?string
    {
        if (preg_match('/^[a-z0-9][a-z0-9-]{0,127}$/D', $identifier) !== 1) {
            return null;
        }
        $this->catalog();
        $file = $this->filesById[$identifier] ?? null;

        return $file === null ? null : $this->read($file);
    }

    private function read(string $filename): string
    {
        if (preg_match('/^[a-z0-9][a-z0-9.-]{0,127}\.json$/D', $filename) !== 1) {
            throw new ArtifactException('Invalid architecture proposal filename.');
        }
        $root = realpath($this->directory);
        $file = $root === false ? false : realpath($root . '/' . $filename);
        if ($file === false || dirname($file) !== $root || !is_file($file)) {
            throw new ArtifactException('Architecture proposal file unavailable: ' . $filename);
        }
        $size = SafeNativeCall::fileSize($file);
        if ($size === false || $size > self::MAX_BYTES) {
            throw new ArtifactException('Architecture proposal file exceeds its read boundary.');
        }
        $bytes = SafeNativeCall::fileContents($file);
        if ($bytes === false || strlen($bytes) > self::MAX_BYTES) {
            throw new ArtifactException('Unable to read architecture proposal: ' . $filename);
        }

        return $bytes;
    }

    private function decode(string $bytes, string $source): mixed
    {
        try {
            return json_decode($bytes, true, 128, JSON_THROW_ON_ERROR);
        } catch (JsonException $exception) {
            throw new ArtifactException('Invalid architecture proposal JSON: ' . $source, previous: $exception);
        }
    }

    /**
     * @return array{
     *     id: string, file: string, kind: string, status: string, description: string, report_ids: list<string>
     * }|null
     */
    private function descriptor(mixed $value): ?array
    {
        $entry = Json::object($value);
        if ($entry === null) {
            return null;
        }
        $fields = [];
        foreach (['id', 'file', 'kind', 'status', 'description'] as $field) {
            if (!is_string($entry[$field] ?? null) || $entry[$field] === '') {
                return null;
            }
            $fields[$field] = $entry[$field];
        }
        $reports = [];
        foreach (Json::list($entry['report_ids'] ?? null) ?? [] as $report) {
            if (!is_string($report) || preg_match('/^R(?:0[1-9]|1[0-5])$/D', $report) !== 1) {
                return null;
            }
            $reports[] = $report;
        }
        if (
            preg_match('/^[a-z0-9][a-z0-9-]{0,127}$/D', $fields['id']) !== 1
            || preg_match('/^[a-z0-9][a-z0-9.-]{0,127}\.json$/D', $fields['file']) !== 1
            || (!in_array($fields['status'], ['PROPOSED', 'EXPERIMENTAL/REFERENCE'], true)
                && !($fields['status'] === 'VERIFIED-BY-TEST' && $fields['kind'] === 'evidence'))
        ) {
            return null;
        }

        return ['id' => $fields['id'], 'file' => $fields['file'], 'kind' => $fields['kind'],
            'status' => $fields['status'], 'description' => $fields['description'], 'report_ids' => $reports];
    }

    private function validEvidence(mixed $record): bool
    {
        $record = Json::object($record);
        if (
            $record === null || ($record['status'] ?? '') !== 'VERIFIED-BY-TEST'
            || ($record['result'] ?? '') !== 'PASS'
        ) {
            return false;
        }
        foreach (['observed_at_utc', 'observer', 'method'] as $field) {
            if (!is_string($record[$field] ?? null) || trim($record[$field]) === '') {
                return false;
            }
        }
        $sources = Json::list($record['source_files'] ?? null);
        $runs = Json::list($record['records'] ?? null);
        $limitations = Json::list($record['limitations'] ?? null);
        if (
            strtotime($record['observed_at_utc']) === false || $sources === null || $sources === []
            || $runs === null || $runs === [] || $limitations === null || $limitations === []
            || !is_array($record['environment'] ?? null)
        ) {
            return false;
        }
        foreach ($sources as $source) {
            if (
                !is_array($source) || !is_string($source['path'] ?? null) || !is_string($source['sha256'] ?? null)
                || preg_match('/^[a-f0-9]{64}$/D', $source['sha256']) !== 1
            ) {
                return false;
            }
        }
        foreach ($runs as $run) {
            if (
                !is_array($run) || ($run['status'] ?? '') !== 'PASS' || !is_string($run['id'] ?? null)
                || !is_array($run['command'] ?? null) || !is_array($run['result'] ?? null)
                || ($run['result']['status'] ?? '') !== 'PASS'
                || !is_string($run['stdout_sha256'] ?? null)
                || preg_match('/^[a-f0-9]{64}$/D', $run['stdout_sha256']) !== 1
            ) {
                return false;
            }
        }

        return true;
    }
}
