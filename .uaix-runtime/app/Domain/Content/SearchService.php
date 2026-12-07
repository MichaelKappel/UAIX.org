<?php

declare(strict_types=1);

namespace Uaix\Domain\Content;

use Uaix\Domain\Locale\Locale;
use Uaix\Domain\Locale\LocaleContentService;

final class SearchService
{
    public const MAXIMUM_QUERY_BYTES = 256;

    public const MAXIMUM_RESULTS = 50;

    /** @var list<string> */
    public const SURFACES = ['all', 'core-record', 'launch-kit', 'trust', 'news'];

    public function __construct(
        private readonly ContentRepository $content,
        private readonly LocaleContentService $localizer
    ) {
    }

    /** @return list<SearchResult> */
    public function search(string $query, string $surface, Locale $locale): array
    {
        $query = trim($query);
        if ($query === '' || strlen($query) > self::MAXIMUM_QUERY_BYTES) {
            return [];
        }
        $surface = in_array($surface, self::SURFACES, true) ? $surface : 'all';
        $needle = $this->fold($query);
        $compactNeedle = $this->compact($needle);
        if ($compactNeedle === '') {
            return [];
        }
        $slugNeedle = preg_replace('/[^a-z0-9]+/i', '-', $query) ?? '';
        $slugNeedle = strtolower(trim($slugNeedle, '-'));
        $results = [];

        // Search is an intentional publication-wide operation. Select the
        // verified canonical locale body map once instead of opening one
        // generated record shard per candidate.
        $this->localizer->prepareBulk($locale);

        foreach ($this->content->all() as $record) {
            if (!$record->search) {
                continue;
            }
            $recordSurface = $this->surface($record);
            if ($surface !== 'all' && $surface !== $recordSurface) {
                continue;
            }

            $localized = $this->localizer->localize($record, $locale);
            $title = $this->fold($localized->title);
            $excerpt = $this->fold($localized->excerpt);
            $plainBody = $this->fold(strip_tags($localized->html));
            $slug = strtolower($record->slug);
            $documentCode = $this->fold($record->documentCode);
            $compactDocumentCode = $this->compact($documentCode);
            $matchScore = 0;
            if ($documentCode === $needle) {
                $matchScore += 1600;
            }
            if ($compactDocumentCode === $compactNeedle) {
                $matchScore += 1450;
            }
            if ($title === $needle) {
                $matchScore += 1300;
            }
            if ($slugNeedle !== '' && $slug === $slugNeedle) {
                $matchScore += 1150;
            }
            if (str_contains($documentCode, $needle)) {
                $matchScore += 280;
            }
            if (str_contains($compactDocumentCode, $compactNeedle)) {
                $matchScore += 240;
            }
            if (str_contains($title, $needle)) {
                $matchScore += 180;
            }
            if ($slugNeedle !== '' && str_contains($slug, $slugNeedle)) {
                $matchScore += 130;
            }
            if (str_contains($excerpt, $needle)) {
                $matchScore += 80;
            }
            if (str_contains($plainBody, $needle)) {
                $matchScore += 20;
            }
            if ($matchScore === 0) {
                continue;
            }

            $score = $matchScore;
            $score += $record->type === 'page' ? 90 : 10;
            $score += match ($recordSurface) {
                'core-record' => 360,
                'launch-kit' => 240,
                'trust' => 160,
                default => 0,
            };

            $results[] = new SearchResult($localized, $score, $recordSurface);
        }

        usort(
            $results,
            static fn (SearchResult $left, SearchResult $right): int => $right->score <=> $left->score
                ?: strcmp($left->content->title, $right->content->title)
        );

        return array_slice($results, 0, self::MAXIMUM_RESULTS);
    }

    public function surface(ContentRecord $record): string
    {
        if ($record->type === 'post') {
            return 'news';
        }
        $root = explode('/', $record->path)[0];

        return match ($root) {
            'spec', 'specification', 'standards', 'schemas', 'registry', 'examples' => 'core-record',
            'get-started', 'ai-memory', 'tools', 'implementations' => 'launch-kit',
            'governance', 'about', 'press' => 'trust',
            default => 'all',
        };
    }

    private function fold(string $value): string
    {
        $value = html_entity_decode($value, ENT_QUOTES | ENT_HTML5, 'UTF-8');
        $value = preg_replace('/\s+/u', ' ', trim($value)) ?? trim($value);

        return function_exists('mb_strtolower') ? mb_strtolower($value, 'UTF-8') : strtolower($value);
    }

    private function compact(string $value): string
    {
        return preg_replace('/[^\p{L}\p{N}]+/u', '', $value) ?? '';
    }
}
