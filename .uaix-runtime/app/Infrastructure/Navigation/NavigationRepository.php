<?php

declare(strict_types=1);

namespace Uaix\Infrastructure\Navigation;

use Uaix\Support\Json;

final class NavigationRepository
{
    /** @var array<string, list<array<string, mixed>>>|null */
    private ?array $groups = null;

    public function __construct(private readonly string $navigationFile)
    {
    }

    /** @return list<array<string, mixed>> */
    public function group(string $name): array
    {
        $this->load();

        return $this->groups[$name] ?? [];
    }

    private function load(): void
    {
        if ($this->groups !== null) {
            return;
        }

        $this->groups = [];
        if (!is_file($this->navigationFile)) {
            $this->groups = $this->fallback();

            return;
        }

        $document = Json::readObject($this->navigationFile);
        foreach (['utility', 'primary', 'footer', 'sidebar'] as $group) {
            $items = $document[$group] ?? [];
            $entries = [];
            foreach (Json::list($items) ?? [] as $item) {
                $entry = Json::object($item);
                if ($entry !== null) {
                    $entries[] = $entry;
                }
            }
            $this->groups[$group] = $entries;
        }
    }

    /** @return array<string, list<array<string, mixed>>> */
    private function fallback(): array
    {
        return [
            'utility' => [
                ['label' => 'Get Started', 'path' => 'get-started'],
                ['label' => 'API Reference', 'path' => 'tools/api-reference'],
                ['label' => 'News', 'path' => 'news'],
            ],
            'primary' => [
                ['label' => 'UAI-1', 'path' => 'specification/uai-1'],
                ['label' => 'Schemas', 'path' => 'schemas'],
                ['label' => 'Registry', 'path' => 'registry'],
                ['label' => 'Examples', 'path' => 'examples'],
                ['label' => 'Tools', 'path' => 'tools'],
                ['label' => 'AI Memory', 'path' => 'ai-memory'],
                ['label' => 'Governance', 'path' => 'governance'],
            ],
            'footer' => [
                ['label' => 'About', 'path' => 'about'],
                ['label' => 'References', 'path' => 'about/references'],
                ['label' => 'Accessibility', 'path' => 'governance/accessibility'],
                ['label' => 'Privacy and Data', 'path' => 'governance/privacy-and-data'],
            ],
            'sidebar' => [],
        ];
    }
}
