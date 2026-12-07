<?php

declare(strict_types=1);

namespace Uaix\Infrastructure\Tool;

use InvalidArgumentException;
use Uaix\Exception\ArtifactException;
use Uaix\Domain\Locale\Locale;
use Uaix\Support\Escaper;
use Uaix\Support\Json;
use Uaix\Support\SafeNativeCall;

final class ToolViewService
{
    private const FULL_PAYLOAD = 'ai-memory-package-wizard.json';
    private const BOOTSTRAP = 'ai-memory-package-wizard.bootstrap.json';
    private const CLIENT_PAYLOAD = 'ai-memory-package-wizard.client.json';
    private const SETUP_OPTIONS = 'ai-memory-package-wizard.setup-options.json';
    private const SOURCE_MANIFEST = 'ai-memory-package-wizard.source-manifest.json';

    /** @var array<string, array<string, mixed>> */
    private array $jsonCache = [];

    /** @var array<string, mixed>|null */
    private ?array $sourceManifest = null;

    /** @var array<string, array<string, mixed>>|null */
    private ?array $bundlePayloadIndex = null;

    /** @param list<string> $localeUrlTags */
    public function __construct(
        private readonly string $apiDataDirectory,
        private readonly string $wizardDataDirectory,
        private readonly string $origin,
        private readonly array $localeUrlTags
    ) {
        if (!is_dir($this->apiDataDirectory . '/prebuilt')) {
            throw new InvalidArgumentException('The tool service requires the prebuilt API data directory.');
        }
        if (!is_dir($this->wizardDataDirectory)) {
            throw new InvalidArgumentException('The tool service requires the generated Wizard data directory.');
        }
        $parts = parse_url($this->origin);
        if (
            !is_array($parts)
            || !in_array(strtolower((string) ($parts['scheme'] ?? '')), ['http', 'https'], true)
            || ($parts['host'] ?? '') === ''
        ) {
            throw new InvalidArgumentException('The tool service origin must be an absolute HTTP(S) URL.');
        }
        if (
            $this->localeUrlTags === []
            || count(array_unique($this->localeUrlTags)) !== count($this->localeUrlTags)
        ) {
            throw new InvalidArgumentException('The tool service requires unique enabled locale URL tags.');
        }
        foreach ($this->localeUrlTags as $urlTag) {
            if (preg_match('/\A[a-z]{2,3}(?:-[a-z]{4})?-[a-z]{2}\z/D', $urlTag) !== 1) {
                throw new InvalidArgumentException('The tool service locale URL tags are invalid.');
            }
        }
    }

    /**
     * Return the immutable checked-in full payload for the compatibility API.
     *
     * @return array<string, mixed>
     */
    public function wizardPayload(): array
    {
        return $this->verifiedJson(
            self::FULL_PAYLOAD,
            'payload',
            4 * 1024 * 1024
        );
    }

    /**
     * Return the checked native browser catalog without machine digest or file contents.
     *
     * @return array<string, mixed>
     */
    public function wizardClientPayload(): array
    {
        $document = $this->verifiedJson(
            self::CLIENT_PAYLOAD,
            'client_payload',
            512 * 1024
        );
        $payload = $document['payload'] ?? null;
        $sourceHash = $this->stringValue($document['source_payload_sha256'] ?? null);
        if (
            ($document['schema'] ?? '') !== 'uaix.native-memory-wizard-client-payload.v1'
            || !is_array($payload)
            || array_is_list($payload)
            || !$this->sourcePayloadHashMatches($sourceHash)
        ) {
            throw new ArtifactException('The checked-in Wizard client payload is malformed.');
        }
        $bundles = $payload['bundles'] ?? null;
        $setupUrlOptions = $payload['setup_url_options'] ?? null;
        if (
            !is_array($bundles)
            || $bundles === []
            || !is_array($setupUrlOptions)
            || isset($payload['ai_digest'])
            || isset($setupUrlOptions['prompt_builder'])
        ) {
            throw new ArtifactException('The checked-in Wizard client payload is malformed.');
        }
        foreach ($bundles as $bundle) {
            if (
                !is_array($bundle)
                || isset($bundle['files'])
                || !is_int($bundle['canonical_file_count'] ?? null)
                || $bundle['canonical_file_count'] < 1
            ) {
                throw new ArtifactException('The checked-in Wizard client bundle catalog is malformed.');
            }
        }
        $manifest = $this->sourceManifest();
        $manifestPayload = $manifest['payload'] ?? null;
        $manifestDefaultBundle = is_array($manifestPayload)
            ? $this->stringValue($manifestPayload['default_bundle'] ?? null)
            : '';
        if (
            preg_match('/^[a-z0-9][a-z0-9-]*$/D', $manifestDefaultBundle) !== 1
            || ($payload['default_bundle'] ?? null) !== $manifestDefaultBundle
            || !isset($this->bundlePayloadIndex()[$manifestDefaultBundle])
        ) {
            throw new ArtifactException('Wizard source manifest default bundle integrity failed.');
        }
        $expected = $manifest['client_payload'] ?? null;
        if (!is_array($expected)) {
            throw new ArtifactException('Wizard source manifest is missing client response integrity.');
        }
        $expectedRecord = [];
        foreach ($expected as $key => $value) {
            if (!is_string($key)) {
                throw new ArtifactException('Wizard source manifest client response integrity is malformed.');
            }
            $expectedRecord[$key] = $value;
        }
        $this->verifyResponseIdentity($document, $expectedRecord, 'client payload');

        return $document;
    }

    /** @return array<string, mixed>|null */
    public function wizardBundlePayload(string $bundleId): ?array
    {
        $expected = $this->bundlePayloadIndex()[$bundleId] ?? null;
        if ($expected === null) {
            return null;
        }
        $filename = $this->stringValue($expected['filename'] ?? null);
        if ($filename !== sprintf('ai-memory-package-wizard.bundle.%s.json', $bundleId)) {
            throw new ArtifactException('Wizard bundle payload filename integrity failed.');
        }
        $path = $this->apiDataDirectory . '/prebuilt/' . $filename;
        if (isset($this->jsonCache[$path])) {
            return $this->jsonCache[$path];
        }
        $expectedBytes = $expected['bytes'] ?? null;
        $expectedHash = $this->stringValue($expected['sha256'] ?? null);
        if (
            !is_int($expectedBytes)
            || $expectedBytes < 1
            || $expectedBytes > 256 * 1024
            || preg_match('/^[a-f0-9]{64}$/D', $expectedHash) !== 1
        ) {
            throw new ArtifactException('Wizard bundle payload manifest integrity is malformed.');
        }
        $contents = $this->readBoundedFile($path, 256 * 1024);
        if (
            strlen($contents) !== $expectedBytes
            || !hash_equals($expectedHash, hash('sha256', $contents))
        ) {
            throw new ArtifactException(sprintf('Wizard bundle payload integrity failed: %s', $bundleId));
        }
        $document = $this->decodeObject($contents, $path);
        $files = $document['files'] ?? null;
        if (
            ($document['schema'] ?? '') !== 'uaix.native-memory-wizard-bundle-payload.v1'
            || ($document['bundle_id'] ?? '') !== $bundleId
            || ($document['fingerprint'] ?? '') !== ($expected['fingerprint'] ?? null)
            || ($document['canonical_file_count'] ?? null) !== ($expected['canonical_file_count'] ?? null)
            || !is_array($files)
            || count($files) !== ($expected['canonical_file_count'] ?? null)
            || !$this->sourcePayloadHashMatches(
                $this->stringValue($document['source_payload_sha256'] ?? null)
            )
        ) {
            throw new ArtifactException(sprintf('Wizard bundle payload contract failed: %s', $bundleId));
        }
        foreach ($files as $file) {
            if (
                !is_array($file)
                || !is_string($file['path'] ?? null)
                || $file['path'] === ''
                || !is_string($file['content'] ?? null)
                || !is_int($file['bytes'] ?? null)
                || strlen($file['content']) !== $file['bytes']
                || !is_string($file['sha256'] ?? null)
                || !hash_equals($file['sha256'], hash('sha256', $file['content']))
            ) {
                throw new ArtifactException(sprintf('Wizard bundle file contract failed: %s', $bundleId));
            }
        }
        $this->verifyResponseIdentity($document, $expected, sprintf('bundle payload %s', $bundleId));

        return $this->jsonCache[$path] = $document;
    }

    /** @return array<string, mixed> */
    public function wizardContext(Locale $locale): array
    {
        $bootstrap = $this->verifiedJson(self::BOOTSTRAP, 'bootstrap', 256 * 1024);
        $bootstrap['locale'] = $locale->tag;
        $payloadUrl = sprintf(
            '/wp-json/uaix/v1/ai-memory-package-wizard?uaix_locale=%s',
            rawurlencode($locale->tag)
        );
        $sourceRevision = $this->sourcePayloadHash();
        $clientPayloadUrl = sprintf(
            '/wp-json/uaix/v1/ai-memory-package-wizard/client?uaix_locale=%s&revision=%s',
            rawurlencode($locale->tag),
            rawurlencode($sourceRevision)
        );
        $bundlePayloadUrl = sprintf(
            '/wp-json/uaix/v1/ai-memory-package-wizard/bundles/__BUNDLE__?revision=%s',
            rawurlencode($sourceRevision)
        );
        $markup = $this->verifiedWizardMarkup($locale);
        $replacements = [
            '{{WIZARD_BOOTSTRAP_ATTRIBUTE}}' => Escaper::attribute(Json::encode($bootstrap)),
            '{{WIZARD_PAYLOAD_URL_ATTRIBUTE}}' => Escaper::attribute($payloadUrl),
            '{{WIZARD_CLIENT_PAYLOAD_URL_ATTRIBUTE}}' => Escaper::attribute($clientPayloadUrl),
            '{{WIZARD_BUNDLE_PAYLOAD_URL_ATTRIBUTE}}' => Escaper::attribute($bundlePayloadUrl),
            '{{WIZARD_SOURCE_REVISION_ATTRIBUTE}}' => Escaper::attribute($sourceRevision),
            '{{LOCALIZED_ORIGIN_ATTRIBUTE}}' => Escaper::attribute(
                '/' . $locale->urlTag
            ),
            '{{ORIGIN_ATTRIBUTE}}' => '',
        ];
        $markup = strtr($markup, $replacements);
        // The native deployment does not offer retired platform-specific planning controls.
        // Upstream generated artifacts and their hashes stay intact.
        $markup = preg_replace('~<option\b[^>]*value="(?:wordpress|wordpress-theme|wordpress-plugin|wordpress-package)"[^>]*>.*?</option>~is', '', $markup) ?? $markup;
        $markup = preg_replace('~<label[^>]*>\s*<input[^>]*data-wizard-check="coding_standard_profile_php-wordpress"[^>]*>.*?</label>~is', '', $markup) ?? $markup;
        $markup = preg_replace('~<label[^>]*>\s*<input[^>]*name="uaix-memory-wizard-mode"[^>]*value="wordpress"[^>]*>.*?</label>~is', '', $markup) ?? $markup;
        $markup = preg_replace('~<div[^>]*data-wizard-mode-panel="wordpress"[^>]*>.*?</div>~is', '', $markup) ?? $markup;
        $markup = str_replace(' For wordpress-theme: record the theme header and ZIP shape.', '', $markup);

        if (str_contains($markup, '{{')) {
            throw new ArtifactException('A generated Wizard view placeholder was not resolved.');
        }

        return [
            'wizardMarkup' => $markup,
            'wizardVersion' => $this->stringValue($bootstrap['version'] ?? null),
            'wizardPayloadUrl' => $payloadUrl,
            'wizardClientPayloadUrl' => $clientPayloadUrl,
            'wizardBundlePayloadUrl' => $bundlePayloadUrl,
            'wizardSourceRevision' => $sourceRevision,
            'locale' => $locale,
        ];
    }

    /** @return array<string, mixed> */
    public function setupBuilderContext(Locale $locale): array
    {
        $options = $this->verifiedJson(self::SETUP_OPTIONS, 'setup_options', 512 * 1024);
        $wizardUrl = sprintf(
            '/%s/tools/ai-memory-package-wizard/',
            $locale->urlTag
        );

        return [
            'locale' => $locale,
            'setupOptions' => $options,
            'wizardUrl' => $wizardUrl,
            'defaultWizardUrl' => $wizardUrl . '?loops=1',
        ];
    }

    /** @return array<string, mixed> */
    public function validatorContext(Locale $locale): array
    {
        $catalog = $this->readJson($this->apiDataDirectory . '/prebuilt/catalog.json', 2 * 1024 * 1024);
        $exampleDocument = $this->readJson(
            $this->apiDataDirectory . '/prebuilt/examples.json',
            4 * 1024 * 1024
        );
        $examples = $exampleDocument['examples'] ?? [];
        if (!is_array($examples) || $examples === [] || !is_array($examples[0] ?? null)) {
            throw new ArtifactException('The checked-in Validator example catalog is empty.');
        }
        $first = $examples[0];
        $profileId = $this->stringValue($first['profile_id'] ?? null);
        $message = $first['message'] ?? null;
        if ($profileId === '' || !is_array($message)) {
            throw new ArtifactException('The first checked-in Validator example is malformed.');
        }

        $pages = $this->objectValue($catalog['public_pages'] ?? null);
        $routes = $this->objectValue($catalog['routes'] ?? null);
        $wellKnown = $this->objectValue($catalog['well_known'] ?? null);
        $supportRoutes = [
            ['label' => 'Field registry', 'url' => $routes['field_registry'] ?? ''],
            ['label' => 'Transport bindings', 'url' => $routes['transport_bindings'] ?? ''],
            ['label' => 'Error registry', 'url' => $routes['error_registry'] ?? ''],
            ['label' => 'Discovery manifest', 'url' => $wellKnown['uaix'] ?? ''],
            ['label' => 'REST catalog', 'url' => $routes['catalog'] ?? ''],
        ];
        foreach ($supportRoutes as $index => $route) {
            $supportRoutes[$index]['url'] = $this->rewriteUrl(
                $this->stringValue($route['url']),
                $locale
            );
        }

        $normalizedExamples = [];
        foreach ($examples as $example) {
            if (!is_array($example)) {
                continue;
            }
            $identifier = $this->stringValue($example['profile_id'] ?? null);
            if ($identifier === '' || preg_match('/^[A-Za-z0-9._-]+$/D', $identifier) !== 1) {
                continue;
            }
            $normalizedExamples[] = [
                ...$example,
                'profile_id' => $identifier,
                'title' => $this->stringValue($example['title'] ?? $identifier),
                'route_url' => $this->rewriteUrl(
                    $this->stringValue($example['route_url'] ?? null),
                    $locale
                ),
            ];
        }

        return [
            'locale' => $locale,
            'examples' => $normalizedExamples,
            'defaultExample' => $first,
            'defaultExampleId' => $profileId,
            'defaultMessage' => Json::encode($message, true),
            'embeddedExamples' => [
                $profileId => [
                    'title' => $this->stringValue($first['title'] ?? $profileId),
                    'message' => $message,
                ],
            ],
            'validateEndpoint' => '/wp-json/uaix/v1/validate',
            'mockEndpoint' => '/wp-json/uaix/v1/mock-exchange',
            'apiReferencePage' => $this->pageUrl($pages, 'api_reference', $locale),
            'conformancePackPage' => $this->pageUrl($pages, 'conformance_pack', $locale),
            'implementationsPage' => $this->pageUrl($pages, 'implementations', $locale),
            'examplesPage' => $this->pageUrl($pages, 'examples', $locale),
            'supportRoutes' => $supportRoutes,
        ];
    }

    /** @return list<string> */
    public function downloadPaths(): array
    {
        $routes = $this->verifiedDownloadRoutes()['routes'] ?? null;
        if (!is_array($routes) || !array_is_list($routes)) {
            throw new ArtifactException('Dynamic download route data is malformed.');
        }
        $paths = [];
        foreach ($routes as $route) {
            if (!is_array($route)) {
                throw new ArtifactException('A dynamic download route record is malformed.');
            }
            $path = $this->stringValue($route['path'] ?? null);
            $segments = explode('/', ltrim($path, '/'));
            if (
                preg_match('#^/[A-Za-z0-9._/-]+$#D', $path) !== 1
                || array_intersect($segments, ['', '.', '..']) !== []
                || isset($paths[$path])
            ) {
                throw new ArtifactException('A dynamic download route path is unsafe or duplicated.');
            }
            $paths[$path] = true;
        }

        return array_keys($paths);
    }

    /**
     * Resolve one current-source dynamic package route to verified response data.
     *
     * @return array{body: string, filename: string, mediaType: string, bytes: int, sha256: string}|null
     */
    public function download(string $requestPath): ?array
    {
        $decodedPath = rawurldecode(parse_url($requestPath, PHP_URL_PATH) ?: '');
        if (
            $decodedPath === ''
            || str_contains($decodedPath, "\0")
            || str_contains($decodedPath, '\\')
            || preg_match('~(?:^|/)\.\.?(/|$)~', $decodedPath) === 1
        ) {
            return null;
        }
        $normalized = '/' . trim(strtolower($decodedPath), '/');
        $localePattern = implode('|', array_map(
            static fn (string $urlTag): string => preg_quote($urlTag, '#'),
            $this->localeUrlTags
        ));
        $normalized = (string) preg_replace(
            '#^/(?:' . $localePattern . ')(?=/)#',
            '',
            $normalized
        );
        $document = $this->verifiedDownloadRoutes();
        $routes = $document['routes'] ?? [];
        if (!is_array($routes)) {
            throw new ArtifactException('Dynamic download route data is malformed.');
        }

        foreach ($routes as $route) {
            if (!is_array($route) || strtolower($this->stringValue($route['path'] ?? null)) !== $normalized) {
                continue;
            }
            $artifact = $this->stringValue($route['artifact'] ?? null);
            $artifactSegments = explode('/', $artifact);
            if (
                preg_match('#^packages/[A-Za-z0-9._/-]+$#D', $artifact) !== 1
                || array_intersect($artifactSegments, ['', '.', '..']) !== []
            ) {
                throw new ArtifactException('Dynamic download artifact path is unsafe.');
            }
            $path = $this->wizardDataDirectory . '/' . str_replace('/', DIRECTORY_SEPARATOR, $artifact);
            $expectedBytes = $route['bytes'] ?? null;
            if (!is_int($expectedBytes)) {
                throw new ArtifactException('Dynamic download size metadata is malformed.');
            }
            if ($expectedBytes < 1 || $expectedBytes > 4 * 1024 * 1024) {
                throw new ArtifactException('Dynamic download size is outside its published bound.');
            }
            $body = $this->readBoundedFile($path, $expectedBytes);
            $expectedHash = $this->stringValue($route['sha256'] ?? null);
            if (
                preg_match('/^[a-f0-9]{64}$/D', $expectedHash) !== 1
                || strlen($body) !== $expectedBytes
                || !hash_equals($expectedHash, hash('sha256', $body))
            ) {
                throw new ArtifactException('Dynamic download integrity check failed.');
            }
            $filename = basename($this->stringValue($route['filename'] ?? null));
            if (preg_match('/^[A-Za-z0-9._-]+$/D', $filename) !== 1) {
                throw new ArtifactException('Dynamic download filename is unsafe.');
            }
            $mediaType = $this->stringValue($route['media_type'] ?? null);
            if (
                !in_array(
                    $mediaType,
                    ['application/zip', 'application/vnd.uaix.package+zip', 'text/plain; charset=utf-8'],
                    true
                )
            ) {
                throw new ArtifactException('Dynamic download media type is unsupported.');
            }

            return [
                'body' => $body,
                'filename' => $filename,
                'mediaType' => $mediaType,
                'bytes' => $expectedBytes,
                'sha256' => $expectedHash,
            ];
        }

        return null;
    }

    /** @return array<string, mixed> */
    private function verifiedJson(string $filename, string $manifestKey, int $maximumBytes): array
    {
        $path = $this->apiDataDirectory . '/prebuilt/' . $filename;
        $manifest = $this->sourceManifest();
        $expected = $manifest[$manifestKey] ?? null;
        $expectedBytes = is_array($expected) ? ($expected['bytes'] ?? null) : null;
        if (
            !is_array($expected)
            || !is_string($expected['sha256'] ?? null)
            || !is_int($expectedBytes)
            || $expectedBytes < 1
            || $expectedBytes > $maximumBytes
        ) {
            throw new ArtifactException(sprintf('Wizard source manifest is missing %s integrity.', $manifestKey));
        }
        $contents = $this->readBoundedFile($path, $maximumBytes);
        if (
            strlen($contents) !== $expectedBytes
            || !hash_equals((string) $expected['sha256'], hash('sha256', $contents))
        ) {
            throw new ArtifactException(sprintf('Wizard data integrity check failed: %s', $filename));
        }

        return $this->jsonCache[$path] ??= $this->decodeObject($contents, $path);
    }

    /**
     * @param array<string, mixed> $document
     * @param array<string, mixed> $expected
     */
    private function verifyResponseIdentity(array $document, array $expected, string $label): void
    {
        $body = Json::encode($document);
        $hash = hash('sha256', $body);
        $expectedBytes = $expected['response_bytes'] ?? null;
        $expectedHash = $expected['response_sha256'] ?? null;
        $expectedEtag = $expected['response_etag'] ?? null;
        if (
            !is_int($expectedBytes)
            || $expectedBytes < 1
            || !is_string($expectedHash)
            || preg_match('/^[a-f0-9]{64}$/D', $expectedHash) !== 1
            || !is_string($expectedEtag)
            || $expectedEtag !== '"' . $expectedHash . '"'
            || strlen($body) !== $expectedBytes
            || !hash_equals($expectedHash, $hash)
        ) {
            throw new ArtifactException(sprintf('Wizard %s response integrity failed.', $label));
        }
    }

    private function verifiedWizardMarkup(Locale $locale): string
    {
        $filename = 'ai-memory-package-wizard.form.' . $locale->tag . '.html';
        $path = $this->wizardDataDirectory . '/' . $filename;
        $manifest = $this->sourceManifest();
        $formMarkup = $manifest['form_markup'] ?? null;
        $locales = is_array($formMarkup) ? ($formMarkup['locales'] ?? null) : null;
        $expected = is_array($locales) ? ($locales[$locale->tag] ?? null) : null;
        $expectedHash = is_array($expected) ? ($expected['sha256'] ?? null) : null;
        $expectedBytes = is_array($expected) ? ($expected['bytes'] ?? null) : null;
        if (
            !is_array($expected)
            || ($expected['filename'] ?? null) !== $filename
            || !is_string($expectedHash)
            || preg_match('/^[a-f0-9]{64}$/D', $expectedHash) !== 1
            || !is_int($expectedBytes)
            || $expectedBytes < 1
            || $expectedBytes > 512 * 1024
        ) {
            throw new ArtifactException(sprintf(
                'Wizard source manifest is missing %s form markup integrity.',
                $locale->tag
            ));
        }
        $markup = $this->readBoundedFile($path, 512 * 1024);
        if (
            strlen($markup) !== $expectedBytes
            || !hash_equals($expectedHash, hash('sha256', $markup))
        ) {
            throw new ArtifactException(sprintf(
                'Wizard form markup integrity check failed: %s',
                $locale->tag
            ));
        }
        if (preg_match('/<script\b(?![^>]*\bsrc=)/i', $markup) === 1 || preg_match('/\sstyle\s*=/i', $markup) === 1) {
            throw new ArtifactException('Wizard form markup violates the native CSP contract.');
        }

        return $markup;
    }

    /** @return array<string, mixed> */
    private function verifiedDownloadRoutes(): array
    {
        $path = $this->wizardDataDirectory . '/download-routes.json';
        if (isset($this->jsonCache[$path])) {
            return $this->jsonCache[$path];
        }
        $expected = $this->sourceManifest()['dynamic_downloads'] ?? null;
        if (!is_array($expected) || !is_string($expected['route_manifest_sha256'] ?? null)) {
            throw new ArtifactException('Wizard source manifest is missing download-route integrity.');
        }
        $contents = $this->readBoundedFile($path, 256 * 1024);
        if (!hash_equals((string) $expected['route_manifest_sha256'], hash('sha256', $contents))) {
            throw new ArtifactException('Dynamic download route integrity check failed.');
        }

        return $this->jsonCache[$path] = $this->decodeObject($contents, $path);
    }

    /** @return array<string, array<string, mixed>> */
    private function bundlePayloadIndex(): array
    {
        if ($this->bundlePayloadIndex !== null) {
            return $this->bundlePayloadIndex;
        }
        $manifest = $this->sourceManifest()['bundle_payloads'] ?? null;
        $records = is_array($manifest) ? ($manifest['bundles'] ?? null) : null;
        if (
            !is_array($manifest)
            || ($manifest['schema'] ?? '') !== 'uaix.native-memory-wizard-bundle-payload.v1'
            || !$this->sourcePayloadHashMatches(
                $this->stringValue($manifest['source_payload_sha256'] ?? null)
            )
            || !is_array($records)
            || !array_is_list($records)
            || ($manifest['count'] ?? null) !== count($records)
            || $records === []
        ) {
            throw new ArtifactException('Wizard bundle payload manifest is malformed.');
        }
        $index = [];
        foreach ($records as $record) {
            if (!is_array($record) || array_is_list($record)) {
                throw new ArtifactException('Wizard bundle payload manifest record is malformed.');
            }
            $normalizedRecord = [];
            foreach ($record as $key => $value) {
                if (!is_string($key)) {
                    throw new ArtifactException('Wizard bundle payload manifest record is malformed.');
                }
                $normalizedRecord[$key] = $value;
            }
            $bundleId = $this->stringValue($normalizedRecord['bundle_id'] ?? null);
            if (
                $bundleId === ''
                || preg_match('/^[a-z0-9][a-z0-9-]*$/D', $bundleId) !== 1
                || isset($index[$bundleId])
            ) {
                throw new ArtifactException('Wizard bundle payload manifest identifier is unsafe or duplicated.');
            }
            $index[$bundleId] = $normalizedRecord;
        }

        return $this->bundlePayloadIndex = $index;
    }

    private function sourcePayloadHash(): string
    {
        $payload = $this->sourceManifest()['payload'] ?? null;
        $hash = is_array($payload) ? $this->stringValue($payload['sha256'] ?? null) : '';
        if (preg_match('/^[a-f0-9]{64}$/D', $hash) !== 1) {
            throw new ArtifactException('Wizard source manifest payload hash is malformed.');
        }

        return $hash;
    }

    private function sourcePayloadHashMatches(string $hash): bool
    {
        return preg_match('/^[a-f0-9]{64}$/D', $hash) === 1
            && hash_equals($this->sourcePayloadHash(), $hash);
    }

    /** @return array<string, mixed> */
    private function sourceManifest(): array
    {
        if ($this->sourceManifest === null) {
            $this->sourceManifest = $this->readJson(
                $this->apiDataDirectory . '/prebuilt/' . self::SOURCE_MANIFEST,
                256 * 1024
            );
            if (($this->sourceManifest['schema'] ?? '') !== 'uaix.native-wizard-source-manifest.v3') {
                throw new ArtifactException('Unsupported Wizard source manifest.');
            }
        }

        return $this->sourceManifest;
    }

    /** @return array<string, mixed> */
    private function readJson(string $path, int $maximumBytes): array
    {
        if (isset($this->jsonCache[$path])) {
            return $this->jsonCache[$path];
        }

        return $this->jsonCache[$path] = $this->decodeObject(
            $this->readBoundedFile($path, $maximumBytes),
            $path
        );
    }

    /** @return array<string, mixed> */
    private function decodeObject(string $contents, string $path): array
    {
        $decoded = json_decode($contents, true, 128, JSON_THROW_ON_ERROR);
        if (!is_array($decoded) || array_is_list($decoded)) {
            throw new ArtifactException(sprintf('Expected a JSON object in %s.', $path));
        }

        $object = [];
        foreach ($decoded as $key => $value) {
            if (!is_string($key)) {
                throw new ArtifactException(sprintf('Expected string object keys in %s.', $path));
            }
            $object[$key] = $value;
        }

        return $object;
    }

    private function readBoundedFile(string $path, int $maximumBytes): string
    {
        $size = SafeNativeCall::fileSize($path);
        if (!is_int($size) || $size < 1 || $size > $maximumBytes) {
            throw new ArtifactException(sprintf('Tool data file is missing or outside its size bound: %s', $path));
        }
        $contents = SafeNativeCall::fileContents($path);
        if (!is_string($contents) || strlen($contents) !== $size) {
            throw new ArtifactException(sprintf('Unable to read complete tool data file: %s', $path));
        }

        return $contents;
    }

    /** @param array<string, mixed> $pages */
    private function pageUrl(array $pages, string $key, Locale $locale): string
    {
        return $this->rewriteUrl($this->stringValue($pages[$key] ?? null), $locale);
    }

    private function rewriteUrl(string $url, Locale $locale): string
    {
        if ($url === '') {
            return '';
        }
        $url = preg_replace(
            '#^https://uaix\.org/en-us/#i',
            '/' . $locale->urlTag . '/',
            $url
        );
        $url = preg_replace('#^https://uaix\.org/#i', '/', (string) $url);

        return (string) $url;
    }

    private function stringValue(mixed $value): string
    {
        return is_scalar($value) ? (string) $value : '';
    }

    /** @return array<string, mixed> */
    private function objectValue(mixed $value): array
    {
        if (!is_array($value) || array_is_list($value)) {
            return [];
        }
        $object = [];
        foreach ($value as $key => $item) {
            if (is_string($key)) {
                $object[$key] = $item;
            }
        }

        return $object;
    }
}
