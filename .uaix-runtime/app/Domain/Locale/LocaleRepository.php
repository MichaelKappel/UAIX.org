<?php

declare(strict_types=1);

namespace Uaix\Domain\Locale;

use InvalidArgumentException;

final class LocaleRepository
{
    /** @var array<string, Locale> */
    private array $byUrlTag = [];

    /** @var array<string, Locale> */
    private array $byTag = [];

    private Locale $defaultLocale;

    /** @param list<Locale> $locales */
    public function __construct(array $locales)
    {
        $default = null;
        foreach ($locales as $locale) {
            $tag = strtolower($locale->tag);
            $urlTag = strtolower($locale->urlTag);
            if (
                $locale->tag === ''
                || $locale->urlTag === ''
                || isset($this->byTag[$tag])
                || isset($this->byUrlTag[$urlTag])
            ) {
                throw new InvalidArgumentException('Locales must have unique non-empty tags and URL tags.');
            }
            if ($locale->default) {
                if ($default !== null) {
                    throw new InvalidArgumentException('Exactly one locale must be the default.');
                }
                $default = $locale;
            }
            $this->byTag[$tag] = $locale;
            $this->byUrlTag[$urlTag] = $locale;
        }
        if ($default === null) {
            throw new InvalidArgumentException('Exactly one locale must be the default.');
        }
        $this->defaultLocale = $default;
    }

    public function find(string $urlTag): ?Locale
    {
        return $this->byUrlTag[strtolower($urlTag)] ?? null;
    }

    public function default(): Locale
    {
        return $this->defaultLocale;
    }

    /** @return list<Locale> */
    public function all(): array
    {
        return array_values($this->byUrlTag);
    }

    public function routePattern(): string
    {
        return implode('|', array_map(
            static fn (Locale $locale): string => preg_quote($locale->urlTag, '~'),
            $this->all()
        ));
    }
}
