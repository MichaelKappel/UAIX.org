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
            '通用人工智能交易所', '通用人工智能交换', '通用人工智能交流'
        ], [self::NAME, 'Échange universel d’intelligence avancée', 'Échange universel d’intelligence avancée',
            'Intercambio universal de inteligencia avanzada', '通用高级智能交换', '通用高级智能交换', '通用高级智能交换'], $text);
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
    public static function isLegacyGetPage(string $path): bool
    {
        return in_array($path, ['guides/get-action-pattern','guides/get-action-security',
            'spec/get-action-pattern','spec/get-action-security-boundaries'], true);
    }
    /** Explicit interim implementation advisory, not a normative version transition. */
    public static function safeGetAdvisory(string $locale): string
    {
        $copy = match ($locale) {
            'fr-FR' => ['Correction de sécurité HTTP — avis de mise en œuvre', 'Les anciennes recommandations GET-Action autorisant des mutations demandées sont incompatibles avec RFC 9110. GET et HEAD servent à la lecture, aux aperçus, aux formulaires et à la consultation de résultats existants, jamais à créer, publier ou modifier une ressource. Une clé d’idempotence, un nonce ou le consentement ne rendent pas une mutation sûre pour GET.', 'Ouvrez un formulaire ou une page de révision par GET. Un acteur autorisé soumet ensuite une requête POST appropriée; vérifiez le résultat via son URL de lecture. Si cette capacité manque, demandez une intervention humaine sans déclarer l’action terminée.', 'Le contrat publié antérieur reste identifiable; son remplacement normatif nécessite une transition de version coordonnée. Ne pas utiliser ses exemples de mutation GET.'],
            'es-ES' => ['Corrección de seguridad HTTP — aviso de implementación', 'Las recomendaciones anteriores de GET-Action que permiten mutaciones solicitadas son incompatibles con RFC 9110. GET y HEAD sirven para lectura, vistas previas, formularios y consulta de resultados existentes, nunca para crear, publicar o modificar recursos. La idempotencia, un nonce o el consentimiento no convierten una mutación en una operación segura para GET.', 'Abra un formulario o una página de revisión mediante GET. Un actor autorizado envía después una solicitud POST adecuada; verifique el resultado mediante su URL de lectura. Si falta esa capacidad, solicite intervención humana sin declarar la acción completada.', 'El contrato publicado anterior conserva su identidad; su sustitución normativa requiere una transición de versión coordinada. No utilice sus ejemplos de mutación GET.'],
            'zh-CN' => ['HTTP 安全修正 — 实现说明', '允许通过 GET-Action 执行请求的状态变更的旧指南与 RFC 9110 不一致。GET 和 HEAD 仅用于读取、预览、打开表单和查询已有结果，不得创建、发布或修改资源。幂等键、随机数或用户同意不能使变更操作符合 GET 的安全语义。', '通过 GET 打开表单或审核页面。获授权的参与者随后提交适当的 POST 请求，并通过只读 URL 验证结果。缺少能力时请求人工协助，不得宣称操作已完成。', '原发布契约保留其标识；规范替换需要协调版本迁移。请勿使用旧 GET 变更示例。'],
            default => ['HTTP safety correction — implementation advisory', 'Earlier GET-Action recommendations allowing requested domain mutations conflict with RFC 9110. GET and HEAD support retrieval, previews, opening forms, and reading existing status or results; never use them to create, publish, or change a resource. Idempotency, signed URLs, nonces, crawler controls and consent do not make a mutation safe for GET.', 'Open a form or review page using GET. An authorized actor submits an appropriate POST (or other suitable mutation method), then verifies the result through safe readback. If the required capability is missing, use a human-assisted path and report that execution has not completed.', 'The earlier published contract retains its identity; normative replacement requires a coordinated version transition. Do not implement its write-capable GET examples.'],
        };
        $h='<section class="uaix-proof-path" data-http-safety-advisory="true"><h2>'.Escaper::html($copy[0]).'</h2>';
        foreach (array_slice($copy,1) as $s) $h.='<p>'.Escaper::html($s).'</p>';
        return $h.'<p><a href="https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.1">RFC 9110 §9.2.1</a> · <a href="https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2">§9.2.2</a></p></section>';
    }
}
