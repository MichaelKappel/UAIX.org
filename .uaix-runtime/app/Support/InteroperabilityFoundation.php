<?php
declare(strict_types=1);
namespace Uaix\Support;

/** Current authored presentation only. Never transform evidence, identifiers or external titles. */
final class InteroperabilityFoundation
{
    public const NAME = 'Universal Advanced Intelligence Exchange';
    public static function brand(string $text): string
    {
        return str_ireplace([
            'Universal Artificial Intelligence Exchange', 'Échange universel d’intelligence artificielle',
            "Échange universel d'intelligence artificielle", 'Intercambio universal de inteligencia artificial',
            '通用人工智能交易所', '通用人工智能交换', '通用人工智能交流',
            'Universal Artificial Intelligence', 'intelligence artificielle universelle', 'inteligencia artificial universal', '通用人工智能'
        ], [self::NAME, 'Échange universel d’intelligence avancée', 'Échange universel d’intelligence avancée',
            'Intercambio universal de inteligencia avanzada', '通用高级智能交换', '通用高级智能交换', '通用高级智能交换',
            'Universal Advanced Intelligence', 'intelligence avancée universelle', 'inteligencia avanzada universal', '通用高级智能'], $text);
    }
    public static function name(string $locale): string
    {
        return match ($locale) {
            'fr-FR' => 'Échange universel d’intelligence avancée',
            'es-ES' => 'Intercambio universal de inteligencia avanzada',
            'zh-CN' => '通用高级智能交换',
            default => self::NAME,
        };
    }
    /** Explicit authored surfaces; released governance drafts and news are excluded. */
    public static function isCurrentBrandPage(string $path): bool
    {
        return in_array($path, ['', 'about', 'about/mission', 'press', 'uaix-disambiguation',
            'uai-1-disambiguation', 'specification/uai-1', 'guides/uaix-uai-1-agent-skill',
            'guides', 'guides/agentic-harnesses-uai', 'ai-ready-web/answer-engine-optimization',
            'ai-ready-web/generative-engine-optimization', 'ai-memory', 'ai-memory/canonical-ai-memory',
            'visitor-ai-digest', 'specification/agent-file-handoff', 'governance/principles'], true);
    }
    public static function currentCopy(string $text, string $path): string
    {
        if (!self::isCurrentBrandPage($path)) return $text;
        $text = self::brand($text);
        // Only known authored phrases, not external titles, source quotations or arbitrary keys.
        if (in_array($path, ['about', 'about/mission'], true)) {
            $text = str_replace(['age of artificial intelligence', 'raised by artificial intelligence',
                'between artificial intelligence systems'], ['age of Advanced Intelligence',
                'raised by Advanced Intelligence', 'between Advanced Intelligence systems'], $text);
        }
        if (in_array($path, ['', 'ai-ready-web/answer-engine-optimization', 'ai-ready-web/generative-engine-optimization',
            'ai-memory', 'ai-memory/canonical-ai-memory', 'visitor-ai-digest', 'specification/agent-file-handoff',
            'governance/principles'], true)) $text = str_replace('人工智能', '高级智能', $text);
        // New skill candidate only; historical download URLs remain directly retrievable.
        if (in_array($path, ['guides', 'guides/uaix-uai-1-agent-skill', 'guides/agentic-harnesses-uai'], true)) {
            $text = str_replace(['/wp-content/themes/uaix-authority-theme/assets/downloads/uaix-uai-1-agent-skill-v0.1.0.zip',
                'uaix-uai-1-agent-skill-v0.1.0.zip', '2C654A1FBAA3646E4FB0B612EB036A2B3183EF7A9C3F4208FBCF12312F6DAB1D'],
                ['/downloads/uaix-uai-1-agent-skill-v0.1.1.zip', 'uaix-uai-1-agent-skill-v0.1.1.zip', '0655FE84017E4ACF1627D60D8829E0BC97EC3C72991185C9B89B942E2BFC2F7C'], $text);
        }
        return $text;
    }
    public static function transitionAdvisory(): array
    {
        return ['status'=>'proposed-not-normative', 'version'=>'0.1.0',
            'url'=>'https://uaix.org/safe-url-interaction-draft.json',
            'legacyActionRule'=>'Do not execute requested domain mutations using GET or HEAD.',
            'legacyStatus'=>'historical-reference-only-for-execution',
            'legacyResponseRule'=>'Legacy ok/code/url cannot establish completed or verified outcome.',
            'safeFallback'=>'GET retrieval or preview, accessible form, authorized human review, existing status or result; HEAD metadata only.',
            'authority'=>'No execution grant; RFC 9110 sections 9.2.1 and 9.2.2; separate adoption required.'];
    }
    public static function capabilityAdvisory(): array
    {
        return ['status'=>'proposed-not-normative','version'=>'0.1.0',
            'url'=>'https://uaix.org/capability-definition-draft.json',
            'mapping'=>'exact source/revision/level; no automatic equivalence'];
    }
    /** Safe method gate for proposed operation bindings. Unknown effects fail closed. */
    public static function permitsMethod(string $method, string $effect): bool
    {
        if (!in_array($effect, ['read', 'preview', 'existing-status', 'existing-result', 'mutation'], true)) return false;
        if (in_array($method, ['GET','HEAD'], true)) return $effect !== 'mutation';
        return in_array($method, ['POST','PUT','PATCH','DELETE'], true) && $effect === 'mutation';
    }
    /** Independent capability facts do not grant execution authority. */
    public static function assess(array $required, array $abilities, string $authority): array
    {
        $missing=[];
        foreach (array_unique($required) as $id) if (($abilities[$id] ?? 'unknown') !== 'supported') $missing[]=$id;
        return ['missingCapabilities'=>$missing,'authority'=>$authority,
            'eligibleForFurtherChecks'=>$missing===[] && $authority==='authorized'];
    }
    public static function legacyDefinition(array $registry, string $source, string $digest, string $level): ?string
    {
        $record = $registry['legacySources'][$source] ?? null;
        if (!is_array($record) || ($record['sha256'] ?? null) !== $digest) return null;
        $label = $record['levels'][$level] ?? null;
        return is_string($label) ? $label : null;
    }
    /** Draft binding assessment only; caller must supply authenticated, resource-specific authority. */
    public static function assessBinding(array $binding, array $abilities, string $authority, string $consent, bool $inputValid): string
    {
        $method=$binding['method'] ?? ''; $effect=$binding['effect'] ?? '';
        if (!is_string($method) || !is_string($effect) || !self::permitsMethod($method,$effect)) return 'blocked';
        $required=$binding['requiredAbilities'] ?? null; $boundary=$binding['authority'] ?? '';
        if (!is_array($required) || $required===[] || !in_array($boundary,['public-read','authenticated-owned'],true)) return 'blocked';
        foreach ($required as $ability) if (!is_string($ability) || ($abilities[$ability] ?? 'unknown') !== 'supported') return 'blocked';
        if ($effect==='mutation' && ($boundary!=='authenticated-owned' || ($binding['consentRequired'] ?? null)!==true)) return 'blocked';
        if ($boundary==='authenticated-owned' && $authority!=='authorized') return 'blocked';
        if ($effect==='mutation' && $consent!=='granted') return 'human-review-required';
        if (!$inputValid) return 'input-required';
        return 'eligible'; // Neither execution nor verified persistence.
    }
    /** Match authorized readback to a completed operation/request/resource; not a network client. */
    public static function matchesReadback(array $completed, array $actual, bool $readAuthorized): bool
    {
        if (!$readAuthorized || ($completed['state'] ?? null)!=='completed' ||
            !is_string($completed['resultSha256'] ?? null) || preg_match('/^[a-f0-9]{64}$/D', $completed['resultSha256']) !== 1) return false;
        foreach (['operationId','requestId','resultId','resultSha256'] as $k) {
            if (!is_string($completed[$k] ?? null) || $completed[$k]==='' || ($actual[$k] ?? null)!==$completed[$k]) return false;
        }
        return true;
    }
    /** Current consumer overlay: preserve exact historical source records, not their unsafe advice. */
    public static function consumerMigrationPage(string $path): bool
    {
        return in_array($path, ['guides/chatbot-access','guides/progressive-agent-access',
            'guides/minimal-access-tier','guides/advanced-agent-support','guides/agent-capability-ladder',
            'spec/validator-rules','guides','spec','spec/agent-fallbacks','spec/implementation-examples',
            'spec/agent-executability-matrix','spec/capability-surface-matrix','spec/capability-adaptive-agent-interoperability',
            'spec/no-op-protocol','agent-capability-framework','uai-1-capability-ladder','standards/capability-ladder',
            'guides/capability-adaptive-web-interaction','guides/limited-browser-support','guides/browser-and-agent-parity'], true);
    }
    public static function consumerMigrationCopy(string $text, string $path, string $locale): string
    {
        if (!self::consumerMigrationPage($path)) return $text;
        $copy = match ($locale) {
            'fr-FR' => ['Lecture des profils historiques', 'Les niveaux L0–L7 ci-dessous conservent le sens de leur document et de sa révision. Un niveau seul ne démontre ni une capacité ni une autorisation. Le profil proposé est distinct; aucune conversion automatique.', 'Accès par URL : lecture, aperçu ou formulaire. Toute modification demandée exige une méthode adaptée, une autorisation, le consentement applicable et une vérification du résultat. Si cette voie manque, demander une intervention humaine.', 'Les anciens identifiants de règles restent historiques; une clé d’idempotence ne permet jamais une mutation par GET.'],
            'es-ES' => ['Lectura de perfiles históricos', 'Los niveles L0–L7 conservan el significado de su documento y revisión. Un nivel por sí solo no demuestra capacidad ni autorización. El perfil propuesto es distinto; no hay conversión automática.', 'Acceso mediante URL: lectura, vista previa o formulario. Una modificación solicitada exige un método adecuado, autorización, el consentimiento aplicable y verificación del resultado. Si no existe esa vía, solicitar intervención humana.', 'Los identificadores de reglas anteriores son históricos; una clave de idempotencia nunca permite una mutación mediante GET.'],
            'zh-CN' => ['历史能力配置说明', 'L0–L7 保留各自来源文档及版本中的含义。单独的等级不能证明能力或授权。拟议配置独立，不进行自动转换。', 'URL 优先访问仅用于读取、预览或打开表单。请求的资源变更必须采用适当的方法，并具备授权、适用的同意及结果验证。缺少此路径时请求人工协助。', '旧规则标识仅供历史解释；幂等键绝不允许通过 GET 执行变更。'],
            default => ['Historical profile interpretation', 'L0–L7 retain the meaning of their source document and revision. A level alone establishes neither an ability nor authority. The proposed profile is separate; there is no automatic conversion.', 'URL-first access means retrieval, preview or opening a form. Requested resource mutation requires an appropriate method, authorization, applicable consent and outcome verification. Use a human-assisted path if unavailable.', 'Earlier validator rule identifiers are historical; an idempotency key never permits a GET mutation.'],
        };
        $safe = Escaper::html($copy[2]);
        $link = ' <a href="/safe-url-interaction-draft.json">Safe URL draft 0.1.0 (JSON)</a>.';
        // Source-scoped authored blocks only. Never process posts, historical downloads, or schemas.
        // Match explicit legacy action terminology or its legacy guidance links in these selected pages.
        $text = preg_replace_callback('~<(p|li)(\b[^>]*)>(.*?)</\1>~is', static function(array $m) use ($safe,$link,$copy,$path,$locale): string {
            $plain = html_entity_decode(strip_tags($m[3]), ENT_QUOTES | ENT_HTML5, 'UTF-8');
            $legacy = preg_match('~GET\s*[-–:]?\s*(?:Action|L[’\x27]action|Acción|Patrón\s+de\s+acción|操作|动作)|(?:Acción|Action|操作)\s*(?:de\s*)?GET|get_action_|post_equivalent_recommended|/get-action-(?:pattern|security|compatibility)~iu', $plain.' '.$m[3]);
            if ($legacy !== 1) return $m[0];
            // Keep rules whose content remains sound (secret-free URLs, accessible discovery, security ordering,
            // and a read-only fallback for indexed fetchers). Historical rule IDs are not newly normative.
            if ($path === 'spec/validator-rules' && preg_match('~get_action_query_secret|get_action_js_only_discovery|get_action_security_order_warning|live_get_blocked_fallback_required~', $plain) === 1) return $m[0];
            $rule = '';
            if ($path === 'spec/validator-rules' && preg_match('~\b(get_action_fallback_required|get_action_idempotency_required|post_equivalent_recommended)\b~', $plain, $id) === 1) {
                $rule = '<code>'.Escaper::html($id[1]).'</code> — '.Escaper::html($copy[3]).' ';
            }
            // Preserve existing navigation to the corrected advisory pages, but not old action instructions.
            $anchors = [];
            preg_match_all('~<a\b[^>]*href="[^"]*/get-action-(?:pattern|security(?:-boundaries)?|compatibility)/?"[^>]*>.*?</a>~is',$m[3],$links);
            $legacyLabel = match ($locale) {'fr-FR'=>'Avis sur le contrat historique','es-ES'=>'Aviso sobre el contrato histórico','zh-CN'=>'历史契约说明',default=>'Legacy contract advisory'};
            foreach ($links[0] as $anchor) {
                if (preg_match('~href="([^"]+)"~',$anchor,$url) === 1) $anchors[]='<a href="'.Escaper::attribute(html_entity_decode($url[1], ENT_QUOTES | ENT_HTML5, 'UTF-8')).'">'.Escaper::html($legacyLabel).'</a>';
            }
            $navigation = $anchors === [] ? '' : implode(' · ', $anchors).' — ';
            return '<'.$m[1].$m[2].' data-safe-url-consumer="true">'.$navigation.$rule.$safe.$link.'</'.$m[1].'>';
        }, $text) ?? $text;
        if ($path === 'guides/agent-capability-ladder') {
            $text = preg_replace_callback('~<tr\b[^>]*>.*?</tr>~is', static function(array $m) use($safe,$link): string {
                if (preg_match('~<td\b[^>]*>\s*L1\s*</td>~i',$m[0]) !== 1) return $m[0];
                return preg_replace('~<td\b[^>]*>(?:(?!<td\b).)*?</td>(\s*</tr>)$~is','<td data-safe-url-consumer="true">'.$safe.$link.'</td>$1',$m[0]) ?? $m[0];
            },$text) ?? $text;
        }
        return '<section class="uaix-proof-path" data-capability-scope-advisory="true"><h2>'.Escaper::html($copy[0]).'</h2><p>'.Escaper::html($copy[1]).'</p><p><a href="/capability-definition-draft.json">Capability definition draft 0.1.0 (JSON)</a></p></section>'.self::safeGetAdvisory($locale).$text;
    }
    /** Resolve a server-owned binding, never a caller-supplied effect or substitute method. Draft only. */
    public static function resolveBinding(array $draft, string $operationId, string $bindingId, string $actualMethod): ?array
    {
        if (($draft['format'] ?? null) !== 'uaix.safe-url-interaction.draft' || ($draft['version'] ?? null) !== '0.1.0' || ($draft['status'] ?? null) !== 'proposed-not-normative') return null;
        $op = $draft['operation'] ?? null;
        if (!is_array($op) || ($op['id'] ?? null) !== $operationId || !is_array($op['bindings'] ?? null)) return null;
        $matches = array_values(array_filter($op['bindings'], static fn($b) => is_array($b) && ($b['id'] ?? null) === $bindingId));
        if (count($matches) !== 1) return null;
        $b = $matches[0];
        if (($b['method'] ?? null) !== $actualMethod || !is_string($b['effect'] ?? null) || !self::permitsMethod($actualMethod,$b['effect'])) return null;
        return $b;
    }
    /** Independently hash actual result bytes before comparing exact completed/result identity. */
    public static function verifyReadbackBytes(array $completed, array $actualIdentity, string $actualBytes, bool $readAuthorized): bool
    {
        $actualIdentity['resultSha256'] = hash('sha256',$actualBytes);
        return self::matchesReadback($completed,$actualIdentity,$readAuthorized);
    }
    public static function isLegacyGetPage(string $path): bool
    {
        return in_array($path, ['guides/get-action-pattern','guides/get-action-security',
            'spec/get-action-pattern','spec/get-action-security-boundaries','get-action-compatibility'], true);
    }
    /** Explicit interim implementation advisory, not a normative version transition. */
    public static function safeGetAdvisory(string $locale): string
    {
        $copy = match ($locale) {
            'fr-FR' => ['Correction de sécurité HTTP — avis de mise en œuvre', 'Les anciennes recommandations GET-Action autorisant des mutations demandées sont incompatibles avec RFC 9110. GET sert à la lecture, aux aperçus, aux formulaires et à la consultation de résultats existants. HEAD récupère les métadonnées sans corps de réponse. Aucune des deux méthodes ne doit créer, publier ou modifier une ressource. Une clé d’idempotence, un nonce ou le consentement ne rendent pas une mutation sûre pour GET.', 'Ouvrez un formulaire ou une page de révision par GET. Un acteur autorisé soumet ensuite une requête POST appropriée; vérifiez le résultat via son URL de lecture. Si cette capacité manque, demandez une intervention humaine sans déclarer l’action terminée.', 'Le contrat publié antérieur reste identifiable; son remplacement normatif nécessite une transition de version coordonnée. Ne pas utiliser ses exemples de mutation GET.'],
            'es-ES' => ['Corrección de seguridad HTTP — aviso de implementación', 'Las recomendaciones anteriores de GET-Action que permiten mutaciones solicitadas son incompatibles con RFC 9110. GET sirve para lectura, vistas previas, formularios y consulta de resultados existentes. HEAD recupera metadatos sin cuerpo de respuesta. Ninguno de los dos métodos debe crear, publicar o modificar recursos. La idempotencia, un nonce o el consentimiento no convierten una mutación en una operación segura para GET.', 'Abra un formulario o una página de revisión mediante GET. Un actor autorizado envía después una solicitud POST adecuada; verifique el resultado mediante su URL de lectura. Si falta esa capacidad, solicite intervención humana sin declarar la acción completada.', 'El contrato publicado anterior conserva su identidad; su sustitución normativa requiere una transición de versión coordinada. No utilice sus ejemplos de mutación GET.'],
            'zh-CN' => ['HTTP 安全修正 — 实现说明', '允许通过 GET-Action 执行请求的状态变更的旧指南与 RFC 9110 不一致。GET 用于读取、预览、打开表单和查询已有结果。HEAD 获取元数据，不返回响应正文。两种方法均不得创建、发布或修改资源。幂等键、随机数或用户同意不能使变更操作符合 GET 的安全语义。', '通过 GET 打开表单或审核页面。获授权的参与者随后提交适当的 POST 请求，并通过只读 URL 验证结果。缺少能力时请求人工协助，不得宣称操作已完成。', '原发布契约保留其标识；规范替换需要协调版本迁移。请勿使用旧 GET 变更示例。'],
            default => ['HTTP safety correction — implementation advisory', 'Earlier GET-Action recommendations allowing requested domain mutations conflict with RFC 9110. GET supports retrieval, previews, opening forms, and reading existing status or results. HEAD retrieves metadata without a response body. Neither method may create, publish, or change a resource. Idempotency, signed URLs, nonces, crawler controls and consent do not make a mutation safe for GET.', 'Open a form or review page using GET. An authorized actor submits an appropriate POST (or other suitable mutation method), then verifies the result through safe readback. If the required capability is missing, use a human-assisted path and report that execution has not completed.', 'The earlier published contract retains its identity; normative replacement requires a coordinated version transition. Do not implement its write-capable GET examples.'],
        };
        $h='<section class="uaix-proof-path" data-http-safety-advisory="true"><h2>'.Escaper::html($copy[0]).'</h2>';
        foreach (array_slice($copy,1) as $s) $h.='<p>'.Escaper::html($s).'</p>';
        return $h.'<p><a href="/safe-url-interaction-draft.json">UAIX safe URL interaction draft 0.1.0 (JSON)</a></p><p><a href="https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.1">RFC 9110 §9.2.1</a> · <a href="https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2">§9.2.2</a></p></section>';
    }
}
