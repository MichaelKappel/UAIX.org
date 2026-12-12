<?php

declare(strict_types=1);

namespace Uaix\Infrastructure\View;

use Uaix\Domain\Locale\Locale;
use Uaix\Domain\Locale\LocaleContentService;
use Uaix\Domain\Locale\LocaleRepository;
use Uaix\Domain\Locale\LocalizedContent;
use Uaix\Domain\Locale\UrlGenerator;
use Uaix\Domain\Seo\SeoMetadata;
use Uaix\Http\Response;
use Uaix\Infrastructure\Navigation\NavigationRepository;
use Uaix\Support\Escaper;

final class PageRenderer
{
    /** @param array<string, mixed> $site */
    public function __construct(
        private readonly ViewRenderer $views,
        private readonly LocaleRepository $locales,
        private readonly UrlGenerator $urls,
        private readonly LocaleContentService $localizer,
        private readonly NavigationRepository $navigation,
        private readonly array $site
    ) {
    }

    /** @param array<string, string> $headers */
    public function response(
        string $body,
        Locale $locale,
        SeoMetadata $metadata,
        string $requestPath,
        ?LocalizedContent $content = null,
        bool $unprefixed = false,
        int $status = 200,
        array $headers = [],
        string $cspNonce = ''
    ): Response {
        $pack = $this->localizer->pack($locale);
        $body = self::repairKnownSourceMarkupDefects($body);
        $body = self::prepareAccessibleTables($body);
        $body = $this->focusableOverflowRegions($body);
        $html = $this->views->render('layout.php', [
            'body' => $body,
            'content' => $content,
            'metadata' => $metadata,
            'locale' => $locale,
            'locales' => $this->locales->all(),
            'navigation' => $this->navigation,
            'requestPath' => $requestPath,
            'unprefixed' => $unprefixed,
            'site' => $this->site,
            'cspNonce' => $cspNonce,
            'url' => fn (string $target = ''): string => $this->urls->localized($locale, $target),
            't' => fn (string $source): string => $this->localizer->literal($pack, $source),
            'escape' => static fn (mixed $value): string => Escaper::html(is_scalar($value) ? (string) $value : ''),
        ]);

        return Response::html($html, $status, [
            'Cache-Control' => ($this->site['package_identity_required'] ?? false) && ($this->site['package_identity_status'] ?? '') !== 'valid'
                ? 'no-store'
                : (str_contains($requestPath, '/tools/ai-memory-setup-url-builder') || str_contains($requestPath, '/tools/ai-memory-package-wizard') ? 'no-cache, must-revalidate' : 'public, max-age=300, stale-while-revalidate=86400'),
            'Content-Language' => $locale->tag,
            'X-UAIX-Package-Version' => (string) (($this->site['package_version'] ?? '') ?: 'unavailable'),
            'Vary' => 'Accept-Encoding',
            ...$headers,
        ]);
    }

    /**
     * Prepare long-form document HTML without changing its authored prose.
     *
     * @param array<string, string> $labels
     * @return array{content: string, headings: list<array{level: int, id: string, label: string}>}
     */
    public static function prepareDocumentContent(
        string $contentHtml,
        string $documentKey,
        string $anchorBase,
        array $labels
    ): array {
        if (trim($contentHtml) === '') {
            return ['content' => $contentHtml, 'headings' => []];
        }

        // Repair the bounded imported-source defects before heading and code-panel
        // enrichment so those transforms cannot obscure the original safe shape.
        $contentHtml = self::repairKnownSourceMarkupDefects($contentHtml);

        /** @var list<array{level: int, id: string, label: string}> $headings */
        $headings = [];
        /** @var array<string, true> $usedIds */
        $usedIds = [];
        $processedContent = preg_replace_callback(
            '#<h([23])([^>]*)>(.*?)</h\1>#is',
            static function (array $matches) use (&$headings, &$usedIds, $anchorBase, $labels): string {
                $level = (int) $matches[1];
                $attributes = $matches[2];
                $innerHtml = $matches[3];
                $labelHtml = preg_replace(
                    '#<a\b[^>]*class=("|\')[^"\']*entry-heading__permalink[^"\']*\1[^>]*>.*?</a>#is',
                    '',
                    $innerHtml
                );
                $labelHtml = is_string($labelHtml) ? $labelHtml : $innerHtml;
                $label = self::plainText($labelHtml);
                if ($label === '') {
                    return $matches[0];
                }

                $baseId = self::attributeValue($attributes, 'id');
                $attributes = self::withoutAttribute($attributes, 'id');
                $baseId = self::headingSlug($baseId !== '' ? $baseId : $label);
                if ($baseId === '') {
                    $baseId = 'section-' . (count($headings) + 1);
                }

                $headingId = $baseId;
                $suffix = 2;
                while (isset($usedIds[$headingId])) {
                    $headingId = $baseId . '-' . $suffix;
                    ++$suffix;
                }
                $usedIds[$headingId] = true;
                $headings[] = ['level' => $level, 'id' => $headingId, 'label' => $label];

                $attributeHtml = trim($attributes) === '' ? '' : ' ' . trim($attributes);
                $anchorUrl = rtrim($anchorBase, '#') . '#' . rawurlencode($headingId);
                $directLink = sprintf($labels['direct_link_to'] ?? 'Direct link to %s', $label);
                $directLinkTitle = $labels['direct_link_title'] ?? 'Direct link to this section';

                return '<h' . $level . $attributeHtml . ' id="' . Escaper::attribute($headingId) . '">'
                    . '<span class="entry-heading__text">' . $innerHtml . '</span>'
                    . '<a class="entry-heading__permalink" href="' . Escaper::attribute($anchorUrl) . '"'
                    . ' aria-label="' . Escaper::attribute($directLink) . '"'
                    . ' title="' . Escaper::attribute($directLinkTitle) . '">'
                    . '<span aria-hidden="true">#</span></a></h' . $level . '>';
            },
            $contentHtml
        );
        if (!is_string($processedContent)) {
            $processedContent = $contentHtml;
        }

        $codeIndex = 0;
        $safeDocumentKey = self::headingSlug($documentKey);
        if ($safeDocumentKey === '') {
            $safeDocumentKey = 'document';
        }
        $processedWithCodePanels = preg_replace_callback(
            '#<pre([^>]*)>\s*<code([^>]*)>(.*?)</code>\s*</pre>#is',
            static function (array $matches) use (&$codeIndex, $safeDocumentKey, $labels): string {
                ++$codeIndex;
                $preAttributes = $matches[1];
                $codeAttributes = self::withoutAttribute($matches[2], 'id');
                $codeHtml = $matches[3];
                $codeId = 'uaix-code-' . $safeDocumentKey . '-' . $codeIndex;

                if (self::attributeValue($preAttributes, 'tabindex') === '') {
                    $preAttributes .= ' tabindex="0"';
                }
                $preAttributeHtml = trim($preAttributes) === '' ? '' : ' ' . trim($preAttributes);
                $codeAttributeHtml = trim($codeAttributes) === '' ? '' : ' ' . trim($codeAttributes);
                $codeExample = $labels['code_example'] ?? 'Code example';
                $copyCode = $labels['copy_code'] ?? 'Copy code';
                $copied = $labels['copied'] ?? 'Copied';

                return '<div class="entry-code-panel">'
                    . '<div class="entry-code-panel__meta"><span>' . Escaper::html($codeExample) . '</span>'
                    . '<button class="uaix-copy-button" type="button"'
                    . ' aria-controls="' . Escaper::attribute($codeId) . '"'
                    . ' data-copy-target="' . Escaper::attribute($codeId) . '"'
                    . ' data-copied-label="' . Escaper::attribute($copied) . '">'
                    . Escaper::html($copyCode) . '</button></div>'
                    . '<pre' . $preAttributeHtml . '><code id="' . Escaper::attribute($codeId) . '"'
                    . $codeAttributeHtml . '>' . $codeHtml . '</code></pre></div>';
            },
            $processedContent
        );

        return [
            'content' => is_string($processedWithCodePanels) ? $processedWithCodePanels : $processedContent,
            'headings' => $headings,
        ];
    }

    /**
     * Add only table semantics that can be derived without changing authored data cells.
     *
     * An authored caption or scope always wins. A missing caption is derived from the
     * nearest preceding heading. Column scope is added only for a single, simple
     * header row; row scope is added only to an existing leading body-header cell.
     * Ambiguous tables remain unchanged so the conformance gate fails closed.
     */
    public static function prepareAccessibleTables(string $body): string
    {
        if (!str_contains(strtolower($body), '<table')) {
            return $body;
        }

        $currentHeading = '';
        $prepared = preg_replace_callback(
            '#<h([1-6])\b[^>]*>(.*?)</h\1>|<table\b[^>]*>.*?</table>#is',
            static function (array $matches) use (&$currentHeading): string {
                if (($matches[1] ?? '') !== '') {
                    $headingHtml = preg_replace(
                        '#<a\b[^>]*class=("|\')[^"\']*entry-heading__permalink[^"\']*\1[^>]*>.*?</a>#is',
                        '',
                        $matches[2]
                    );
                    $currentHeading = self::plainText(
                        is_string($headingHtml) ? $headingHtml : $matches[2]
                    );

                    return $matches[0];
                }

                return self::prepareAccessibleTable($matches[0], $currentHeading);
            },
            $body
        );

        return is_string($prepared) ? $prepared : $body;
    }

    private static function prepareAccessibleTable(string $table, string $heading): string
    {
        $prepared = $table;
        if (preg_match('#<caption\b#i', $prepared) !== 1 && $heading !== '') {
            $withCaption = preg_replace(
                '#^(<table\b[^>]*>)#i',
                '$1<caption class="screen-reader-text uaix-generated-table-caption">'
                    . Escaper::html($heading) . '</caption>',
                $prepared,
                1
            );
            if (is_string($withCaption)) {
                $prepared = $withCaption;
            }
        }

        $headerSections = [];
        $headerSectionCount = preg_match_all(
            '#<thead\b[^>]*>(.*?)</thead>#is',
            $prepared,
            $headerSections
        );
        if ($headerSectionCount === 1) {
            $headerRows = [];
            $headerRowCount = preg_match_all('#<tr\b[^>]*>(.*?)</tr>#is', $headerSections[1][0], $headerRows);
            $headerRow = $headerRows[1][0] ?? '';
            $simpleHeader = $headerRowCount === 1
                && preg_match('#<(?:td)\b#i', $headerRow) !== 1
                && preg_match('#<(?:th)\b[^>]*\b(?:colspan|rowspan)\s*=#i', $headerRow) !== 1;
            if ($simpleHeader) {
                $withColumnScopes = preg_replace_callback(
                    '#<thead\b(?<attributes>[^>]*)>(?<content>.*?)</thead>#is',
                    static function (array $section): string {
                        $content = preg_replace_callback(
                            '#<th\b(?<attributes>[^>]*)>#i',
                            static function (array $cell): string {
                                if (preg_match('#\bscope\s*=#i', $cell['attributes']) === 1) {
                                    return $cell[0];
                                }

                                return '<th scope="col"' . $cell['attributes'] . '>';
                            },
                            $section['content']
                        );

                        return '<thead' . $section['attributes'] . '>'
                            . (is_string($content) ? $content : $section['content'])
                            . '</thead>';
                    },
                    $prepared,
                    1
                );
                if (is_string($withColumnScopes)) {
                    $prepared = $withColumnScopes;
                }
            }
        }

        $withRowScopes = preg_replace_callback(
            '#<(?<section>tbody|tfoot)\b(?<attributes>[^>]*)>(?<content>.*?)</\k<section>>#is',
            static function (array $section): string {
                $content = preg_replace_callback(
                    '#<tr\b(?<attributes>[^>]*)>(?<content>.*?)</tr>#is',
                    static function (array $row): string {
                        $content = preg_replace_callback(
                            '#^(?<leading>\s*)<th\b(?<attributes>[^>]*)>#i',
                            static function (array $cell): string {
                                if (
                                    preg_match('#\bscope\s*=#i', $cell['attributes']) === 1
                                    || preg_match('#\b(?:colspan|rowspan)\s*=#i', $cell['attributes']) === 1
                                ) {
                                    return $cell[0];
                                }

                                return $cell['leading'] . '<th scope="row"' . $cell['attributes'] . '>';
                            },
                            $row['content'],
                            1
                        );

                        return '<tr' . $row['attributes'] . '>'
                            . (is_string($content) ? $content : $row['content'])
                            . '</tr>';
                    },
                    $section['content']
                );

                return '<' . $section['section'] . $section['attributes'] . '>'
                    . (is_string($content) ? $content : $section['content'])
                    . '</' . $section['section'] . '>';
            },
            $prepared
        );

        return is_string($withRowScopes) ? $withRowScopes : $prepared;
    }

    /**
     * Repair two bounded source defects without changing checked-in import bytes.
     * Any new or ambiguous defect shape remains visible to conformance validation.
     */
    public static function repairKnownSourceMarkupDefects(string $body): string
    {
        $repaired = preg_replace_callback(
            '#<li\b[^>]*>.*?</li>#is',
            static function (array $matches): string {
                $item = $matches[0];
                $opens = preg_match_all('#<strong\b[^>]*>#i', $item);
                $closes = preg_match_all('#</strong\s*>#i', $item);
                if ($opens !== 1 || $closes !== 0) {
                    return $item;
                }

                $closed = preg_replace('#</li>$#i', '</strong></li>', $item, 1);

                return is_string($closed) ? $closed : $item;
            },
            $body
        );
        if (!is_string($repaired)) {
            $repaired = $body;
        }

        $repairedPanels = preg_replace(
            '#(<div\b[^>]*class=("|\')[^"\']*\bentry-code-panel\b[^"\']*\2[^>]*>.*?</pre>)(\s*)(?=<h[1-6]\b)#is',
            '$1</div>$3',
            $repaired
        );

        return is_string($repairedPanels) ? $repairedPanels : $repaired;
    }

    /**
     * Build the visible breadcrumb hierarchy from the canonical content path.
     *
     * @param array<string, string> $labels
     * @return list<array{label: string, path: string, current: bool}>
     */
    public static function documentBreadcrumbs(string $path, string $title, array $labels, ?string $parentPath = null): array
    {
        $items = [['label' => 'UAIX', 'path' => '', 'current' => false]];
        // The declared parent may omit a URL-only grouping segment with no page.
        // Keep the current item's full canonical path while walking real parents.
        $hierarchy = $parentPath !== null && $path !== ''
            ? ($parentPath === '' ? basename($path) : $parentPath . '/' . basename($path))
            : $path;
        $segments = array_values(
            array_filter(explode('/', trim($hierarchy, '/')), static fn (string $part): bool => $part !== '')
        );
        $currentPath = '';
        $lastIndex = count($segments) - 1;
        foreach ($segments as $index => $segment) {
            $currentPath = $currentPath === '' ? $segment : $currentPath . '/' . $segment;
            $current = $index === $lastIndex;
            $items[] = [
                'label' => $current
                    ? $title
                    : ($labels['section:' . $currentPath]
                        ?? $labels['section:' . $segment]
                        ?? self::humanizePathSegment($segment)),
                'path' => $current ? $path : $currentPath,
                'current' => $current,
            ];
        }

        return $items;
    }

    /** @return array<string, string> */
    public static function documentLabels(string $localeTag): array
    {
        $english = [
            'breadcrumb' => 'Breadcrumb',
            'document_folio' => 'Document folio',
            'record' => 'Record',
            'path' => 'Path',
            'use' => 'Use',
            'canonical_record' => 'Canonical public record',
            'document_status' => 'Document status',
            'public_standards_page' => 'Public standards page',
            'status_detail' => 'Published on UAIX as part of the current public standards record',
            'code' => 'Code',
            'surface' => 'Surface',
            'access' => 'Access',
            'public_linkable' => 'Public and linkable',
            'how_to_use' => 'How to use this page',
            'dossier_guidance' => 'Use this page as the canonical public reference for %s '
                . 'and its standards-facing content.',
            'agent_note' => "For agents: apply the relevant guidance to the user's target site or repository. "
                . 'Do not copy this UAIX page, create a page about the guidance, or treat this page as runtime '
                . 'authority unless the user explicitly asks for that output.',
            'in_this_section' => 'In this section',
            'on_this_page' => 'On this page',
            'jump_to_section' => 'Jump to section',
            'code_example' => 'Code example',
            'copy_code' => 'Copy code',
            'copied' => 'Copied',
            'direct_link_to' => 'Direct link to %s',
            'direct_link_title' => 'Direct link to this section',
            'section:about' => 'About',
            'section:ai-memory' => 'AI Memory',
            'section:ai-memory/uai-files' => '.uai Files',
            'section:ai-ready-web' => 'AI-Ready Web',
            'section:evaluation-packets' => 'Evaluation Packets',
            'section:examples' => 'Examples',
            'section:get-started' => 'Get Started',
            'section:governance' => 'Governance',
            'section:guides' => 'Guides',
            'section:implementations' => 'Implementations',
            'section:news' => 'News',
            'section:press' => 'Press',
            'section:registry' => 'Registry',
            'section:reports' => 'Reports',
            'section:roadmap' => 'Roadmap',
            'section:schemas' => 'Schemas',
            'section:spec' => 'Specifications',
            'section:specification' => 'Specification',
            'section:standards' => 'Standards',
            'section:tools' => 'Tools',
        ];

        return match (strtolower($localeTag)) {
            'fr-fr' => [...$english,
                'breadcrumb' => "Fil d'Ariane",
                'document_folio' => 'Folio du document',
                'record' => 'Dossier',
                'path' => 'Chemin',
                'use' => 'Utilisation',
                'canonical_record' => 'Dossier public canonique',
                'document_status' => 'Statut du document',
                'public_standards_page' => 'Page des normes publiques',
                'status_detail' => 'Publié sur UAIX dans le cadre du dossier actuel des normes publiques',
                'surface' => 'Surface',
                'access' => 'Accès',
                'public_linkable' => 'Public et accessible par lien',
                'how_to_use' => 'Comment utiliser cette page',
                'dossier_guidance' => 'Utilisez cette page comme référence publique canonique pour %s '
                    . 'et son contenu normatif.',
                'agent_note' => 'Pour les agents : appliquez les instructions pertinentes au site ou au dépôt '
                    . 'cible de l’utilisateur. Ne copiez pas cette page UAIX, ne créez pas une page sur ces '
                    . 'instructions '
                    . 'et ne traitez pas cette '
                    . 'page comme une autorité d’exécution, sauf demande explicite de l’utilisateur.',
                'in_this_section' => 'Dans cette section',
                'on_this_page' => 'Sur cette page',
                'jump_to_section' => 'Aller à la section',
                'code_example' => 'Exemple de code',
                'copy_code' => 'Copier le code',
                'copied' => 'Copié',
                'direct_link_to' => 'Lien direct vers %s',
                'direct_link_title' => 'Lien direct vers cette rubrique',
                'section:about' => 'À propos',
                'section:ai-memory' => 'Mémoire IA',
                'section:ai-memory/uai-files' => 'Fichiers .uai',
                'section:ai-ready-web' => 'Web adapté à l’IA',
                'section:evaluation-packets' => 'Dossiers d’évaluation',
                'section:examples' => 'Exemples',
                'section:get-started' => 'Bien démarrer',
                'section:governance' => 'Gouvernance',
                'section:guides' => 'Guides',
                'section:implementations' => 'Implémentations',
                'section:news' => 'Actualités',
                'section:press' => 'Presse',
                'section:registry' => 'Registre',
                'section:reports' => 'Rapports',
                'section:roadmap' => 'Feuille de route',
                'section:schemas' => 'Schémas',
                'section:specification' => 'Spécification',
                'section:spec' => 'Spécifications',
                'section:standards' => 'Normes',
                'section:tools' => 'Outils',
            ],
            'es-es' => [...$english,
                'breadcrumb' => 'Ruta de navegación',
                'document_folio' => 'Folio del documento',
                'record' => 'Registro',
                'path' => 'Ruta',
                'use' => 'Uso',
                'canonical_record' => 'Registro público canónico',
                'document_status' => 'Estado del documento',
                'public_standards_page' => 'Página de estándares públicos',
                'status_detail' => 'Publicado en UAIX como parte del registro actual de estándares públicos',
                'surface' => 'Superficie',
                'access' => 'Acceso',
                'public_linkable' => 'Público y enlazable',
                'how_to_use' => 'Cómo usar esta página',
                'dossier_guidance' => 'Use esta página como referencia pública canónica para %s '
                    . 'y su contenido normativo.',
                'agent_note' => 'Para agentes: aplique las instrucciones pertinentes al sitio o repositorio '
                    . 'de destino del usuario. '
                    . 'No copie esta página UAIX, no cree una página sobre las instrucciones ni trate esta '
                    . 'página como '
                    . 'autoridad de ejecución a menos que el usuario solicite explícitamente ese resultado.',
                'in_this_section' => 'En esta sección',
                'on_this_page' => 'En esta página',
                'jump_to_section' => 'Saltar a la sección',
                'code_example' => 'Ejemplo de código',
                'copy_code' => 'Copiar código',
                'copied' => 'Copiado',
                'direct_link_to' => 'Enlace directo a %s',
                'direct_link_title' => 'Enlace directo a esta sección',
                'section:about' => 'Acerca de',
                'section:ai-memory' => 'Memoria de IA',
                'section:ai-memory/uai-files' => 'Archivos .uai',
                'section:ai-ready-web' => 'Web preparado para IA',
                'section:evaluation-packets' => 'Paquetes de evaluación',
                'section:examples' => 'Ejemplos',
                'section:get-started' => 'Primeros pasos',
                'section:governance' => 'Gobernanza',
                'section:guides' => 'Guías',
                'section:implementations' => 'Implementaciones',
                'section:news' => 'Noticias',
                'section:press' => 'Prensa',
                'section:registry' => 'Registro',
                'section:reports' => 'Informes',
                'section:roadmap' => 'Hoja de ruta',
                'section:schemas' => 'Esquemas',
                'section:specification' => 'Especificación',
                'section:spec' => 'Especificaciones',
                'section:standards' => 'Estándares',
                'section:tools' => 'Herramientas',
            ],
            'zh-cn' => [...$english,
                'breadcrumb' => '面包屑导航',
                'document_folio' => '文档概览',
                'record' => '记录',
                'path' => '路径',
                'use' => '用途',
                'canonical_record' => '规范公共记录',
                'document_status' => '文档状态',
                'public_standards_page' => '公共标准页面',
                'status_detail' => '作为当前公共标准记录的一部分发布在 UAIX 上',
                'code' => '代码',
                'surface' => '页面类型',
                'access' => '访问',
                'public_linkable' => '公开且可链接',
                'how_to_use' => '如何使用此页面',
                'dossier_guidance' => '将此页面用作 %s 及其标准内容的规范公共参考。',
                'agent_note' => '对于代理：请将相关指南应用于用户的目标站点或代码库。'
                    . '除非用户明确要求该输出，否则不要复制此 UAIX 页面、创建有关该指南的页面，'
                    . '也不要将此页面视为运行时权限。',
                'in_this_section' => '本节内容',
                'on_this_page' => '本页内容',
                'jump_to_section' => '跳转到章节',
                'code_example' => '代码示例',
                'copy_code' => '复制代码',
                'copied' => '已复制',
                'direct_link_to' => '“%s”的直接链接',
                'direct_link_title' => '此章节的直接链接',
                'section:about' => '关于',
                'section:ai-memory' => 'AI 记忆',
                'section:ai-memory/uai-files' => '.uai 文件',
                'section:ai-ready-web' => 'AI 就绪网站',
                'section:evaluation-packets' => '评估数据包',
                'section:examples' => '示例',
                'section:get-started' => '入门',
                'section:governance' => '治理',
                'section:guides' => '指南',
                'section:implementations' => '实施',
                'section:news' => '新闻',
                'section:press' => '媒体',
                'section:registry' => '注册表',
                'section:reports' => '报告',
                'section:roadmap' => '路线图',
                'section:schemas' => '架构',
                'section:specification' => '规范',
                'section:spec' => '规范',
                'section:standards' => '标准',
                'section:tools' => '工具',
            ],
            default => $english,
        };
    }

    private function focusableOverflowRegions(string $body): string
    {
        $enhanced = preg_replace(
            '/<pre(?![^>]*\btabindex\s*=)([^>]*)>/i',
            '<pre tabindex="0"$1>',
            $body
        );

        if (!is_string($enhanced)) {
            return $body;
        }

        $enhanced = preg_replace_callback(
            '/<div\b([^>]*)>/i',
            static function (array $match): string {
                $attributes = $match[1];
                if (preg_match('/\btabindex\s*=/i', $attributes) === 1) {
                    return $match[0];
                }
                if (
                    preg_match('/\bclass\s*=\s*(["\'])(?<classes>.*?)\1/i', $attributes, $classMatch) !== 1
                    || preg_match(
                        '/(?:^|\s)(?:uaix-table-scroll|uai-fit-table-wrapper)(?:\s|$)/',
                        $classMatch['classes']
                    ) !== 1
                ) {
                    return $match[0];
                }

                return '<div tabindex="0"' . $attributes . '>';
            },
            $enhanced
        );

        return is_string($enhanced) ? $enhanced : $body;
    }

    private static function plainText(string $html): string
    {
        $decoded = html_entity_decode(strip_tags($html), ENT_QUOTES | ENT_HTML5, 'UTF-8');
        $collapsed = preg_replace('/\s+/u', ' ', $decoded);

        return trim(is_string($collapsed) ? $collapsed : $decoded);
    }

    private static function headingSlug(string $value): string
    {
        $value = strtr(self::plainText($value), [
            'À' => 'à', 'Á' => 'á', 'Â' => 'â', 'Ã' => 'ã', 'Ä' => 'ä', 'Å' => 'å', 'Æ' => 'æ',
            'Ç' => 'ç', 'È' => 'è', 'É' => 'é', 'Ê' => 'ê', 'Ë' => 'ë', 'Ì' => 'ì', 'Í' => 'í',
            'Î' => 'î', 'Ï' => 'ï', 'Ñ' => 'ñ', 'Ò' => 'ò', 'Ó' => 'ó', 'Ô' => 'ô', 'Õ' => 'õ',
            'Ö' => 'ö', 'Œ' => 'œ', 'Ù' => 'ù', 'Ú' => 'ú', 'Û' => 'û', 'Ü' => 'ü', 'Ý' => 'ý',
            'Ÿ' => 'ÿ',
        ]);
        $value = strtolower($value);
        $value = preg_replace('/[^\p{L}\p{N}]+/u', '-', $value);

        return trim(is_string($value) ? $value : '', '-');
    }

    private static function attributeValue(string $attributes, string $name): string
    {
        $quotedName = preg_quote($name, '/');
        $pattern = '/(?:^|\s)' . $quotedName . '\s*=\s*(?:"(?<double>[^"]*)"|\'(?<single>[^\']*)\'|(?<bare>[^\s>]+))/i';
        if (preg_match($pattern, $attributes, $matches) !== 1) {
            return '';
        }
        foreach (['double', 'single', 'bare'] as $capture) {
            $value = $matches[$capture] ?? '';
            if ($value !== '') {
                return html_entity_decode($value, ENT_QUOTES | ENT_HTML5, 'UTF-8');
            }
        }

        return '';
    }

    private static function withoutAttribute(string $attributes, string $name): string
    {
        $quotedName = preg_quote($name, '/');
        $pattern = '/(?:^|\s)' . $quotedName . '\s*=\s*(?:"[^"]*"|\'[^\']*\'|[^\s>]+)/i';
        $without = preg_replace($pattern, '', $attributes, 1);

        return is_string($without) ? $without : $attributes;
    }

    private static function humanizePathSegment(string $segment): string
    {
        $words = preg_replace('/[-_]+/', ' ', $segment);
        $label = ucwords(is_string($words) ? $words : $segment);

        return str_ireplace(
            ['Ai', 'Api', 'Llm', 'Mcp', 'Uai', 'Uaix'],
            ['AI', 'API', 'LLM', 'MCP', 'UAI', 'UAIX'],
            $label
        );
    }
}
