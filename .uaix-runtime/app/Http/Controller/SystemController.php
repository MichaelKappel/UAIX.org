<?php

declare(strict_types=1);

namespace Uaix\Http\Controller;

use Throwable;
use Uaix\Domain\Content\ContentRepository;
use Uaix\Exception\ArtifactException;
use Uaix\Http\Request;
use Uaix\Http\Response;
use Uaix\Support\IntegrityBoundRuntime;
use Uaix\Support\Json;
use Uaix\Support\SafeNativeCall;

final class SystemController
{
    private const RUNTIME_MANIFEST_SCHEMA = 'uaix.native.content-runtime-manifest.v1';

    private const CONTENT_INDEX_SCHEMA = 'uaix.native.content-runtime-index.v1';

    private const LOCALE_INDEX_SCHEMA = 'uaix.native.locale-runtime-index.v1';

    private const MAXIMUM_RUNTIME_DOCUMENT_BYTES = 2_097_152;

    /** @param array<string, mixed> $site */
    public function __construct(
        private readonly array $site,
        private readonly ?IntegrityBoundRuntime $contentRuntime = null,
        private readonly ?ContentRepository $content = null
    ) {
    }

    public function health(): Response
    {
        return Response::json([
            'status' => 'ok',
            'service' => 'uaix.org',
            'runtime' => 'native-php',
            'version' => $this->siteString('version'),
            ...$this->releaseMetadata(),
        ], headers: ['Cache-Control' => 'no-store']);
    }

    public function readiness(): Response
    {
        $checks = [
            'content' => $this->contentIsReady(),
            'navigation' => $this->documentHasEntries($this->siteString('navigation_file'), 'primary'),
            'api' => $this->documentHasEntries(
                rtrim($this->siteString('api_data_directory'), '/\\') . '/manifest.json',
                'files'
            ),
            'locales' => $this->localesAreReady(),
        ];
        if (($this->site['package_identity_required'] ?? false) === true) {
            $checks['package_identity'] = $this->siteString('package_identity_status') === 'valid';
        }
        $ready = !in_array(false, $checks, true);

        return Response::json([
            'status' => $ready ? 'ready' : 'not_ready',
            'service' => 'uaix.org',
            'runtime' => 'native-php',
            'version' => $this->siteString('version'),
            ...$this->releaseMetadata(),
            'checks' => array_map(
                static fn (bool $passed): string => $passed ? 'ok' : 'failed',
                $checks
            ),
        ], $ready ? 200 : 503, ['Cache-Control' => 'no-store']);
    }

    public function robots(): Response
    {
        $origin = rtrim($this->siteString('origin', 'https://uaix.org'), '/');

        return Response::text(
            "User-agent: *\nAllow: /\nDisallow: /healthz\nDisallow: /readyz\nDisallow: /.uai/\nDisallow: /.uaix-runtime/\nDisallow: /docs/project-types/reports/\nDisallow: /docs/project-types/report-index.json\n\nSitemap: {$origin}/sitemap.xml\n",
            headers: ['Cache-Control' => 'public, max-age=3600']
        );
    }

    public function wpJsonIndex(): Response
    {
        $origin = rtrim($this->siteString('origin', 'https://uaix.org'), '/');

        return Response::json([
            'name' => 'UAIX native compatibility API',
            'description' => 'The historical wp-json URL is retained without a WordPress runtime.',
            'url' => $origin,
            'namespaces' => ['uaix/v1', 'uai/v1'],
            'canonical_namespace' => 'uaix/v1',
            'discovery' => $origin . '/wp-json/uaix/v1/discovery',
            'openapi' => $origin . '/wp-json/uaix/v1/openapi.json',
        ], headers: ['Cache-Control' => 'public, max-age=300']);
    }

    /** @param array<string, string> $parameters */
    public function rootJsonArtifact(array $parameters): Response
    {
        $name = $parameters['name'] ?? '';
        if (preg_match('/^[a-z0-9][a-z0-9-]*$/D', $name) !== 1) {
            return Response::problem(404, 'Not Found', 'The requested public artifact does not exist.');
        }

        $publicDirectory = rtrim($this->siteString('public_directory'), '/\\');
        $path = $publicDirectory . DIRECTORY_SEPARATOR . $name . '.json';
        $body = is_file($path) ? SafeNativeCall::fileContents($path) : false;
        if (!is_string($body)) {
            return Response::problem(404, 'Not Found', 'The requested public artifact does not exist.');
        }

        $transition = in_array($name, ['get-action-pattern','get-action-security','get-action-compatibility'], true)
            ? ['Link'=>'<https://uaix.org/safe-url-interaction-draft.json>; rel="describedby"',
               'X-UAIX-Safety-Advisory'=>'Legacy record: do not execute GET or HEAD mutations; successor is a draft.'] : [];
        if (in_array($name, ['agent-capability-ladder','agent-capability-framework','uai-1-capability-ladder','uaix-agent-capability-catalog'], true)) {
            $transition += ['Link'=>'<https://uaix.org/capability-definition-draft.json>; rel="describedby"',
                'X-UAIX-Capability-Scope'=>'Legacy source-specific levels; no automatic profile equivalence or authority. Successor is a draft.'];
        }
        return new Response($body, 200, $transition + [
            'Content-Type' => 'application/json; charset=UTF-8',
            'Content-Length' => (string) strlen($body),
            'Cache-Control' => $name === 'uaix-release' ? 'no-store' : 'public, max-age=300, stale-while-revalidate=86400',
            'Access-Control-Allow-Origin' => '*',
            'ETag' => '"' . hash('sha256', $body) . '"',
        ]);
    }

    /** @param array<string, string> $parameters */
    public function discoveryFile(Request $request, array $parameters): Response
    {
        $name = $parameters['name'] ?? '';
        if (!in_array($name, ['ai-agent', 'uai', 'uaix'], true)) {
            return Response::problem(404, 'Not Found', 'The requested discovery document does not exist.');
        }
        $path = rtrim($this->siteString('api_data_directory'), '/') . '/prebuilt/discovery.json';
        $payload = Json::readObject($path);
        $payload['current_terminology'] = ['AI'=>'Advanced Intelligence','UAIX'=>\Uaix\Support\InteroperabilityFoundation::NAME,'UAI'=>'Universal Advanced Intelligence'];
        $payload['safe_url_interaction_draft'] = \Uaix\Support\InteroperabilityFoundation::transitionAdvisory();
        $payload['capability_definition_draft'] = \Uaix\Support\InteroperabilityFoundation::capabilityAdvisory();
        $payload['discovery_document'] = $name;
        $payload['canonical_url'] = rtrim($this->siteString('origin'), '/')
            . '/.well-known/' . $name . '.json';

        return Response::json($payload, headers: [
            'Cache-Control' => 'public, max-age=300, stale-while-revalidate=86400',
            'Access-Control-Allow-Origin' => '*',
        ]);
    }

    public function retired(): Response
    {
        return Response::problem(
            410,
            'Legacy runtime retired',
            'This legacy runtime surface was intentionally removed. '
                . 'UAIX public content and compatibility APIs remain available.',
            'https://uaix.org/problems/wordpress-runtime-retired'
        )->withHeader('Cache-Control', 'public, max-age=86400');
    }

    private function siteString(string $key, string $default = ''): string
    {
        $value = $this->site[$key] ?? null;

        return is_scalar($value) ? (string) $value : $default;
    }

    /** @return array<string, string> */
    private function releaseMetadata(): array
    {
        return [
            'package_version' => $this->siteString('package_version'),
            'base_deployment' => $this->siteString('base_deployment'),
            'package_identity_status' => $this->siteString('package_identity_status', 'missing'),
            'release_id' => $this->siteString('release_id', 'unassigned'),
            'source_revision' => $this->siteString('source_revision', 'unassigned'),
            'image_digest' => $this->siteString('image_digest', 'unassigned'),
            'build_timestamp' => $this->siteString('build_timestamp', 'unassigned'),
        ];
    }

    private function documentHasEntries(string $path, string $key): bool
    {
        if ($path === '' || !is_file($path)) {
            return false;
        }

        try {
            $document = Json::readObject($path);
        } catch (Throwable) {
            return false;
        }

        return is_array($document[$key] ?? null) && $document[$key] !== [];
    }

    private function contentIsReady(): bool
    {
        if ($this->contentRuntime === null || $this->content === null) {
            return $this->documentHasEntries($this->siteString('content_file'), 'records');
        }

        try {
            $manifest = $this->contentRuntime->readDocument(
                'manifest.json',
                self::RUNTIME_MANIFEST_SCHEMA,
                self::MAXIMUM_RUNTIME_DOCUMENT_BYTES
            );
            $index = $this->contentRuntime->readIndex(
                'content/index.json',
                self::CONTENT_INDEX_SCHEMA,
                self::MAXIMUM_RUNTIME_DOCUMENT_BYTES
            );
            $manifestSource = Json::object($manifest['source'] ?? null);
            $manifestContent = Json::object($manifestSource['content'] ?? null);
            $indexSource = Json::object($index['source'] ?? null);
            $files = Json::object($manifest['files'] ?? null);
            $records = Json::object($index['records'] ?? null);
            if (
                $manifestContent === null
                || $indexSource === null
                || $files === null
                || $records === null
                || $records === []
                || ($manifest['managed_root'] ?? null) !== 'content/runtime'
                || ($manifest['managed_file_count'] ?? null) !== count($files)
                || !array_key_exists('content/index.json', $files)
                || ($index['record_count'] ?? null) !== count($records)
            ) {
                return false;
            }

            if (($manifestContent['path'] ?? null) !== ($indexSource['canonical_path'] ?? null)) {
                return false;
            }
            foreach (['sha256', 'bytes'] as $key) {
                if (($manifestContent[$key] ?? null) !== ($indexSource[$key] ?? null)) {
                    return false;
                }
            }
            if (($indexSource['canonical_path'] ?? null) !== 'content/en-US/content.json') {
                return false;
            }
            $expectedBytes = $indexSource['bytes'] ?? null;
            $expectedHash = $indexSource['sha256'] ?? null;
            $contentFile = $this->siteString('content_file');
            if (
                !is_int($expectedBytes)
                || $expectedBytes < 2
                || !is_string($expectedHash)
                || preg_match('/\A[a-f0-9]{64}\z/D', $expectedHash) !== 1
                || SafeNativeCall::fileSize($contentFile) !== $expectedBytes
                || SafeNativeCall::fileHash('sha256', $contentFile) !== $expectedHash
            ) {
                return false;
            }

            // This loads one bounded, checksum-verified shard. It does not
            // decode the canonical 1.85 MB publication corpus.
            return $this->content->find('') !== null;
        } catch (Throwable) {
            return false;
        }
    }

    private function localesAreReady(): bool
    {
        $localeDirectory = rtrim($this->siteString('locale_directory'), '/\\');
        $supportedLocales = $this->supportedLocales();
        if ($supportedLocales === null) {
            return false;
        }
        if ($this->contentRuntime === null) {
            if (!$this->documentHasEntries($localeDirectory . '/record-status.json', 'records')) {
                return false;
            }
            foreach ($supportedLocales as $locale) {
                if (!$this->documentHasEntries($localeDirectory . '/' . $locale . '.json', 'content')) {
                    return false;
                }
            }

            return true;
        }

        try {
            $manifest = $this->contentRuntime->readDocument(
                'manifest.json',
                self::RUNTIME_MANIFEST_SCHEMA,
                self::MAXIMUM_RUNTIME_DOCUMENT_BYTES
            );
            $manifestSource = Json::object($manifest['source'] ?? null);
            $manifestLocales = Json::object($manifestSource['locales'] ?? null);
            $manifestStatus = Json::object($manifestSource['record_status'] ?? null);
            $manifestFiles = Json::object($manifest['files'] ?? null);
            if (
                $manifestLocales === null
                || $manifestStatus === null
                || $manifestFiles === null
                || array_keys($manifestLocales) !== $supportedLocales
                || ($manifestStatus['path'] ?? null) !== 'content/locales/record-status.json'
            ) {
                return false;
            }

            $statusHash = $this->runtimeHash($manifestStatus, 'record status');
            $statusBytes = $this->runtimeBytes($manifestStatus, 'record status');
            $statusPath = $localeDirectory . '/record-status.json';
            if (
                SafeNativeCall::fileSize($statusPath) !== $statusBytes
                || SafeNativeCall::fileHash('sha256', $statusPath) !== $statusHash
            ) {
                return false;
            }

            foreach ($supportedLocales as $locale) {
                $indexPath = 'locales/' . $locale . '/index.json';
                $this->verifyManifestRuntimeFile($manifestFiles, $indexPath);
                $index = $this->contentRuntime->readIndex(
                    $indexPath,
                    self::LOCALE_INDEX_SCHEMA,
                    self::MAXIMUM_RUNTIME_DOCUMENT_BYTES
                );
                $source = Json::object($index['source'] ?? null);
                $pack = Json::object($index['pack'] ?? null);
                $records = Json::object($index['records'] ?? null);
                $localeSource = Json::object($manifestLocales[$locale] ?? null);
                if (
                    $source === null
                    || $pack === null
                    || $records === null
                    || $records === []
                    || $localeSource === null
                    || ($index['locale'] ?? null) !== $locale
                    || ($index['record_count'] ?? null) !== count($records)
                    || ($source['canonical_path'] ?? null) !== 'content/locales/' . $locale . '.json'
                    || ($source['status_path'] ?? null) !== $manifestStatus['path']
                    || ($source['status_sha256'] ?? null) !== $statusHash
                    || ($source['status_bytes'] ?? null) !== $statusBytes
                    || ($localeSource['path'] ?? null) !== $source['canonical_path']
                    || ($localeSource['sha256'] ?? null) !== ($source['sha256'] ?? null)
                    || ($localeSource['bytes'] ?? null) !== ($source['bytes'] ?? null)
                ) {
                    return false;
                }

                $packHash = $this->runtimeHash($pack, $locale . ' metadata pack');
                $packBytes = $this->runtimeBytes($pack, $locale . ' metadata pack');
                $packPath = $pack['file'] ?? null;
                if (
                    !is_string($packPath)
                    || $packPath !== 'locales/' . $locale . '/packs/' . $packHash . '.json'
                ) {
                    return false;
                }
                $this->verifyManifestRuntimeFile($manifestFiles, $packPath, $packHash, $packBytes);
            }

            return true;
        } catch (Throwable) {
            return false;
        }
    }

    /** @return list<string>|null */
    private function supportedLocales(): ?array
    {
        $definitions = Json::list($this->site['locales'] ?? null);
        if ($definitions === null || $definitions === []) {
            return null;
        }

        $locales = [];
        foreach ($definitions as $definition) {
            $record = Json::object($definition);
            $tag = $record['tag'] ?? null;
            if (
                !is_string($tag)
                || preg_match('/\A[a-z]{2,3}-[A-Z]{2}\z/D', $tag) !== 1
                || in_array($tag, $locales, true)
            ) {
                return null;
            }
            $locales[] = $tag;
        }

        return $locales;
    }

    /** @param array<string, mixed> $files */
    private function verifyManifestRuntimeFile(
        array $files,
        string $relativePath,
        ?string $expectedHash = null,
        ?int $expectedBytes = null
    ): void {
        if ($this->contentRuntime === null) {
            throw new ArtifactException('Generated content runtime was not configured.');
        }

        $entry = Json::object($files[$relativePath] ?? null);
        if ($entry === null) {
            throw new ArtifactException(sprintf('Runtime manifest entry is missing: %s', $relativePath));
        }
        $manifestHash = $this->runtimeHash($entry, $relativePath);
        $manifestBytes = $this->runtimeBytes($entry, $relativePath);
        if (
            ($expectedHash !== null && $manifestHash !== $expectedHash)
            || ($expectedBytes !== null && $manifestBytes !== $expectedBytes)
        ) {
            throw new ArtifactException(sprintf('Runtime manifest entry does not match its index: %s', $relativePath));
        }

        $this->contentRuntime->verifyFile(
            $relativePath,
            $manifestHash,
            $manifestBytes,
            self::MAXIMUM_RUNTIME_DOCUMENT_BYTES
        );
    }

    /** @param array<string, mixed> $entry */
    private function runtimeHash(array $entry, string $label): string
    {
        $hash = $entry['sha256'] ?? null;
        if (!is_string($hash) || preg_match('/\A[a-f0-9]{64}\z/D', $hash) !== 1) {
            throw new ArtifactException(sprintf('Runtime SHA-256 is invalid: %s', $label));
        }

        return $hash;
    }

    /** @param array<string, mixed> $entry */
    private function runtimeBytes(array $entry, string $label): int
    {
        $bytes = $entry['bytes'] ?? null;
        if (!is_int($bytes) || $bytes < 2 || $bytes > self::MAXIMUM_RUNTIME_DOCUMENT_BYTES) {
            throw new ArtifactException(sprintf('Runtime byte boundary is invalid: %s', $label));
        }

        return $bytes;
    }
}
