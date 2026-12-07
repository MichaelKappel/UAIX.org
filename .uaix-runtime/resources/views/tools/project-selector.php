<?php
// Shared server-rendered project selector. This is advisory planning, not a new canonical required-file set.
$uaixProjectRegistry = json_decode(file_get_contents(dirname(__DIR__, 4) . '/assets/project-types/project-types.json'), true, 512, JSON_THROW_ON_ERROR);
$uaixGroups = [];
foreach ($uaixProjectRegistry['types'] as $uaixType) { $uaixGroups[$uaixType['group']][] = $uaixType; }
$uaixEscape = static fn (string $v): string => htmlspecialchars($v, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
$uaixLabels = [
'en-us'=>['1. What are you working on?', 'Choose your project type before selecting memory and collaboration options. The current starter package contract is unchanged.', 'Primary project type', 'Additional project types', 'Code scope', 'Custom description (local only)', 'Unspecified — inspect actual project', 'Auto — discover actual scope', 'No code declared', 'Code or executable workflows included', 'Project controls are displayed, but the interactive prompt composer has not initialized. Do not use a generated prompt until this warning clears.', 'Book writing workspace'],
'fr-fr'=>['1. Quel est votre projet ?', 'Choisissez le type de projet avant les options de mémoire et de collaboration. Le contrat de base reste inchangé.', 'Type de projet principal', 'Types de projet supplémentaires', 'Périmètre du code', 'Description personnalisée (locale uniquement)', 'Non précisé — examiner le projet', 'Auto — examiner le périmètre', 'Aucun code déclaré', 'Code ou processus exécutables inclus', 'Les contrôles sont visibles, mais le générateur interactif n’est pas initialisé.', 'Espace de rédaction de livres'],
'es-es'=>['1. ¿En qué está trabajando?', 'Elija el tipo de proyecto antes de las opciones de memoria y colaboración. El contrato del paquete base no cambia.', 'Tipo de proyecto principal', 'Tipos de proyecto adicionales', 'Alcance del código', 'Descripción personalizada (solo local)', 'Sin especificar — examinar el proyecto', 'Auto — examinar el alcance', 'Sin código declarado', 'Incluye código o flujos ejecutables', 'Los controles son visibles, pero el generador interactivo no se ha inicializado.', 'Espacio de escritura de libros'],
'zh-cn'=>['1. 您正在开展什么项目？', '先选择项目类型，再选择记忆和协作选项。现有基础包契约保持不变。', '主要项目类型', '其他项目类型', '代码范围', '自定义描述（仅本地）', '未指定 — 检查实际项目', '自动 — 检查实际范围', '未声明代码', '包含代码或可执行工作流', '项目控件已显示，但交互式提示生成器尚未初始化。', '图书写作工作区']];
$uaixLocale = isset($locale) && is_object($locale) ? strtolower($locale->tag) : 'en-us';
$uaixL = $uaixLabels[$uaixLocale] ?? $uaixLabels['en-us'];
?>
<fieldset class="uaix-project-selector" data-uaix-project-selector data-project-controls-state="pending">
 <legend><?= $uaixEscape($uaixL[0]) ?></legend>
 <p><?= $uaixEscape($uaixL[1]) ?></p>
 <label><?= $uaixEscape($uaixL[2]) ?> <select data-project-primary><option value=""><?= $uaixEscape($uaixL[6]) ?></option><?php foreach ($uaixGroups as $uaixGroup => $uaixTypes) : ?><optgroup label="<?= $uaixEscape($uaixGroup) ?>"><?php foreach ($uaixTypes as $uaixType) : ?><option value="<?= $uaixEscape($uaixType['id']) ?>"><?= $uaixEscape($uaixType['label']) ?></option><?php endforeach; ?></optgroup><?php endforeach; ?></select></label>
 <label><?= $uaixEscape($uaixL[3]) ?> <select data-project-additional multiple size="6"><?php foreach ($uaixGroups as $uaixGroup => $uaixTypes) : ?><optgroup label="<?= $uaixEscape($uaixGroup) ?>"><?php foreach ($uaixTypes as $uaixType) : ?><option value="<?= $uaixEscape($uaixType['id']) ?>"><?= $uaixEscape($uaixType['label']) ?></option><?php endforeach; ?></optgroup><?php endforeach; ?></select></label>
 <label><?= $uaixEscape($uaixL[4]) ?> <select data-project-code><option value="auto"><?= $uaixEscape($uaixL[7]) ?></option><option value="no"><?= $uaixEscape($uaixL[8]) ?></option><option value="yes"><?= $uaixEscape($uaixL[9]) ?></option></select></label>
 <label><?= $uaixEscape($uaixL[5]) ?> <input data-project-custom maxlength="240" autocomplete="off"></label>
 <p role="alert" data-project-init-warning><?= $uaixEscape($uaixL[10]) ?></p>
 <p role="status" data-project-status></p>
 <p><a href="/docs/project-types/book-workspace/index.html"><?= $uaixEscape($uaixL[11]) ?></a> · <a href="/uaix-project-types.html">Project type guide</a> · 43 project types</p>
 <div data-project-book-host></div>
</fieldset>
