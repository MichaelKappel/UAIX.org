<?php

declare(strict_types=1);

namespace Uaix\Infrastructure\Content;

use Uaix\Domain\Locale\Locale;
use Uaix\Exception\ContentException;
use Uaix\Support\Escaper;

final class MemorySurfaceRenderer
{
    public function __construct(private readonly SurfaceRenderSupport $support)
    {
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderMemoryBundle(string $variant, Locale $locale, callable $translate): string
    {
        $bundle = $this->findBundle($variant);
        $package = $this->findBundlePackage($variant);
        $route = $this->findBundleRoute($variant);
        $fileCount = $this->support->displayInteger($bundle['canonical_file_count'] ?? $package['files'] ?? null);
        $fingerprint = $this->support->stringValue($bundle['fingerprint'] ?? null);
        $path = $this->support->stringValue($route['path'] ?? null);
        $downloadUrl = $path === '' ? '' : '/' . $locale->urlTag . $path;

        $html = '<section class="uaix-bundle-samples" aria-label="'
            . Escaper::attribute($this->support->stringValue($bundle['label'] ?? null)) . '" data-bundle-variant="'
            . Escaper::attribute($variant) . '" data-bundle-fingerprint="' . Escaper::attribute($fingerprint) . '">';
        $html .= '<div class="uaix-bundle-samples__header"><div><p class="uaix-bundle-samples__eyebrow">'
            . $this->support->translated($translate, 'Live Starter Bundle') . '</p><h3>'
            . $this->support->translated($translate, $this->support->stringValue($bundle['label'] ?? null)) . '</h3>';
        $html .= '<p>' . $this->support->translated(
            $translate,
            'This deterministic package is built from the checked-in canonical file set '
                . 'and verified by size and SHA-256 metadata.'
        ) . '</p></div>';
        if ($downloadUrl !== '') {
            $html .= '<a class="uaix-bundle-samples__download" href="' . Escaper::attribute($downloadUrl)
                . '" download>' . $this->support->translated($translate, 'Download ZIP') . '</a>';
        }
        $html .= '</div><div class="uaix-bundle-samples__meta">';
        $html .= '<span>' . Escaper::html($fileCount) . ' '
            . $this->support->translated($translate, 'files') . '</span>';
        $html .= '<span><code>'
            . Escaper::html($this->support->stringValue($bundle['filename'] ?? null)) . '</code></span>';
        $html .= '<span>' . $this->support->translated($translate, 'Bundle ID') . ' <code>' . Escaper::html($variant)
            . '</code></span>';
        $html .= '<span>' . $this->support->translated($translate, 'Manifest fingerprint') . ' <code>'
            . Escaper::html(substr($fingerprint, 0, 16)) . '</code></span></div>';
        $html .= '<div class="uaix-bundle-samples__files"><details class="uaix-bundle-samples__file">';
        $html .= '<summary>' . $this->support->translated($translate, 'Verified package record') . '</summary>';
        $html .= '<dl class="document-register uai-protocol-register">';
        $html .= $this->support->definitionRow(
            'Bytes',
            $this->support->displayInteger($package['bytes'] ?? null),
            $translate
        );
        $html .= $this->support->definitionRow(
            'SHA-256',
            $this->support->stringValue($package['sha256'] ?? null),
            $translate
        );
        $html .= $this->support->definitionRow(
            'Package family',
            $this->support->stringValue($bundle['package_family_name'] ?? null),
            $translate
        );
        $html .= '</dl></details></div></section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderMemoryBundleCatalog(Locale $locale, callable $translate): string
    {
        $wizard = $this->support->document('api/ai-memory-package-wizard.bootstrap.json');
        $bundles = $this->support->listOfObjects($wizard['bundles'] ?? null, 64);
        usort(
            $bundles,
            fn (array $left, array $right): int => $this->support->integerValue($left['display_order'] ?? null)
                <=> $this->support->integerValue($right['display_order'] ?? null)
        );

        $html = '<section class="uaix-memory-chooser" aria-label="'
            . Escaper::attribute($translate('AI Memory bundle chooser')) . '"><h3>'
            . $this->support->translated($translate, 'Choose the right AI Memory configuration') . '</h3><p>'
            . $this->support->translated(
                $translate,
                'Supported starter bundles are deterministic presets over one canonical package contract.'
            ) . '</p><div class="uaix-memory-chooser__table-wrap"><table class="uaix-memory-chooser__table">';
        $html .= '<thead><tr>';
        foreach (['Configuration', 'Package family', 'Canonical files', 'Download'] as $heading) {
            $html .= '<th scope="col">' . $this->support->translated($translate, $heading) . '</th>';
        }
        $html .= '</tr></thead><tbody>';
        foreach ($bundles as $bundle) {
            $id = $this->support->stringValue($bundle['id'] ?? null);
            if ($id === '') {
                throw new ContentException('AI Memory bundle catalog contains an empty bundle identifier.');
            }
            $route = $this->findBundleRoute($id);
            $path = $this->support->stringValue($route['path'] ?? null);
            $url = $path === '' ? '' : '/' . $locale->urlTag . $path;
            $html .= '<tr data-bundle-id="' . Escaper::attribute($id) . '"><th scope="row"><strong>'
                . $this->support->translated($translate, $this->support->stringValue($bundle['label'] ?? null))
                . '</strong><br><code>' . Escaper::html($id) . '</code></th>';
            $html .= '<td>' . $this->support->translated(
                $translate,
                $this->support->stringValue($bundle['package_family_name'] ?? null)
            ) . '</td>';
            $html .= '<td>'
                . Escaper::html($this->support->displayInteger($bundle['canonical_file_count'] ?? null)) . '</td>';
            $html .= '<td><a class="uaix-memory-chooser__download" href="' . Escaper::attribute($url)
                . '" download>' . Escaper::html($this->support->stringValue($bundle['filename'] ?? null))
                . '</a></td></tr>';
        }
        $html .= '</tbody></table></div></section>';

        return $html;
    }

    /**
     * @param callable(string): string $translate
     */
    public function renderWizardEntryPaths(Locale $locale, callable $translate): string
    {
        $wizard = $this->support->document('api/ai-memory-package-wizard.bootstrap.json');
        $options = $this->support->objectValue($wizard['setup_url_options'] ?? null);
        $memoryOptions = $this->support->listOfObjects($options['long_term_memory_options'] ?? null, 32);
        $wizardUrl = '/' . $locale->urlTag . '/tools/ai-memory-package-wizard/';
        $builderUrl = '/' . $locale->urlTag . '/tools/ai-memory-setup-url-builder/';

        $html = '<div class="uaix-wizard-entry-paths" aria-label="'
            . Escaper::attribute($translate('Human and AI wizard entry paths')) . '">';
        $html .= $this->wizardEntryCard(
            $wizardUrl . '?loops=1',
            '/assets/promos/uai-human-wizard-transparent.png',
            'Human visual entry for the UAI AI Memory Package Wizard',
            'Human wizard',
            'Use the visible package flow',
            'Choose a preset, review generated files, copy a pickup URL or prompt, and download the package.',
            960,
            507,
            $translate
        );
        $html .= $this->wizardEntryCard(
            $builderUrl,
            '/assets/promos/uai-for-agents-wizard-transparent.png',
            'AI agent visual entry for the AI Memory Setup URL Builder',
            'AI agent setup',
            'Build the agent setup URL',
            'Compose the exact Wizard URL and a tailored Create or Update prompt for an agent.',
            960,
            569,
            $translate
        );
        $html .= '</div><div class="uaix-wizard-language-note"><h2>'
            . $this->support->translated($translate, 'Human UI and visitor AI digest') . '</h2><p>'
            . $this->support->translated(
                $translate,
                'Humans use the visible wizard. Visiting agents can read the embedded machine digest '
                    . 'on the same page; the stable keys and visible controls resolve the same presets '
                    . 'and support boundaries.'
            ) . '</p><ul class="resource-links resource-links--stacked uaix-wizard-agent-urls">';
        foreach ($memoryOptions as $option) {
            $queryValue = $this->support->stringValue($option['query_value'] ?? null);
            $url = $wizardUrl . '?loops=1';
            if ($queryValue !== '') {
                $url .= '&amp;memory=' . rawurlencode($queryValue);
            }
            $html .= '<li><a href="' . Escaper::attribute($url) . '"><span>'
                . $this->support->translated($translate, $this->support->stringValue($option['label'] ?? null))
                . '</span><small><code>' . Escaper::html(html_entity_decode($url, ENT_QUOTES | ENT_HTML5, 'UTF-8'))
                . '</code> ' . $this->support->translated(
                    $translate,
                    $this->support->stringValue($option['description'] ?? null)
                ) . '</small></a></li>';
        }
        $html .= '</ul>' . $this->support->actions(
            [
                ['label' => 'Open the setup URL builder', 'url' => $builderUrl],
                ['label' => 'Open the package Wizard', 'url' => $wizardUrl . '?loops=1'],
            ],
            $translate
        ) . '</div>';

        return $html;
    }

    /** @return array<string, mixed> */
    private function findBundle(string $variant): array
    {
        if (preg_match('/^[a-z0-9-]{1,64}$/D', $variant) !== 1) {
            throw new ContentException('AI Memory bundle variant is invalid.');
        }
        $wizard = $this->support->document('api/ai-memory-package-wizard.bootstrap.json');
        foreach ($this->support->listOfObjects($wizard['bundles'] ?? null, 64) as $bundle) {
            if ($this->support->stringValue($bundle['id'] ?? null) === $variant) {
                return $bundle;
            }
        }

        throw new ContentException(sprintf('Unsupported AI Memory bundle variant: %s.', $variant));
    }

    /**
     * @param callable(string): string $translate
     */
    private function wizardEntryCard(
        string $url,
        string $image,
        string $alt,
        string $label,
        string $title,
        string $description,
        int $width,
        int $height,
        callable $translate
    ): string {
        return '<figure class="uaix-wizard-entry-card"><a href="' . Escaper::attribute($url) . '"><img src="'
            . Escaper::attribute($image) . '" width="' . Escaper::attribute($width) . '" height="'
            . Escaper::attribute($height) . '" loading="lazy" decoding="async" alt="'
            . Escaper::attribute($translate($alt)) . '"></a><figcaption><span>'
            . $this->support->translated($translate, $label) . '</span><strong>'
            . $this->support->translated($translate, $title) . '</strong><small>'
            . $this->support->translated($translate, $description) . '</small></figcaption></figure>';
    }

    /** @return array<string, mixed> */
    private function findBundlePackage(string $variant): array
    {
        $downloads = $this->support->document('wizard/download-routes.json');
        foreach ($this->support->listOfObjects($downloads['packages'] ?? null, 64) as $package) {
            if (
                $this->support->stringValue($package['kind'] ?? null) === 'ai-memory-bundle'
                && $this->support->stringValue($package['variant'] ?? null) === $variant
            ) {
                return $package;
            }
        }

        throw new ContentException(sprintf('AI Memory package integrity is missing for variant: %s.', $variant));
    }

    /** @return array<string, mixed> */
    private function findBundleRoute(string $variant): array
    {
        $downloads = $this->support->document('wizard/download-routes.json');
        foreach ($this->support->listOfObjects($downloads['routes'] ?? null, 64) as $route) {
            if (
                $this->support->stringValue($route['kind'] ?? null) === 'ai-memory-bundle'
                && $this->support->stringValue($route['variant'] ?? null) === $variant
            ) {
                return $route;
            }
        }

        throw new ContentException(sprintf('AI Memory download route is missing for variant: %s.', $variant));
    }
}
