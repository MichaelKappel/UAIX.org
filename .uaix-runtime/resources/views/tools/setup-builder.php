<?php

declare(strict_types=1);

use Uaix\Support\Escaper;
use Uaix\Support\Json;

if (!isset($setupOptions) || !is_array($setupOptions)) {
    throw new RuntimeException('The Setup URL Builder view requires setup options.');
}

$translate = isset($t) && is_callable($t)
    ? $t
    : static fn (string $source): string => $source;
$text = static fn (string $source): string => Escaper::html((string) $translate($source));
$attribute = static fn (mixed $value): string => Escaper::attribute(
    is_scalar($value) ? (string) $value : ''
);
foreach ($setupOptions['prompt_builder']['modes'] ?? [] as $i => $mode) {
    if (($mode['id'] ?? '') === 'create') {
        $setupOptions['prompt_builder']['modes'][$i]['description'] = 'Inspect actual project artifacts, create missing required memory records, and apply code requirements only to actual code-bearing work.';
    } elseif (($mode['id'] ?? '') === 'update') {
        $setupOptions['prompt_builder']['modes'][$i]['description'] = 'Refresh and repair existing memory, reports and Loops.';
    }
}
$agentContract = json_decode(file_get_contents(dirname(__DIR__,4).'/memory-setup-contract.json'), true, 64, JSON_THROW_ON_ERROR);
$setupOptions['agent_operations'] = ['entries'=>$agentContract['operations'], 'workflows'=>$agentContract['workflows']];
$setupOptions['agent_update'] = ['url'=>$agentContract['agentEntry']['updateGuidanceUrl'], 'steps'=>$agentContract['workflows']['update']];
// Add current execution guidance to the Create prompt, not to the visible form.
$setupOptions['prompt_builder']['completion'][] = $agentContract['workflows']['create'][count($agentContract['workflows']['create'])-1];
$promptContract = is_array($setupOptions['prompt_builder'] ?? null)
    ? $setupOptions['prompt_builder']
    : [];
$memoryOptions = is_array($setupOptions['long_term_memory_options'] ?? null)
    ? $setupOptions['long_term_memory_options']
    : [];
$featureOptions = is_array($setupOptions['feature_options'] ?? null)
    ? $setupOptions['feature_options']
    : [];
$promptModes = $agentContract['operations'];
$defaultPromptMode = is_scalar($promptContract['default_mode'] ?? null)
    ? (string) $promptContract['default_mode']
    : 'create';
$requestedOperation = $_GET['operation'] ?? null;
if (is_string($requestedOperation) && in_array($requestedOperation, array_column($promptModes, 'id'), true)) {
    $defaultPromptMode = $requestedOperation;
}
?>
<section
    class="uaix-memory-setup-url-builder"
    data-memory-setup-url-builder
    data-memory-setup-options="<?= Escaper::attribute(Json::encode($setupOptions)) ?>"
    data-wizard-target-url="<?= $attribute($wizardUrl ?? '') ?>"
    data-copy-success="<?= $attribute($translate('Copied')) ?>"
    data-copy-failed="<?= $attribute($translate('Copy unavailable')) ?>"
    data-prompt-copy-success="<?= $attribute($translate('Prompt copied')) ?>"
    data-prompt-copy-failed="<?= $attribute($translate('Prompt copy unavailable')) ?>"
    aria-label="<?= $attribute($translate('AI Memory Setup URL Builder')) ?>"
>
    <?php
    $flowLabels = [
        'en-us' => ['Review the form and keep or change its defaults. Give your AI agent the generated URL alone, or copy the optional full prompt with the same URL and detailed instructions.', 'Create defaults: let the agent identify the project, active memory only, Loops on, other behaviors off. Loops completes each reviewed cycle and proposes one bounded next action and a standalone next prompt for your approval; it does not run in the background. Turn Loops off for deliberately one-shot work.', 'Only the URL is required. Private notes, custom descriptions or agent names are included only in the optional prompt; give those separately in your agent conversation if needed.'],
        'fr-fr' => ['Vérifiez le formulaire et ses valeurs par défaut. Donnez uniquement l’URL générée à votre agent IA, ou copiez le prompt complet facultatif avec la même URL et les instructions.', 'Par défaut : identification du projet par l’agent, mémoire active uniquement, boucles activées, autres options désactivées. Les boucles proposent une prochaine action limitée et un prompt à approuver, sans exécution en arrière-plan. Désactivez-les pour une tâche unique.', 'Seule l’URL est nécessaire. Les notes privées, descriptions et noms restent dans le prompt facultatif ou votre conversation.'],
        'es-es' => ['Revisa el formulario y sus valores predeterminados. Envía solo la URL generada a tu agente de IA, o copia el prompt completo opcional con la misma URL e instrucciones.', 'Por defecto: el agente identifica el proyecto, solo memoria activa, bucles activados y las demás opciones desactivadas. Los bucles proponen una acción limitada y un siguiente prompt para tu aprobación, sin ejecución en segundo plano. Desactívalos para una tarea única.', 'Solo se requiere la URL. Las notas privadas, descripciones y nombres van únicamente en el prompt opcional o tu conversación.'],
        'zh-cn' => ['请查看表单并保留或修改默认选项。只需将生成的网址交给 AI 代理，也可复制包含同一网址和详细说明的可选完整提示词。', '默认：由代理识别项目、仅活动记忆、启用循环、其他选项关闭。循环在每个审核周期后提出一个有限的下一步操作和待批准的独立提示词，不会在后台运行。单次任务可关闭循环。', '只需网址。私密备注、自定义描述和代理名称仅在可选提示词或您的代理对话中提供。'],
    ];
    $flow = $flowLabels[strtolower((string) ($locale->tag ?? 'en-us'))] ?? $flowLabels['en-us'];
    ?>
    <p class="uaix-memory-wizard__hint" data-setup-form-flow><?= Escaper::html($flow[0]) ?></p>
    <div class="uaix-memory-wizard__setup-url-composer" data-memory-setup-url-controls>
        <?php
        $simpleLabels = [
          'en-us'=>['What are you working on?', 'Let my agent identify the project', 'More project options', 'Additional project types', 'Does your project involve code?', 'Let my agent decide', 'No', 'Yes', 'Describe your project type', 'What do you want to do?', 'Create new memory', 'Update existing memory', 'Long-term memory', 'Active memory only', 'Documentation folder', 'Project Wiki', 'LLM Wiki', 'MATM with MemoryEndpoints', 'MATM', 'Options', 'File handoff', 'Multiple agents', 'Advanced options', 'Advanced Persona', 'Separate persona safety overlay', 'Loops (keep working through tasks)', 'Copy setup prompt', 'Paste the prompt into your AI agent.', 'Preview prompt', 'Setup URL and advanced wizard', 'Open advanced wizard', 'Copy setup URL', 'Book workspace (optional)', 'The setup tool could not initialize. Reload before using it.', 'Type or select a project category.'],
          'fr-fr'=>['Sur quoi travaillez-vous ?', 'Laisser mon agent identifier le projet', 'Autres options de projet', 'Types de projet supplémentaires', 'Votre projet comporte-t-il du code ?', 'Laisser mon agent décider', 'Non', 'Oui', 'Décrivez votre type de projet', 'Que souhaitez-vous faire ?', 'Créer une mémoire', 'Mettre à jour la mémoire', 'Mémoire à long terme', 'Mémoire active uniquement', 'Dossier de documentation', 'Wiki du projet', 'Wiki LLM', 'MATM avec MemoryEndpoints', 'MATM', 'Options', 'Transmission de fichiers', 'Plusieurs agents', 'Options avancées', 'Persona avancée', 'Couche de sécurité distincte', 'Boucles (poursuivre les tâches)', 'Copier le prompt', 'Collez le prompt dans votre agent IA.', 'Aperçu du prompt', 'URL de configuration et assistant avancé', 'Ouvrir l’assistant avancé', 'Copier l’URL', 'Espace livres (facultatif)', 'Impossible d’initialiser l’outil. Rechargez la page.', 'Choisissez une catégorie.'],
          'es-es'=>['¿En qué estás trabajando?', 'Dejar que mi agente identifique el proyecto', 'Más opciones de proyecto', 'Tipos de proyecto adicionales', '¿Tu proyecto incluye código?', 'Dejar que mi agente decida', 'No', 'Sí', 'Describe el tipo de proyecto', '¿Qué quieres hacer?', 'Crear memoria nueva', 'Actualizar memoria existente', 'Memoria a largo plazo', 'Solo memoria activa', 'Carpeta de documentación', 'Wiki del proyecto', 'Wiki LLM', 'MATM con MemoryEndpoints', 'MATM', 'Opciones', 'Entrega de archivos', 'Varios agentes', 'Opciones avanzadas', 'Persona avanzada', 'Capa de seguridad independiente', 'Bucles (continuar las tareas)', 'Copiar prompt', 'Pega el prompt en tu agente de IA.', 'Vista previa del prompt', 'URL de configuración y asistente avanzado', 'Abrir asistente avanzado', 'Copiar URL', 'Espacio de libros (opcional)', 'No se pudo iniciar la herramienta. Recarga la página.', 'Elige una categoría.'],
          'zh-cn'=>['您正在做什么？', '让代理识别项目', '更多项目选项', '其他项目类型', '项目是否包含代码？', '让代理判断', '否', '是', '描述项目类型', '您想做什么？', '创建新记忆', '更新现有记忆', '长期记忆', '仅活动记忆', '文档文件夹', '项目 Wiki', 'LLM Wiki', 'MATM 与 MemoryEndpoints', 'MATM', '选项', '文件交接', '多代理', '高级选项', '高级人格', '独立人格安全层', '循环（继续执行任务）', '复制设置提示词', '将提示词粘贴到您的 AI 代理。', '预览提示词', '设置网址和高级向导', '打开高级向导', '复制设置网址', '图书工作区（可选）', '工具初始化失败，请重新加载。', '选择项目类别。']];
        $sl=$simpleLabels[strtolower((string) ($locale->tag ?? 'en-us'))] ?? $simpleLabels['en-us'];
        $slabel=static fn(int $i): string => Escaper::html($sl[$i]);
        $registry=json_decode(file_get_contents(dirname(__DIR__,4).'/assets/project-types/project-types.json'),true,512,JSON_THROW_ON_ERROR);
        $groups=[];foreach($registry['types'] as $type){$groups[$type['group']][]=$type;}
        $projectOptions=static function()use($groups,$attribute,$text){foreach($groups as $group=>$types){echo '<optgroup label="'.$attribute($group).'">';foreach($types as $type){echo '<option value="'.$attribute($type['id']).'">'.$text($type['label']).'</option>';}echo '</optgroup>';}};
        ?>
        <fieldset class="uaix-memory-setup-url-builder__prompt-mode">
            <legend><?= $text('Agent prompt intent') ?></legend>
            <div class="uaix-memory-wizard__setup-url-options uaix-memory-setup-url-builder__prompt-mode-options">
                <?php foreach ($promptModes as $promptMode) : ?>
                    <?php
                    if (!is_array($promptMode)) {
                        continue;
                    }
                    $modeId = is_scalar($promptMode['id'] ?? null) ? (string) $promptMode['id'] : '';
                    ?>
                    <label>
                        <input
                            type="radio"
                            name="uaix-memory-setup-prompt-mode"
                            value="<?= $attribute($modeId) ?>"
                            data-memory-prompt-mode="<?= $attribute($modeId) ?>"
                            <?= $modeId === $defaultPromptMode ? 'checked' : '' ?>
                        >
                        <span>
                            <strong><?= $text((string) ($promptMode['label'] ?? $modeId)) ?></strong>
                            <small><?= $text((string) ($promptMode['description'] ?? '')) ?></small>
                        </span>
                    </label>
                <?php endforeach; ?>
            </div>
            <p class="uaix-memory-wizard__hint">
                <?= $text('Choose the operation. Your agent uses the existing project context.') ?>
            </p>
        </fieldset>

        <div data-create-only>
        <p class="uaix-memory-wizard__hint" data-setup-defaults><?= Escaper::html($flow[1]) ?></p>
        <fieldset class="uaix-project-selector" data-uaix-project-selector data-simple-project-selector data-project-controls-state="pending">
            <legend><?= $slabel(0) ?></legend>
            <select aria-label="<?= $attribute($sl[0]) ?>" data-project-primary><option value="__discover__" selected><?= $slabel(1) ?></option><?php $projectOptions(); ?></select>
            <label data-simple-custom hidden><?= $slabel(8) ?><input data-project-custom maxlength="240" autocomplete="off"></label>
            <details class="uaix-simple-details" data-simple-project-more hidden><summary><?= $slabel(2) ?></summary>

                <label><?= $slabel(4) ?><select data-project-code><option value="auto"><?= $slabel(5) ?></option><option value="no"><?= $slabel(6) ?></option><option value="yes"><?= $slabel(7) ?></option></select></label>
            </details>
            <p role="alert" data-project-init-warning><?= $slabel(33) ?></p>
            <p data-project-status hidden></p>
        </fieldset>
        <fieldset class="uaix-memory-wizard__setup-url-memory">
            <legend><?= $text('Long-term memory') ?></legend>
            <div class="uaix-memory-wizard__setup-url-options">
                <?php foreach ($memoryOptions as $memoryOption) : ?>
                    <?php
                    if (!is_array($memoryOption)) {
                        continue;
                    }
                    $memoryId = is_scalar($memoryOption['id'] ?? null)
                        ? (string) $memoryOption['id']
                        : '';
                    $queryValue = is_scalar($memoryOption['query_value'] ?? null)
                        ? (string) $memoryOption['query_value']
                        : '';
                    ?>
                    <label>
                        <input
                            type="radio"
                            name="uaix-memory-setup-url-memory"
                            value="<?= $attribute($queryValue) ?>"
                            data-memory-url-memory="<?= $attribute($memoryId) ?>"
                            <?= $memoryId === 'none' ? 'checked' : '' ?>
                        >
                        <span>
                            <strong><?= $text((string) ($memoryOption['label'] ?? $memoryId)) ?></strong>
                            <small><?= $text((string) ($memoryOption['description'] ?? '')) ?></small>
                        </span>
                    </label>
                <?php endforeach; ?>
            </div>
        </fieldset>

        <fieldset class="uaix-memory-wizard__setup-url-features">
            <legend><?= $text('Setup behaviors') ?></legend>
            <div class="uaix-memory-wizard__setup-url-options uaix-memory-wizard__setup-url-options--features">
                <?php foreach ($featureOptions as $featureOption) : ?>
                    <?php
                    if (!is_array($featureOption)) {
                        continue;
                    }
                    $featureId = is_scalar($featureOption['id'] ?? null)
                        ? (string) $featureOption['id']
                        : '';
                    ?>
                    <label<?= $featureId === 'persona-safety-overlay' ? ' data-simple-overlay hidden' : '' ?>>
                        <input
                            type="checkbox"
                            value="<?= $attribute($featureId) ?>"
                            data-memory-url-feature="<?= $attribute($featureId) ?>"
                            <?= !empty($featureOption['default_selected']) ? 'checked' : '' ?>
                        >
                        <span>
                            <strong><?= $text((string) ($featureOption['label'] ?? $featureId)) ?></strong>
                            <small><?= $text((string) ($featureOption['description'] ?? '')) ?></small>
                        </span>
                    </label>
                <?php endforeach; ?>
            </div>
        </fieldset>

        <?php
        $roleCatalog = json_decode(file_get_contents(dirname(__DIR__,4).'/assets/project-types/role-options.json'), true, 512, JSON_THROW_ON_ERROR);
        $roleLabels = [
          'en-us'=>['Project roles (optional)', 'Let my agent identify the roles', 'Other role', 'Role name', 'After initial setup, configure the selected role if needed.', 'Review or add the selected role in the existing project.'],
          'fr-fr'=>['Rôles du projet (facultatif)', 'Laisser mon agent identifier les rôles', 'Autre rôle', 'Nom du rôle', 'Après la configuration initiale, configurer le rôle si nécessaire.', 'Vérifier ou ajouter le rôle dans le projet existant.'],
          'es-es'=>['Roles del proyecto (opcional)', 'Dejar que mi agente identifique los roles', 'Otro rol', 'Nombre del rol', 'Después de la configuración inicial, configurar el rol si es necesario.', 'Revisar o agregar el rol en el proyecto existente.'],
          'zh-cn'=>['项目角色（可选）', '让代理识别角色', '其他角色', '角色名称', '初始设置后按需配置所选角色。', '在现有项目中检查或添加所选角色。']];
        $rl=$roleLabels[strtolower((string) ($locale->tag ?? 'en-us'))] ?? $roleLabels['en-us'];
        ?>
        <fieldset class="uaix-project-selector uaix-role-selector" data-setup-roles hidden inert data-role-catalog="<?= Escaper::attribute(Json::encode($roleCatalog)) ?>" data-role-create-hint="<?= $attribute($rl[4]) ?>" data-role-update-hint="<?= $attribute($rl[5]) ?>">
            <legend><?= Escaper::html($rl[0]) ?></legend>
            <select aria-label="<?= $attribute($rl[0]) ?>" data-setup-role><option value=""><?= Escaper::html($rl[1]) ?></option><option value="__custom__"><?= Escaper::html($rl[2]) ?></option></select>
            <label data-setup-custom-role-row hidden><?= Escaper::html($rl[3]) ?><input data-setup-custom-role maxlength="120" autocomplete="off"></label>
            <small data-setup-role-hint></small>
        </fieldset>
        </div>
        <?php
        $updateLabels = [
          'en-us'=>['Anything specific to fix or change? (optional)', 'Leave blank for a full memory health check and repair.', 'Agent update link', 'Copy agent link', 'Send this link to your agent to repair existing memory.'],
          'fr-fr'=>['Un problème précis à corriger ? (facultatif)', 'Laissez vide pour vérifier et réparer la mémoire.', 'Lien de mise à jour pour l’agent', 'Copier le lien', 'Envoyez ce lien à votre agent pour réparer la mémoire existante.'],
          'es-es'=>['¿Algo específico que corregir o cambiar? (opcional)', 'Deja vacío para revisar y reparar la memoria.', 'Enlace de actualización para el agente', 'Copiar enlace', 'Envía este enlace a tu agente para reparar la memoria existente.'],
          'zh-cn'=>['需要修复或更改什么？（可选）', '留空即可全面检查并修复记忆。', '代理更新链接', '复制代理链接', '将此链接发送给代理以修复现有记忆。']];
        $ul=$updateLabels[strtolower((string) ($locale->tag ?? 'en-us'))] ?? $updateLabels['en-us'];
        ?>
        <fieldset class="uaix-project-selector" data-update-only hidden inert>
            <legend><?= Escaper::html($ul[0]) ?></legend>
            <textarea aria-label="<?= $attribute($ul[0]) ?>" data-update-request maxlength="1000" rows="3" placeholder="<?= $attribute($ul[1]) ?>" disabled autocomplete="off"></textarea>
        </fieldset>
        <fieldset class="uaix-project-selector" data-add-agent-only hidden inert>
            <legend><?= $text('Agent type to add') ?></legend>
            <label><?= $text('Existing agent (optional if known)') ?><input data-add-agent-target maxlength="120" autocomplete="off" disabled></label>
            <label><?= $text('Agent type (optional if known)') ?><select data-add-agent-role disabled><option value=""><?= $text('Let my agent identify the role') ?></option><?php foreach ($roleCatalog['roles'] as $id=>$role): ?><option value="<?= $attribute($id) ?>"><?= $text($role['label']) ?></option><?php endforeach; ?><option value="__custom__"><?= $text('Other role') ?></option></select></label>
            <label data-add-agent-custom-row hidden><?= $text('Role name') ?><input data-add-agent-custom maxlength="120" autocomplete="off" disabled></label>
            <small><?= $text('Requires Multi-Agent. Add one type at a time; existing types stay available. The work prompt selects the active type.') ?></small>
        </fieldset>
        <fieldset class="uaix-project-selector" data-add-project-only hidden inert>
            <legend><?= $text('Project type to add') ?></legend>
            <select aria-label="<?= $attribute($translate('Project type to add')) ?>" data-add-project-type disabled><option value=""><?= $slabel(1) ?></option><?php $projectOptions(); ?></select>
            <label data-add-project-custom-row hidden><?= $slabel(8) ?><input data-add-project-custom maxlength="240" autocomplete="off" disabled></label>
            <small><?= $text('Your existing project type and settings are preserved.') ?></small>
        </fieldset>
        <p data-handoff-only hidden class="uaix-memory-wizard__hint"><?= $text('Use the attached project handoff or authorized workspace. Recover its existing settings; no new project configuration is needed.') ?></p>
        <div data-project-gated-controls hidden inert>
        <label class="uaix-memory-wizard__setup-url-output">
            <span><?= $text('Agent setup URL') ?></span>
            <input type="url" readonly data-memory-setup-url value="">
            <small><?= Escaper::html($flow[2]) ?></small>
        </label>
        <div class="uaix-memory-setup-url-builder__actions">
            <button type="button" class="uaix-memory-setup-url-builder__copy" data-memory-copy-setup-url disabled><?= $slabel(31) ?></button>
            <span aria-live="polite" data-memory-setup-url-status></span>
        </div>
        <label class="uaix-memory-setup-url-builder__prompt-output">
            <span><?= $text('Tailored agent prompt') ?> (<?= $text('optional') ?>)</span>
            <textarea readonly rows="24" wrap="soft" spellcheck="false" data-memory-setup-prompt></textarea>
        </label>
        <div class="uaix-memory-setup-url-builder__actions">
            <button type="button" class="uaix-memory-setup-url-builder__copy" data-memory-copy-setup-prompt disabled><?= $text('Copy prompt') ?></button>
            <span aria-live="polite" data-memory-setup-prompt-status></span>
        </div>
        <details class="uaix-memory-wizard__hint" data-setup-url-reference>
            <summary><?= $text('Advanced wizard') ?></summary>
            <a class="uaix-memory-setup-url-builder__open" data-memory-open-wizard aria-disabled="true"><?= $text('Open configured wizard') ?></a>
        </details>
        </div>
    </div>
</section>
<p class="uaix-project-type-documentation"><a href="/uaix-project-types.html">Universal project types</a> · <a href="/assets/project-types/project-types.json">Project type registry (JSON)</a> · deployment 2026.12.06.50</p>
<link rel="stylesheet" href="/assets/project-types/profile.css?v=2026.12.06.39">
<script src="/assets/project-types/registry.js?v=2026.12.06.39" defer></script>
<script src="/assets/project-types/project-profile.js?v=2026.12.06.39" defer></script>
<script src="/assets/project-types/native-interface.js?v=2026.12.06.47" defer></script>
<script src="/assets/js/ai-memory-setup-url-builder.js?v=2026.12.06.48" defer></script>
