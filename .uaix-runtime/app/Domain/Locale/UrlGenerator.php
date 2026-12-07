<?php

declare(strict_types=1);

namespace Uaix\Domain\Locale;

final class UrlGenerator
{
    /** @var list<string> */
    private const ROOT_PREFIXES = [
        '.well-known/',
        'assets/',
        'downloads/',
        'wp-content/',
        'wp-json/',
    ];

    public function __construct(private readonly LocaleRepository $locales)
    {
    }

    public function localized(Locale $locale, string $target = ''): string
    {
        $target = trim($target);
        if ($target === '' || $target === '/') {
            return '/' . $locale->urlTag . '/';
        }
        if (
            str_starts_with($target, '#')
            || str_starts_with($target, '?')
            || preg_match('~^[a-z][a-z0-9+.-]*:~i', $target) === 1
            || str_starts_with($target, '//')
        ) {
            return $target;
        }

        $target = ltrim($target, '/');
        [$path, $suffix] = $this->splitSuffix($target);
        $lowerPath = strtolower($path);
        foreach ($this->locales->all() as $supportedLocale) {
            if (
                $lowerPath === $supportedLocale->urlTag
                || str_starts_with($lowerPath, $supportedLocale->urlTag . '/')
            ) {
                return '/' . $path . $suffix;
            }
        }
        foreach (self::ROOT_PREFIXES as $prefix) {
            if (str_starts_with($lowerPath, $prefix)) {
                return '/' . $path . $suffix;
            }
        }
        if (in_array($lowerPath, ['favicon.ico', 'robots.txt', 'sitemap.xml', 'wp-sitemap.xml'], true)) {
            return '/' . $path . $suffix;
        }

        $trailingSlash = $path !== '' && !str_ends_with($path, '/') && !$this->looksLikeFile($path) ? '/' : '';

        return '/' . $locale->urlTag . '/' . $path . $trailingSlash . $suffix;
    }

    /** @return array{string, string} */
    private function splitSuffix(string $target): array
    {
        $offsets = array_filter([
            strpos($target, '?'),
            strpos($target, '#'),
        ], static fn (int|false $offset): bool => $offset !== false);
        if ($offsets === []) {
            return [$target, ''];
        }
        $offset = min($offsets);

        return [substr($target, 0, $offset), substr($target, $offset)];
    }

    private function looksLikeFile(string $path): bool
    {
        $lastSegment = basename($path);

        return str_contains($lastSegment, '.');
    }
}
