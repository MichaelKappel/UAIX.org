<?php

declare(strict_types=1);

namespace Uaix\Domain\Locale;

use Uaix\Exception\ContentException;
use Uaix\Domain\Content\ContentRecord;
use Uaix\Support\Escaper;
use Uaix\Support\IntegrityBoundRuntime;
use Uaix\Support\Json;
use Uaix\Support\SafeNativeCall;

final class LocaleContentService
{
    private const RUNTIME_INDEX_SCHEMA = 'uaix.native.locale-runtime-index.v1';

    private const MAXIMUM_INDEX_BYTES = 2_097_152;

    private const MAXIMUM_PACK_BYTES = 2_097_152;

    private const MAXIMUM_RECORD_BYTES = 1_048_576;

    private const MAXIMUM_CANONICAL_PACK_BYTES = 8_388_608;

    /** @var array<string, array<string, mixed>> */
    private array $packs = [];

    /** @var array<string, array<string, string>> */
    private array $foldedLiterals = [];

    /** @var array<string, mixed>|null */
    private ?array $recordStatus = null;

    /** @var array<string, array<string, mixed>> */
    private array $runtimeIndexes = [];

    /** @var array<string, array<string, array<string, mixed>|null>> */
    private array $runtimeRecords = [];

    /** @var array<string, array<string, mixed>> */
    private array $bulkContent = [];

    public function __construct(
        private readonly string $localeDirectory,
        private readonly string $canonicalOrigin,
        private readonly ?IntegrityBoundRuntime $runtime = null
    ) {
    }

    /** Sitemap/alternate eligibility follows the reviewed translation status, not merely route existence. */
    public function isReviewedPublication(ContentRecord $record, Locale $locale): bool
    {
        if ($locale->default) { return true; }
        $summaries = Json::objectOrEmpty($record->metadata['native_locale_summaries'] ?? null);
        if (Json::object($summaries[$locale->tag] ?? null) !== null) { return false; }
        return $this->translationStatus($record, $locale) === 'reviewed';
    }

    public function localize(ContentRecord $record, Locale $locale): LocalizedContent
    {
        if ($locale->default) {
            return new LocalizedContent(
                $record,
                $locale,
                $record->title,
                $record->excerpt,
                $record->html,
                true,
                'canonical'
            );
        }

        $nativeSummaries = Json::objectOrEmpty($record->metadata['native_locale_summaries'] ?? null);
        $nativeSummary = Json::object($nativeSummaries[$locale->tag] ?? null);
        if ($nativeSummary !== null) {
            return new LocalizedContent(
                $record,
                $locale,
                $this->nonEmptyString($nativeSummary['title'] ?? null, $record->title),
                $this->nonEmptyString($nativeSummary['excerpt'] ?? null, ''),
                $this->nonEmptyString($nativeSummary['html'] ?? null, ''),
                false,
                $this->nonEmptyString($nativeSummary['notice'] ?? null, 'Unreviewed interface summary')
            );
        }

        $pack = $this->pack($locale);
        $status = $this->translationStatus($record, $locale);
        $localizedRecord = $this->localizedRecord($record, $locale, $pack);
        if ($status === 'reviewed' && $localizedRecord !== null) {
            $title = $this->literal($pack, $record->title);
            if ($title === $record->title) {
                $title = $this->nonEmptyString($localizedRecord['title'] ?? null, $record->title);
            }
            $excerpt = $this->literal($pack, $record->excerpt);
            if ($excerpt === $record->excerpt) {
                $excerpt = $this->nonEmptyString($localizedRecord['excerpt'] ?? null, $record->excerpt);
            }
            $html = $this->nonEmptyString($localizedRecord['content'] ?? null, '');
            if ($html !== '' && !str_contains($html, 'uaix-locale-availability-notice')) {
                return new LocalizedContent(
                    $record,
                    $locale,
                    $title,
                    $excerpt,
                    $html,
                    true,
                    'reviewed-record'
                );
            }
        }
        if ($status === 'reviewed') {
            throw new ContentException(sprintf(
                'Reviewed locale record has no materialized body: %s (%s)',
                $record->id,
                $locale->tag
            ));
        }

        $noticeTitle = $this->literal($pack, 'Localized version in review');
        $noticeBody = $this->literal(
            $pack,
            'This page is not yet available as a reviewed localized standard. Use the authoritative English source '
                . 'for normative language, schema interpretation, implementation obligations, and support boundaries.'
        );
        $title = $this->literal($pack, $record->title);
        if ($title === $record->title) {
            $title = $this->nonEmptyString($localizedRecord['title'] ?? null, $noticeTitle);
        }
        $excerpt = $this->literal($pack, $record->excerpt);
        if ($excerpt === $record->excerpt) {
            $excerpt = $this->nonEmptyString($localizedRecord['excerpt'] ?? null, $noticeBody);
        }
        $noticeLink = $this->literal($pack, 'Open authoritative English source');
        $englishPath = $record->path === '' ? '' : $record->path . '/';
        $englishUrl = rtrim($this->canonicalOrigin, '/') . '/en-us/' . $englishPath;
        $html = sprintf(
            '<section class="uaix-locale-availability-notice" role="note" aria-label="%1$s">'
                . '<h2>%2$s</h2><p>%3$s</p><p><a href="%4$s">%5$s</a></p></section>',
            Escaper::attribute($noticeTitle),
            Escaper::html($noticeTitle),
            Escaper::html($noticeBody),
            Escaper::attribute($englishUrl),
            Escaper::html($noticeLink)
        );

        return new LocalizedContent(
            $record,
            $locale,
            $title,
            $excerpt,
            $html,
            false,
            'localized-availability-notice'
        );
    }

    /**
     * Select the canonical full locale pack intentionally for a bulk consumer.
     * Ordinary page lookup never calls this method.
     */
    public function prepareBulk(Locale $locale): void
    {
        if ($locale->default || $this->runtime === null || isset($this->bulkContent[$locale->tag])) {
            return;
        }

        $index = $this->runtimeIndex($locale);
        $source = Json::object($index['source'] ?? null);
        if ($source === null) {
            throw new ContentException(sprintf('Locale runtime source is invalid: %s', $locale->tag));
        }
        $expectedHash = $this->requiredHash($source, 'sha256', $locale->tag);
        $expectedBytes = $this->requiredPositiveInteger($source, 'bytes', $locale->tag);
        if ($expectedBytes > self::MAXIMUM_CANONICAL_PACK_BYTES) {
            throw new ContentException(sprintf('Canonical locale pack exceeds its byte boundary: %s', $locale->tag));
        }

        $path = $this->localeDirectory . '/' . $locale->tag . '.json';
        $size = SafeNativeCall::fileSize($path);
        if ($size === false || $size !== $expectedBytes) {
            throw new ContentException(sprintf('Canonical locale pack size mismatch: %s', $path));
        }
        $contents = SafeNativeCall::fileContents($path);
        if ($contents === false || strlen($contents) !== $expectedBytes) {
            throw new ContentException(sprintf('Unable to read canonical locale pack: %s', $path));
        }
        if (!hash_equals($expectedHash, hash('sha256', $contents))) {
            throw new ContentException(sprintf('Canonical locale pack integrity mismatch: %s', $path));
        }

        $pack = Json::decodeObject($contents, $path);
        if (($pack['locale'] ?? null) !== $locale->tag) {
            throw new ContentException(sprintf('Locale pack identity mismatch: %s', $path));
        }
        $content = Json::object($pack['content'] ?? null);
        if ($content === null) {
            throw new ContentException(sprintf('Canonical locale pack has no content object: %s', $path));
        }
        unset($pack['content']);
        $this->foldedLiterals[$locale->tag] = $this->buildFoldedLiterals($pack['sourceText'] ?? null);
        $this->packs[$locale->tag] = $pack;
        $this->bulkContent[$locale->tag] = $content;
    }

    /** @return array<string, mixed> */
    public function pack(Locale $locale): array
    {
        if (isset($this->packs[$locale->tag])) {
            return $this->packs[$locale->tag];
        }

        if ($this->runtime === null) {
            $path = $this->localeDirectory . '/' . $locale->tag . '.json';
            $pack = Json::readObject($path);
        } else {
            $index = $this->runtimeIndex($locale);
            $entry = Json::object($index['pack'] ?? null);
            if ($entry === null) {
                throw new ContentException(sprintf('Locale runtime pack entry is invalid: %s', $locale->tag));
            }
            $file = $this->requiredString($entry, 'file', $locale->tag);
            $hash = $this->requiredHash($entry, 'sha256', $locale->tag);
            $expectedFile = 'locales/' . $locale->tag . '/packs/' . $hash . '.json';
            if ($file !== $expectedFile) {
                throw new ContentException(sprintf('Locale runtime pack path mismatch: %s', $locale->tag));
            }
            $pack = $this->runtime->readObject(
                $file,
                $hash,
                $this->requiredPositiveInteger($entry, 'bytes', $locale->tag),
                self::MAXIMUM_PACK_BYTES
            );
            if (array_key_exists('content', $pack)) {
                throw new ContentException(sprintf(
                    'Locale runtime pack unexpectedly contains bodies: %s',
                    $locale->tag
                ));
            }
        }

        if (($pack['locale'] ?? null) !== $locale->tag) {
            throw new ContentException(sprintf('Locale pack identity mismatch: %s', $locale->tag));
        }
        $this->foldedLiterals[$locale->tag] = $this->buildFoldedLiterals($pack['sourceText'] ?? null);
        $this->packs[$locale->tag] = $pack;

        return $pack;
    }

    /** @param array<string, mixed> $pack */
    public function literal(array $pack, string $source): string
    {
        $translations = $pack['sourceText'] ?? [];
        if (!is_array($translations) || $source === '') {
            return $source;
        }
        $exact = $translations[$source] ?? null;
        if (is_string($exact) && trim($exact) !== '') {
            return $exact;
        }

        $foldedSource = strtolower($source);
        $locale = $pack['locale'] ?? null;
        if (
            is_string($locale)
            && isset($this->foldedLiterals[$locale], $this->packs[$locale])
            && $pack === $this->packs[$locale]
        ) {
            return $this->foldedLiterals[$locale][$foldedSource] ?? $source;
        }

        foreach ($translations as $candidate => $translation) {
            if (
                is_string($candidate)
                && is_string($translation)
                && trim($translation) !== ''
                && strtolower($candidate) === $foldedSource
            ) {
                return $translation;
            }
        }

        return $source;
    }

    /**
     * @param array<string, mixed> $pack
     * @return array<string, mixed>|null
     */
    private function localizedRecord(ContentRecord $record, Locale $locale, array $pack): ?array
    {
        if ($this->runtime === null) {
            $localizedRecords = Json::objectOrEmpty($pack['content'] ?? null);

            return Json::object($localizedRecords[$record->id] ?? null);
        }

        if (isset($this->bulkContent[$locale->tag])) {
            return Json::object($this->bulkContent[$locale->tag][$record->id] ?? null);
        }
        if (array_key_exists($record->id, $this->runtimeRecords[$locale->tag] ?? [])) {
            return $this->runtimeRecords[$locale->tag][$record->id];
        }

        $index = $this->runtimeIndex($locale);
        $records = Json::objectOrEmpty($index['records'] ?? null);
        $entry = Json::object($records[$record->id] ?? null);
        if ($entry === null) {
            throw new ContentException(sprintf(
                'Locale runtime has no record status: %s (%s)',
                $record->id,
                $locale->tag
            ));
        }
        if (!array_key_exists('file', $entry)) {
            $this->runtimeRecords[$locale->tag][$record->id] = null;

            return null;
        }

        $file = $this->requiredString($entry, 'file', $record->id);
        $hash = $this->requiredHash($entry, 'sha256', $record->id);
        $expectedFile = 'locales/' . $locale->tag . '/records/' . $hash . '.json';
        if ($file !== $expectedFile) {
            throw new ContentException(sprintf(
                'Locale runtime record path mismatch: %s (%s)',
                $record->id,
                $locale->tag
            ));
        }
        $document = $this->runtime->readObject(
            $file,
            $hash,
            $this->requiredPositiveInteger($entry, 'bytes', $record->id),
            self::MAXIMUM_RECORD_BYTES
        );
        if (($document['id'] ?? null) !== $record->id) {
            throw new ContentException(sprintf('Locale runtime record identity mismatch: %s', $record->id));
        }
        $localizedRecord = Json::object($document['record'] ?? null);
        if ($localizedRecord === null) {
            throw new ContentException(sprintf('Locale runtime record payload is invalid: %s', $record->id));
        }
        $this->runtimeRecords[$locale->tag][$record->id] = $localizedRecord;

        return $localizedRecord;
    }

    /** @return array<string, mixed> */
    private function runtimeIndex(Locale $locale): array
    {
        if (isset($this->runtimeIndexes[$locale->tag])) {
            return $this->runtimeIndexes[$locale->tag];
        }
        if ($this->runtime === null) {
            throw new ContentException('Generated locale runtime was not configured.');
        }
        if (preg_match('/\A[a-z]{2}-[A-Z]{2}\z/D', $locale->tag) !== 1) {
            throw new ContentException(sprintf('Locale runtime tag is invalid: %s', $locale->tag));
        }

        $index = $this->runtime->readIndex(
            'locales/' . $locale->tag . '/index.json',
            self::RUNTIME_INDEX_SCHEMA,
            self::MAXIMUM_INDEX_BYTES
        );
        if (($index['locale'] ?? null) !== $locale->tag) {
            throw new ContentException(sprintf('Locale runtime index identity mismatch: %s', $locale->tag));
        }
        $source = Json::object($index['source'] ?? null);
        $pack = Json::object($index['pack'] ?? null);
        $records = Json::object($index['records'] ?? null);
        if (
            $source === null
            || $pack === null
            || $records === null
            || ($source['canonical_path'] ?? null) !== 'content/locales/' . $locale->tag . '.json'
            || ($source['status_path'] ?? null) !== 'content/locales/record-status.json'
        ) {
            throw new ContentException(sprintf('Locale runtime index structure is invalid: %s', $locale->tag));
        }
        $this->requiredHash($source, 'sha256', $locale->tag);
        $this->requiredPositiveInteger($source, 'bytes', $locale->tag);
        $this->requiredHash($source, 'status_sha256', $locale->tag);
        $this->requiredPositiveInteger($source, 'status_bytes', $locale->tag);

        $packFile = $this->requiredString($pack, 'file', $locale->tag);
        $packHash = $this->requiredHash($pack, 'sha256', $locale->tag);
        if ($packFile !== 'locales/' . $locale->tag . '/packs/' . $packHash . '.json') {
            throw new ContentException(sprintf('Locale runtime metadata path is invalid: %s', $locale->tag));
        }
        $this->requiredPositiveInteger($pack, 'bytes', $locale->tag);

        $contentRecordCount = 0;
        foreach ($records as $recordId => $value) {
            $entry = Json::object($value);
            $status = $entry['status'] ?? null;
            $validStatus = is_string($status)
                && in_array($status, ['authoritative', 'reviewed', 'availability_notice'], true);
            if ($entry === null || !$validStatus) {
                throw new ContentException(sprintf(
                    'Locale runtime status is invalid: %s (%s)',
                    $recordId,
                    $locale->tag
                ));
            }
            if (!array_key_exists('file', $entry)) {
                if ($status === 'reviewed') {
                    throw new ContentException(sprintf(
                        'Reviewed locale runtime body is missing: %s (%s)',
                        $recordId,
                        $locale->tag
                    ));
                }
                continue;
            }

            ++$contentRecordCount;
            $file = $this->requiredString($entry, 'file', $recordId);
            $hash = $this->requiredHash($entry, 'sha256', $recordId);
            $expectedFile = 'locales/' . $locale->tag . '/records/' . $hash . '.json';
            if ($file !== $expectedFile) {
                throw new ContentException(sprintf(
                    'Locale runtime filename is invalid: %s (%s)',
                    $recordId,
                    $locale->tag
                ));
            }
            $this->requiredPositiveInteger($entry, 'bytes', $recordId);
        }
        if (($index['record_count'] ?? null) !== count($records)) {
            throw new ContentException(sprintf('Locale runtime record count mismatch: %s', $locale->tag));
        }
        if (($index['content_record_count'] ?? null) !== $contentRecordCount) {
            throw new ContentException(sprintf('Locale runtime content count mismatch: %s', $locale->tag));
        }

        $this->runtimeIndexes[$locale->tag] = $index;

        return $index;
    }

    /** @return array<string, string> */
    private function buildFoldedLiterals(mixed $translations): array
    {
        if (!is_array($translations)) {
            return [];
        }

        $folded = [];
        foreach ($translations as $candidate => $translation) {
            if (!is_string($candidate) || !is_string($translation) || trim($translation) === '') {
                continue;
            }

            $key = strtolower($candidate);
            if (!isset($folded[$key])) {
                // Preserve the first-match behavior of the former linear scan.
                $folded[$key] = $translation;
            }
        }

        return $folded;
    }

    private function nonEmptyString(mixed $value, string $fallback): string
    {
        return is_string($value) && trim($value) !== '' ? $value : $fallback;
    }

    private function translationStatus(ContentRecord $record, Locale $locale): string
    {
        if ($this->runtime !== null) {
            $index = $this->runtimeIndex($locale);
            $records = Json::objectOrEmpty($index['records'] ?? null);
            $entry = Json::object($records[$record->id] ?? null);
            $status = $entry['status'] ?? null;
            if ($entry === null || !is_string($status)) {
                throw new ContentException(sprintf(
                    'Locale runtime has no status: %s (%s)',
                    $record->id,
                    $locale->tag
                ));
            }

            return $status;
        }

        if ($this->recordStatus === null) {
            $this->recordStatus = Json::readObject($this->localeDirectory . '/record-status.json');
        }
        $records = $this->recordStatus['records'] ?? [];
        $recordStatus = is_array($records) ? ($records[$record->id] ?? null) : null;
        $localeStatus = is_array($recordStatus) ? ($recordStatus[$locale->tag] ?? null) : null;
        $status = is_array($localeStatus) ? ($localeStatus['status'] ?? null) : null;

        return is_string($status) ? $status : 'availability_notice';
    }

    /** @param array<string, mixed> $value */
    private function requiredString(array $value, string $key, string $label): string
    {
        $candidate = $value[$key] ?? null;
        if (!is_string($candidate) || $candidate === '') {
            throw new ContentException(sprintf('Generated runtime %s has no valid %s.', $label, $key));
        }

        return $candidate;
    }

    /** @param array<string, mixed> $value */
    private function requiredHash(array $value, string $key, string $label): string
    {
        $candidate = $this->requiredString($value, $key, $label);
        if (preg_match('/\A[a-f0-9]{64}\z/D', $candidate) !== 1) {
            throw new ContentException(sprintf('Generated runtime %s has an invalid %s.', $label, $key));
        }

        return $candidate;
    }

    /** @param array<string, mixed> $value */
    private function requiredPositiveInteger(array $value, string $key, string $label): int
    {
        $candidate = $value[$key] ?? null;
        if (!is_int($candidate) || $candidate < 1) {
            throw new ContentException(sprintf('Generated runtime %s has no valid %s.', $label, $key));
        }

        return $candidate;
    }
}
