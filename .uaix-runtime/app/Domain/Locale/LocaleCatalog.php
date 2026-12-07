<?php

declare(strict_types=1);

namespace Uaix\Domain\Locale;

use Uaix\Exception\ConfigurationException;
use Uaix\Support\Json;

final class LocaleCatalog
{
    private const SCHEMA = 'uaix.locale-catalog.v1';

    /**
     * @param list<array{
     *     tag: string,
     *     url_tag: string,
     *     language: string,
     *     native_name: string,
     *     import_name: string,
     *     default: bool,
     *     right_to_left: bool
     * }> $locales
     * @param list<array{url_tag: string, target_url_tag: string}> $compatibilityAliases
     */
    private function __construct(
        private readonly array $locales,
        private readonly array $compatibilityAliases
    ) {
    }

    public static function load(string $path): self
    {
        $document = Json::readObject($path);
        if (($document['schema'] ?? null) !== self::SCHEMA) {
            throw new ConfigurationException('Locale catalog schema is missing or unsupported.');
        }

        $records = Json::list($document['locales'] ?? null);
        if ($records === null || $records === []) {
            throw new ConfigurationException('Locale catalog must declare at least one locale.');
        }

        $locales = [];
        $enabledTags = [];
        $enabledUrlTags = [];
        $allTags = [];
        $allUrlTags = [];
        $defaultCount = 0;
        foreach ($records as $index => $value) {
            $record = Json::object($value);
            if ($record === null) {
                throw new ConfigurationException(sprintf('Locale catalog record %d must be an object.', $index));
            }
            $tag = self::requiredString($record, 'tag', $index);
            $urlTag = self::requiredString($record, 'url_tag', $index);
            $language = self::requiredString($record, 'language', $index);
            $nativeName = self::requiredString($record, 'native_name', $index);
            $importName = self::requiredString($record, 'import_name', $index);
            $enabled = self::requiredBoolean($record, 'enabled', $index);
            $default = self::requiredBoolean($record, 'default', $index);
            $rightToLeft = self::requiredBoolean($record, 'right_to_left', $index);
            if (preg_match('/\A[a-z]{2,3}(?:-[A-Z][a-z]{3})?-[A-Z]{2}\z/D', $tag) !== 1) {
                throw new ConfigurationException(sprintf('Locale catalog tag is invalid: %s', $tag));
            }
            if (
                preg_match('/\A[a-z]{2,3}(?:-[a-z]{4})?-[a-z]{2}\z/D', $urlTag) !== 1
                || $urlTag !== strtolower($tag)
            ) {
                throw new ConfigurationException(sprintf('Locale catalog URL tag is invalid: %s', $urlTag));
            }
            $normalizedTag = strtolower($tag);
            if (isset($allTags[$normalizedTag]) || isset($allUrlTags[$urlTag])) {
                throw new ConfigurationException(sprintf('Locale catalog contains a duplicate locale: %s', $tag));
            }
            $allTags[$normalizedTag] = true;
            $allUrlTags[$urlTag] = true;
            if (!$enabled) {
                if ($default) {
                    throw new ConfigurationException(sprintf('Disabled locale cannot be the default: %s', $tag));
                }
                continue;
            }
            $enabledTags[$normalizedTag] = true;
            $enabledUrlTags[$urlTag] = true;
            $defaultCount += $default ? 1 : 0;
            $locales[] = [
                'tag' => $tag,
                'url_tag' => $urlTag,
                'language' => $language,
                'native_name' => $nativeName,
                'import_name' => $importName,
                'default' => $default,
                'right_to_left' => $rightToLeft,
            ];
        }
        if ($locales === [] || $defaultCount !== 1) {
            throw new ConfigurationException(
                'Locale catalog must contain enabled locales and exactly one enabled default.'
            );
        }

        $aliases = [];
        $seenAliases = [];
        foreach (Json::list($document['compatibility_aliases'] ?? null) ?? [] as $index => $value) {
            $record = Json::object($value);
            if ($record === null) {
                throw new ConfigurationException(sprintf('Locale compatibility alias %d must be an object.', $index));
            }
            $urlTag = self::requiredString($record, 'url_tag', $index, 'compatibility alias');
            $targetUrlTag = self::requiredString($record, 'target_url_tag', $index, 'compatibility alias');
            if (
                preg_match('/\A[a-z]{2,3}(?:-[a-z]{4})?-[a-z]{2}\z/D', $urlTag) !== 1
                || isset($seenAliases[$urlTag])
                || isset($enabledUrlTags[$urlTag])
                || !isset($enabledUrlTags[$targetUrlTag])
            ) {
                throw new ConfigurationException(sprintf('Locale compatibility alias is invalid: %s', $urlTag));
            }
            $seenAliases[$urlTag] = true;
            $aliases[] = ['url_tag' => $urlTag, 'target_url_tag' => $targetUrlTag];
        }

        return new self($locales, $aliases);
    }

    /**
     * @return list<array{
     *     tag: string,
     *     url_tag: string,
     *     language: string,
     *     native_name: string,
     *     import_name: string,
     *     default: bool,
     *     right_to_left: bool
     * }>
     */
    public function locales(): array
    {
        return $this->locales;
    }

    /**
     * @return array{
     *     tag: string,
     *     url_tag: string,
     *     language: string,
     *     native_name: string,
     *     import_name: string,
     *     default: bool,
     *     right_to_left: bool
     * }
     */
    public function defaultLocale(): array
    {
        foreach ($this->locales as $locale) {
            if ($locale['default']) {
                return $locale;
            }
        }

        throw new ConfigurationException('Validated locale catalog has no default locale.');
    }

    /** @return list<array{url_tag: string, target_url_tag: string}> */
    public function compatibilityAliases(): array
    {
        return $this->compatibilityAliases;
    }

    /** @param array<string, mixed> $record */
    private static function requiredString(
        array $record,
        string $key,
        int $index,
        string $kind = 'record'
    ): string {
        $value = $record[$key] ?? null;
        if (!is_string($value) || trim($value) === '') {
            throw new ConfigurationException(sprintf('Locale catalog %s %d requires %s.', $kind, $index, $key));
        }

        return $value;
    }

    /** @param array<string, mixed> $record */
    private static function requiredBoolean(array $record, string $key, int $index): bool
    {
        $value = $record[$key] ?? null;
        if (!is_bool($value)) {
            throw new ConfigurationException(sprintf('Locale catalog record %d requires boolean %s.', $index, $key));
        }

        return $value;
    }
}
