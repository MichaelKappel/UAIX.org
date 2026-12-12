<?php

declare(strict_types=1);

namespace Uaix\Infrastructure\Content;

use Uaix\Domain\Locale\Locale;
use Uaix\Exception\ContentException;
use Uaix\Support\Escaper;

final class SurfaceRenderSupport
{
    public function __construct(private readonly SurfaceDocumentRepository $documents)
    {
    }

    /**
     * @param callable(string): string $translate
     */
    public function sectionStart(
        string $eyebrow,
        string $title,
        string $description,
        callable $translate,
        ?string $headingId = null
    ): string {
        return '<section class="institutional-section uai-protocol-surface"><div class="institutional-section__header">'
            . '<p class="section__eyebrow">' . $this->translated($translate, $eyebrow) . '</p><h2'
            . ($headingId === null ? '' : ' id="' . Escaper::attribute($headingId) . '"') . '>'
            . $this->translated($translate, $title) . '</h2><p>'
            . $this->translated($translate, $description) . '</p></div>';
    }

    /**
     * @param callable(string): string $translate
     */
    public function cardStart(string $label, string $title, callable $translate): string
    {
        return '<article class="institutional-card institutional-card--dense uai-protocol-card">'
            . '<p class="institutional-card__label">' . $this->translated($translate, $label) . '</p><h3>'
            . $this->translated($translate, $title) . '</h3>';
    }

    /**
     * @param array<string, string> $rows
     * @param callable(string): string $translate
     */
    public function registerRows(array $rows, callable $translate): string
    {
        $html = '<dl class="document-register uai-protocol-register">';
        foreach ($rows as $label => $value) {
            $html .= $this->definitionRow($label, $value, $translate);
        }

        return $html . '</dl>';
    }

    /**
     * @param callable(string): string $translate
     */
    public function definitionRow(string $label, string $value, callable $translate): string
    {
        return '<div class="document-register__row"><dt>' . $this->translated($translate, $label)
            . '</dt><dd>' . Escaper::html($value) . '</dd></div>';
    }

    /**
     * @param list<array{label: string, url: string}> $actions
     * @param callable(string): string $translate
     */
    public function actions(array $actions, callable $translate): string
    {
        $html = '<div class="uai-protocol-actions">';
        foreach ($actions as $index => $action) {
            if ($action['url'] === '') {
                continue;
            }
            $class = $index === 0 ? 'uaix-button uaix-button--secondary' : 'uaix-button uaix-button--ghost';
            $html .= '<a class="' . $class . '" href="' . Escaper::attribute($action['url']) . '">'
                . $this->translated($translate, $action['label']) . '</a>';
        }

        return $html . '</div>';
    }

    /** @return array<string, mixed> */
    public function document(string $key): array
    {
        return $this->documents->document($key);
    }

    /** @return array<string, mixed> */
    public function objectValue(mixed $value): array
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

    /** @return list<array<string, mixed>> */
    public function listOfObjects(mixed $value, int $maximumItems): array
    {
        if (!is_array($value) || !array_is_list($value) || count($value) > $maximumItems) {
            throw new ContentException('Expected a bounded object list in checked-in content-surface data.');
        }

        $objects = [];
        foreach ($value as $entry) {
            $objects[] = $this->objectValue($entry);
        }

        return $objects;
    }

    /** @return list<string> */
    public function stringList(mixed $value, int $maximumItems): array
    {
        if (!is_array($value) || !array_is_list($value) || count($value) > $maximumItems) {
            throw new ContentException('Expected a bounded string list in checked-in content-surface data.');
        }

        $strings = [];
        foreach ($value as $entry) {
            if (!is_string($entry)) {
                throw new ContentException('Expected a string in checked-in content-surface data.');
            }
            $strings[] = $entry;
        }

        return $strings;
    }

    public function stringValue(mixed $value): string
    {
        if ($value === null) {
            return '';
        }
        if (!is_string($value) && !is_int($value) && !is_float($value)) {
            throw new ContentException('Expected a scalar string value in checked-in content-surface data.');
        }

        return (string) $value;
    }

    public function integerValue(mixed $value): int
    {
        if (!is_int($value)) {
            throw new ContentException('Expected an integer in checked-in content-surface data.');
        }

        return $value;
    }

    public function displayInteger(mixed $value): string
    {
        return (string) $this->integerValue($value);
    }

    public function url(mixed $value, Locale $locale, bool $localizePage = false): string
    {
        $url = $this->stringValue($value);
        if ($url === '') {
            return '';
        }
        if (preg_match('/[\x00-\x1F\x7F\\\\]/', $url) === 1) {
            throw new ContentException('Unsafe URL in checked-in content-surface data.');
        }
        if (str_starts_with($url, '/')) {
            if (str_starts_with($url, '//')) {
                throw new ContentException('Protocol-relative URLs are not allowed in content surfaces.');
            }
            $relative = $url;
        } else {
            $parts = parse_url($url);
            if (
                !is_array($parts)
                || strtolower($this->stringValue($parts['scheme'] ?? null)) !== 'https'
                || strtolower($this->stringValue($parts['host'] ?? null)) !== 'uaix.org'
            ) {
                throw new ContentException('Only same-site HTTPS URLs are allowed in content surfaces.');
            }
            $relative = $this->stringValue($parts['path'] ?? '/') ?: '/';
            $query = $this->stringValue($parts['query'] ?? null);
            $fragment = $this->stringValue($parts['fragment'] ?? null);
            $relative .= $query === '' ? '' : '?' . $query;
            $relative .= $fragment === '' ? '' : '#' . $fragment;
        }

        if ($localizePage) {
            $relative = (string) preg_replace('#^/en-us(?=/|$)#i', '/' . $locale->urlTag, $relative);
        }
        if (
            !str_starts_with($relative, '/')
            || preg_match('~[\x00-\x20\x7F<>"{}|^`\\\\]~', $relative) === 1
        ) {
            throw new ContentException('Unsafe same-site path in checked-in content-surface data.');
        }

        return $relative;
    }

    /**
     * @param callable(string): string $translate
     */
    public function translated(callable $translate, string $source): string
    {
        return Escaper::html($translate($source));
    }
}
