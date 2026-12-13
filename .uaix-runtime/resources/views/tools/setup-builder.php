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
// Localized Update controls; upstream locale regeneration/review remains a separate release gate.
$updateUiLocale=strtolower((string)($locale->tag??'en-us'));
$updateUiCopy=[
    'es-es'=>[
        'Original setup is unknown to this form. Keep existing means recover and preserve the actual setting, not assume a default. Select only changes you want; current UAIX guidance is reviewed in every Update.'=>'La configuración original no se conoce en este formulario. Conservar significa recuperar y mantener el valor real, no suponer un valor predeterminado. Selecciona solo los cambios deseados; cada actualización revisa las directrices actuales de UAIX.',
        'Keep existing / recover'=>'Conservar / recuperar',
        'Enable / improve if enabled'=>'Activar / mejorar si ya está activo',
        'Disable / maintain disabled'=>'Desactivar / mantener desactivado',
        'Persona safety-overlay export'=>'Exportación de capa de seguridad de personalidad',
        'Project types — replace desired set only when explicitly selected (first is primary)'=>'Tipos de proyecto — reemplazar el conjunto solo si se especifica (el primero es el principal)',
        'Choose either a complete replacement or incremental changes below. Use comma-separated public type IDs; leave blank to preserve unknown types. Private custom details stay in the agent conversation.'=>'Elige un reemplazo completo o cambios incrementales. Usa identificadores públicos separados por comas; deja en blanco para conservar tipos desconocidos. Los detalles privados permanecen en la conversación con el agente.',
        'Add project types — preserve other types'=>'Añadir tipos de proyecto — conservar los demás',
        'Remove project types from active scope — preserve evidence'=>'Retirar tipos del alcance activo — conservar las pruebas',
        'Change primary project type — must exist or be added'=>'Cambiar el tipo principal — debe existir o añadirse',
        'Invalid or conflicting project type or persona selections. Correct before copying.'=>'Selecciones de tipo de proyecto o personalidad no válidas o incompatibles. Corrige antes de copiar.',
        'Invalid or conflicting URL selections. Review the retained selections and explicitly discard invalid URL input before copying.'=>'Selecciones de URL no válidas o incompatibles. Revisa los valores conservados y descarta explícitamente la entrada no válida antes de copiar.',
        'Discard invalid URL input and use reviewed form selections'=>'Descartar la URL no válida y usar las selecciones revisadas',
        'Auto — determine from actual evidence'=>'Automático — determinar según las pruebas',
        'Enable code scope'=>'Activar el alcance de código',
        'Disable code scope'=>'Desactivar el alcance de código',
        'Private notes are not in the URL. Send them in the agent conversation or copy the optional full prompt.'=>'Las notas privadas no están en la URL. Envíalas en la conversación con el agente o copia el prompt completo opcional.',
    ],
    'fr-fr'=>[
        'Original setup is unknown to this form. Keep existing means recover and preserve the actual setting, not assume a default. Select only changes you want; current UAIX guidance is reviewed in every Update.'=>'Ce formulaire ne connaît pas la configuration d’origine. Conserver signifie retrouver et préserver le réglage réel, sans supposer une valeur par défaut. Sélectionnez uniquement les changements souhaités ; chaque mise à jour examine les directives UAIX actuelles.',
        'Keep existing / recover'=>'Conserver / retrouver',
        'Enable / improve if enabled'=>'Activer / améliorer si déjà activé',
        'Disable / maintain disabled'=>'Désactiver / laisser désactivé',
        'Persona safety-overlay export'=>'Export avec couche de sécurité du persona',
        'Project types — replace desired set only when explicitly selected (first is primary)'=>'Types de projet — remplacer l’ensemble uniquement sur demande explicite (le premier est principal)',
        'Choose either a complete replacement or incremental changes below. Use comma-separated public type IDs; leave blank to preserve unknown types. Private custom details stay in the agent conversation.'=>'Choisissez un remplacement complet ou des changements incrémentaux. Utilisez les identifiants publics séparés par des virgules ; laissez vide pour préserver les types inconnus. Les détails privés restent dans la conversation avec l’agent.',
        'Add project types — preserve other types'=>'Ajouter des types de projet — conserver les autres',
        'Remove project types from active scope — preserve evidence'=>'Retirer des types du périmètre actif — préserver les preuves',
        'Change primary project type — must exist or be added'=>'Changer le type principal — doit exister ou être ajouté',
        'Invalid or conflicting project type or persona selections. Correct before copying.'=>'Sélections de type de projet ou de persona invalides ou incompatibles. Corrigez avant de copier.',
        'Invalid or conflicting URL selections. Review the retained selections and explicitly discard invalid URL input before copying.'=>'Sélections d’URL invalides ou incompatibles. Vérifiez les valeurs conservées et écartez explicitement la saisie invalide avant de copier.',
        'Discard invalid URL input and use reviewed form selections'=>'Écarter la saisie d’URL invalide et utiliser les sélections vérifiées',
        'Auto — determine from actual evidence'=>'Automatique — déterminer selon les preuves',
        'Enable code scope'=>'Activer le périmètre code',
        'Disable code scope'=>'Désactiver le périmètre code',
        'Private notes are not in the URL. Send them in the agent conversation or copy the optional full prompt.'=>'Les notes privées ne figurent pas dans l’URL. Transmettez-les dans la conversation avec l’agent ou copiez le prompt complet facultatif.',
    ],
    'zh-cn'=>[
        'Original setup is unknown to this form. Keep existing means recover and preserve the actual setting, not assume a default. Select only changes you want; current UAIX guidance is reviewed in every Update.'=>'此表单不知道原始配置。“保留”表示恢复并保留实际设置，而不是假定默认值。仅选择所需的更改；每次更新都会审查 UAIX 当前指南。',
        'Keep existing / recover'=>'保留 / 恢复现有设置',
        'Enable / improve if enabled'=>'启用 / 已启用时改进',
        'Disable / maintain disabled'=>'禁用 / 保持禁用',
        'Persona safety-overlay export'=>'人格安全叠加层导出',
        'Project types — replace desired set only when explicitly selected (first is primary)'=>'项目类型 — 仅在明确选择时替换完整集合（第一个为主要类型）',
        'Choose either a complete replacement or incremental changes below. Use comma-separated public type IDs; leave blank to preserve unknown types. Private custom details stay in the agent conversation.'=>'请选择完整替换或下方的增量更改。使用逗号分隔的公开类型 ID；留空以保留未知类型。私密自定义信息留在代理对话中。',
        'Add project types — preserve other types'=>'添加项目类型 — 保留其他类型',
        'Remove project types from active scope — preserve evidence'=>'从活动范围移除项目类型 — 保留证据',
        'Change primary project type — must exist or be added'=>'更改主要项目类型 — 必须已存在或同时添加',
        'Invalid or conflicting project type or persona selections. Correct before copying.'=>'项目类型或人格选项无效或冲突。请在复制前修正。',
        'Invalid or conflicting URL selections. Review the retained selections and explicitly discard invalid URL input before copying.'=>'URL 选项无效或冲突。请审查保留的选项，并在复制前明确丢弃无效输入。',
        'Discard invalid URL input and use reviewed form selections'=>'丢弃无效 URL 输入并使用已审查的表单选项',
        'Auto — determine from actual evidence'=>'自动 — 根据实际证据确定',
        'Enable code scope'=>'启用代码范围',
        'Disable code scope'=>'禁用代码范围',
        'Private notes are not in the URL. Send them in the agent conversation or copy the optional full prompt.'=>'私密备注不包含在 URL 中。请在代理对话中提供，或复制可选的完整提示。',
    ],
];
$reportUiCopy=json_decode(<<<'REPORT_UI'
{"fr-fr":{"Create Report Request(s)":"Créer une ou plusieurs demandes de rapport","Ingest Report Result(s)":"Intégrer un ou plusieurs résultats de rapport","Prepare self-contained independent research or review assignments with finding-level knowledge handoffs.":"Préparer des missions de recherche ou de revue autonomes avec une carte de transfert des connaissances par constat.","Review completed reports and distribute accepted knowledge into existing authoritative memory with verified source links.":"Examiner les rapports achevés et répartir les connaissances acceptées dans les responsables mémoire existants avec des liens sources vérifiés."},"es-es":{"Create Report Request(s)":"Crear solicitudes de informe","Ingest Report Result(s)":"Integrar resultados de informes","Prepare self-contained independent research or review assignments with finding-level knowledge handoffs.":"Preparar encargos autónomos de investigación o revisión con un mapa de transferencia por hallazgo.","Review completed reports and distribute accepted knowledge into existing authoritative memory with verified source links.":"Revisar informes completos y distribuir el conocimiento aceptado entre los responsables de memoria existentes con enlaces verificados."},"zh-cn":{"Create Report Request(s)":"创建报告请求","Ingest Report Result(s)":"接收并整合报告结果","Prepare self-contained independent research or review assignments with finding-level knowledge handoffs.":"准备独立可用的研究或审查任务，并要求逐项知识交接映射。","Review completed reports and distribute accepted knowledge into existing authoritative memory with verified source links.":"审查已完成的报告，将获准知识分配至现有权威记忆记录，并验证来源链接。"}}
REPORT_UI
,true,32,JSON_THROW_ON_ERROR);
$baseTranslate=$translate;
$translate=static fn(string $source):string => $reportUiCopy[$updateUiLocale][$source]??$updateUiCopy[$updateUiLocale][$source]??(string)$baseTranslate($source);
$text = static fn (string $source): string => Escaper::html((string) $translate($source));
$attribute = static fn (mixed $value): string => Escaper::attribute(
    is_scalar($value) ? (string) $value : ''
);
foreach ($setupOptions['prompt_builder']['modes'] ?? [] as $i => $mode) {
    if (($mode['id'] ?? '') === 'create') {
        $setupOptions['prompt_builder']['modes'][$i]['description'] = 'Inspect actual project artifacts, create missing required memory records, and apply code requirements only to actual code-bearing work.';
    } elseif (($mode['id'] ?? '') === 'update') {
        $setupOptions['prompt_builder']['modes'][$i]['description'] = 'Refresh guidance, repair memory and optionally change setup selections.';
    }
}
$agentContract = json_decode(file_get_contents(dirname(__DIR__,4).'/memory-setup-contract.json'), true, 64, JSON_THROW_ON_ERROR);
$setupOptions['agent_operations'] = ['entries'=>$agentContract['operations'], 'workflows'=>$agentContract['workflows']];
$setupOptions['agent_operations']['fallback']=['url'=>'https://uaix.org/memory-setup-contract.json','contractSha256'=>hash_file('sha256',dirname(__DIR__,4).'/memory-setup-contract.json'),'guidancePins'=>$agentContract['agentEntry']['operationGuidanceSha256']];
$verifiedUpdate=\Uaix\Http\PublicSetup::verifiedUpdateGuidance(dirname(__DIR__,4),$agentContract);
$setupOptions['agent_update'] = ['url'=>$agentContract['agentEntry']['updateGuidanceUrl'], 'steps'=>$verifiedUpdate===null?[]:[$verifiedUpdate], 'available'=>$verifiedUpdate!==null, 'sha256'=>$agentContract['agentEntry']['updateGuidanceSha256'], 'contractVersion'=>$agentContract['agentEntry']['version'], 'language'=>'en'];
if($verifiedUpdate===null)$setupOptions['agent_operations']['workflows']['update']=[];
$verifiedHandoff=[];
foreach(['restore-from-handoff','reinforce-and-clean-for-pre-handoff','create-report-request','ingest-report-results'] as $handoffMode){
    $verifiedHandoff[$handoffMode]=in_array($handoffMode,['create-report-request','ingest-report-results'],true)?\Uaix\Http\PublicSetup::verifiedReportGuidance(dirname(__DIR__,4),$agentContract,$handoffMode):\Uaix\Http\PublicSetup::verifiedHandoffGuidance(dirname(__DIR__,4),$agentContract,$handoffMode);
    if($verifiedHandoff[$handoffMode]===null)$setupOptions['agent_operations']['workflows'][$handoffMode]=[];
    $setupOptions['agent_operations']['verification'][$handoffMode]=['available'=>$verifiedHandoff[$handoffMode]!==null,'sha256'=>$agentContract['agentEntry']['operationGuidanceSha256'][$handoffMode]??null,'contractVersion'=>$agentContract['agentEntry']['version'],'language'=>'en'];
}
// Add current execution guidance to the Create prompt, not to the visible form.
foreach ($agentContract['workflows']['create'] as $step) { if (str_starts_with($step, 'Visibility is independent of memory architecture.') || str_starts_with($step, 'Optional public configuration: visibility=')) $setupOptions['prompt_builder']['completion'][] = $step; }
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
$tag = strtolower((string) ($locale->tag ?? 'en-us'));
$builderUrl = 'https://uaix.org/'.$tag.'/tools/ai-memory-setup-url-builder/';
$operation = array_column($promptModes, null, 'id')[$defaultPromptMode];
$roleCatalogForUrl = json_decode(file_get_contents(dirname(__DIR__,4).'/assets/project-types/role-options.json'),true,64,JSON_THROW_ON_ERROR);
$public = ['operation'=>$defaultPromptMode,'locale'=>$tag,'urlOnlySupported'=>true,'fullPromptOptional'=>true,'guidanceUrl'=>$operation['guidanceUrl'],'invalidParameters'=>[]];
$query = ['operation'=>$defaultPromptMode];
$allowed = ['operation'];
if (isset($_GET['operation']) && $_GET['operation'] !== $defaultPromptMode) $public['invalidParameters'][]='operation';
if ($defaultPromptMode === 'create') {
    $allowed = array_merge($allowed,['memory','visibility','project','code','role'],array_column($agentContract['features'],'queryParameter'));
    $memory = $_GET['memory'] ?? '';
    $public['memory']='none';
    foreach ($agentContract['memoryOptions'] as $m) if ($memory === $m['queryValue']) $public['memory']=$m['id'];
    if (!in_array($memory,array_column($agentContract['memoryOptions'],'queryValue'),true)) $public['invalidParameters'][]='memory';
    elseif ($memory !== '') $query['memory']=$memory;
    if (isset($_GET['visibility'])) { $v=$_GET['visibility']; if(!in_array($v,['private','public','mixed'],true)) $public['invalidParameters'][]='visibility'; else {$public['visibility']=$v;$query['visibility']=$v;} }
    $public['features']=[];
    foreach ($agentContract['features'] as $f) {
        $key=$f['queryParameter']; $value=$_GET[$key]??($f['default']?'1':'0');
        if (!in_array($value,['0','1'],true)) $public['invalidParameters'][]=$key;
        $public['features'][$f['id']]=$value==='1';
        if ($value==='1'||$f['default']) $query[$key]=$value==='1'?'1':'0';
    }
    if ($public['features']['persona-safety-overlay']&&!$public['features']['advanced-persona']) $public['invalidParameters'][]='persona-safety-overlay';
    $public['projectTypes']=[]; $public['codeScope']=null;
    if (isset($_GET['project'])) { $ids=is_string($_GET['project'])?explode(',',$_GET['project']):[]; if (!$ids||array_diff($ids,$agentContract['projectTypeIds'])||count(array_unique($ids))!==count($ids)) $public['invalidParameters'][]='project'; else {$public['projectTypes']=$ids;$query['project']=implode(',',$ids);} }
    if ($public['projectTypes']) { $code=$_GET['code']??'auto'; if(in_array($code,['auto','yes','no'],true)) {$public['codeScope']=$code;$query['code']=$code;} else $public['invalidParameters'][]='code'; } elseif(isset($_GET['code'])) $public['invalidParameters'][]='code';
    if (isset($_GET['role'])) { $role=$_GET['role']; $allowedRoles=array_filter(array_keys($roleCatalogForUrl['roles']),fn($id)=>str_starts_with($id,'common.')); foreach($public['projectTypes'] as $id) $allowedRoles=array_merge($allowedRoles,$roleCatalogForUrl['projectRoleIds'][$id]??[]); if (!$public['features']['multi-agent']||!is_string($role)||($role!=='__custom__'&&!in_array($role,$allowedRoles,true))) $public['invalidParameters'][]='role'; else {$public['role']=$role;$query['role']=$role;} }
 } elseif ($defaultPromptMode === 'update') {
    // Sparse requested changes, not a reconstruction of the original setup.
    $allowed = array_merge($allowed,['memory','visibility','project','project-add','project-remove','primary','code'],array_column($agentContract['features'],'queryParameter'));
    $public['configurationPolicy']='Preserve unspecified settings; original values may be unknown. Explicit values are requested targets, subject to safe reconciliation.';
    $public['requestedChanges'] = new \stdClass();
    $changes = [];
    if (isset($_GET['visibility'])) { $v=$_GET['visibility']; if(!in_array($v,['private','public','mixed'],true)) $public['invalidParameters'][]='visibility'; else {$changes['visibility']=$v;$query['visibility']=$v;} }
    if (isset($_GET['memory'])) { $v=$_GET['memory']; $ids=array_column($agentContract['memoryOptions'],'id'); if(!is_string($v)||!in_array($v,$ids,true)) $public['invalidParameters'][]='memory'; else {$changes['memory']=$v;$query['memory']=$v;} }
    foreach($agentContract['features'] as $f) { $k=$f['queryParameter']; if(isset($_GET[$k])) { $v=$_GET[$k]; if(!in_array($v,['0','1'],true)) $public['invalidParameters'][]=$k; else {$changes['features'][$f['id']]=$v==='1';$query[$k]=$v;} } }
    if (($changes['features']['persona-safety-overlay']??null)===true && ($changes['features']['advanced-persona']??null)===false) $public['invalidParameters'][]='persona-safety-overlay';
    if (isset($_GET['project'])) { $ids=is_string($_GET['project'])?explode(',',$_GET['project']):[]; if(!$ids||array_diff($ids,$agentContract['projectTypeIds'])||count(array_unique($ids))!==count($ids)) $public['invalidParameters'][]='project'; else {$changes['projectTypes']=$ids;$query['project']=implode(',',$ids);} }
    foreach(['project-add'=>'projectTypesAdd','project-remove'=>'projectTypesRemove'] as $param=>$key)if(isset($_GET[$param])){
        $ids=is_string($_GET[$param])?explode(',',$_GET[$param]):[];
        if(!$ids||array_diff($ids,$agentContract['projectTypeIds'])||count(array_unique($ids))!==count($ids))$public['invalidParameters'][]=$param;
        else {$changes[$key]=$ids;$query[$param]=implode(',',$ids);}
    }
    if(isset($_GET['primary'])){$v=$_GET['primary'];if(!is_string($v)||!in_array($v,$agentContract['projectTypeIds'],true))$public['invalidParameters'][]='primary';else{$changes['primaryProjectType']=$v;$query['primary']=$v;}}
    if(isset($changes['projectTypes'])&&array_intersect(array_keys($changes),['projectTypesAdd','projectTypesRemove','primaryProjectType']))$public['invalidParameters'][]='project-type-conflict';
    if(array_intersect($changes['projectTypesAdd']??[],$changes['projectTypesRemove']??[])||in_array($changes['primaryProjectType']??null,$changes['projectTypesRemove']??[],true))$public['invalidParameters'][]='project-type-conflict';
    if(isset($_GET['code'])) { $v=$_GET['code']; if(!in_array($v,['auto','yes','no'],true)) $public['invalidParameters'][]='code'; else {$changes['codeScope']=$v;$query['code']=$v;} }
    $public['requestedChanges']=(object)$changes;
} elseif ($defaultPromptMode === 'add-agent-type') {
    $allowed[]='role'; if(isset($_GET['role'])) { $role=$_GET['role']; if(!is_string($role)||($role!=='__custom__'&&!isset($roleCatalogForUrl['roles'][$role]))) $public['invalidParameters'][]='role'; else {$public['role']=$role;$query['role']=$role;} }
} elseif ($defaultPromptMode === 'add-project-type') {
    $allowed[]='project'; if(isset($_GET['project'])) { $type=$_GET['project']; if(!is_string($type)||!in_array($type,$agentContract['projectTypeIds'],true)) $public['invalidParameters'][]='project'; else {$public['projectType']=$type;$query['project']=$type;} }
}
$allKeys=array_merge(['operation','role','project','project-add','project-remove','primary','code','memory','visibility'],array_column($agentContract['features'],'queryParameter'));
$seen=[]; foreach(explode('&',(string)($_SERVER['QUERY_STRING']??'')) as $pair) { if($pair==='')continue; $key=urldecode(explode('=',$pair,2)[0]); if(in_array($key,$allKeys,true)){if(isset($seen[$key])||!in_array($key,$allowed,true))$public['invalidParameters'][]=$key;$seen[$key]=true;} elseif(in_array(explode('[',$key,2)[0],$allKeys,true))$public['invalidParameters'][]='ambiguous-public-key'; }
// All eight operations use a closed public target vocabulary. Reject aliases, malformed
// escapes, unknown keys and dropped parameters before they can change operation intent.
{
    foreach(explode('&',(string)($_SERVER['QUERY_STRING']??'')) as $pair) {
        if($pair==='')continue;
        $parts=explode('=',$pair,2);$key=urldecode($parts[0]);
        if(count($parts)!==2||preg_match('/%(?![0-9a-fA-F]{2})/',$pair)||!in_array($key,$allowed,true)||!array_key_exists($key,$_GET)||!is_string($_GET[$key])||$_GET[$key]!==urldecode($parts[1]))$public['invalidParameters'][]='invalid-public-query';
    }
}
$public['invalidParameters']=array_values(array_unique($public['invalidParameters']));
$public['selectionValid']=!$public['invalidParameters'];
$candidateUrl=$builderUrl.'?'.http_build_query($query,'','&',PHP_QUERY_RFC3986);
$public['url']=$public['selectionValid']?$candidateUrl:null;
if(!$public['selectionValid'])$public['candidateUrl']=$candidateUrl; // review only, never an executable entry
$public['privateInputs']='Private names, descriptions and repair notes are not encoded. Supply them separately in the agent conversation if needed.';
$isHandoffGuidance=array_key_exists($defaultPromptMode,$verifiedHandoff);
$guidanceBlocked=($defaultPromptMode==='update'&&$verifiedUpdate===null)||($isHandoffGuidance&&$verifiedHandoff[$defaultPromptMode]===null);
if($defaultPromptMode==='update'||$isHandoffGuidance){
    $public['guidanceStatus']=$guidanceBlocked?'blocked':'verified';
    $public['guidanceSha256']=$agentContract['agentEntry']['operationGuidanceSha256'][$defaultPromptMode]??null;
    $public['contractVersion']=$agentContract['agentEntry']['version'];
    $public['guidanceLanguage']='en';
    if($guidanceBlocked){$public['urlOnlySupported']=false;$public['url']=null;$public['candidateUrl']=$candidateUrl;}
}
if(($operation['operationKind']??'')==='report-workflow'&&$public['selectionValid']&&!$guidanceBlocked)$public=\Uaix\Http\PublicSetup::reportSelection($agentContract,$defaultPromptMode,$tag,true);
$guidancePath=parse_url($operation['guidanceUrl'],PHP_URL_PATH);
$guidance=$defaultPromptMode==='update'?($verifiedUpdate??''):($isHandoffGuidance?($verifiedHandoff[$defaultPromptMode]??''):file_get_contents(dirname(__DIR__,4).$guidancePath));
$workflow = $setupOptions['agent_operations']['workflows'][$defaultPromptMode];
$guidanceParts = array_map('trim', $workflow);
if (!$guidanceBlocked&&!in_array(trim($guidance), $guidanceParts, true)) {
    $guidanceParts = array_values(array_filter($guidanceParts, static fn(string $step): bool => !str_contains($guidance, $step)));
    array_unshift($guidanceParts, trim($guidance));
}
$serverPrompt=$guidanceBlocked?('STOP: '.($isHandoffGuidance?'Operation':'Update').' guidance integrity or availability blocked. No verified executable URL or prompt from this source. Verify the current revision or use separately trusted fallback guidance. Continue independently authorized local work only within established project policy, and report formal verification separately. Never substitute Create defaults.'):($public['selectionValid']?$operation['label']."\n\nRead this exact configured URL: ".$public['url']."\n\nHonor the public selections below; no additional form, JavaScript, full prompt, MCP, upload or UAIX-generated project ZIP is required. Use only authorized project tools. Preserve unspecified settings; apply explicitly requested Update targets only after evidence and migration checks.\n\n".json_encode($public,JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES|JSON_THROW_ON_ERROR)."\n\n".implode("\n\n",$guidanceParts):"STOP: invalid or conflicting public selections. No authorized executable URL or prompt. Review the requested changes and submit a corrected URL.");
if(!$guidanceBlocked&&$public['selectionValid'])$serverPrompt.="\n\nVerified candidate fallback locator: https://uaix.org/memory-setup-contract.json#guidanceFallback; contract SHA-256: ".$setupOptions['agent_operations']['fallback']['contractSha256']."; operation guidance SHA-256: ".($agentContract['agentEntry']['operationGuidanceSha256'][$defaultPromptMode]??'unknown').". Use exact UTF-8 JSON string bytes only if primary retrieval is unavailable and the current pins/source are separately trusted. Conflicting bytes block. Fallback is not live selection verification or authority.";
?>
<section
    class="uaix-memory-setup-url-builder"
    data-memory-setup-url-builder
    data-memory-setup-options="<?= Escaper::attribute(Json::encode($setupOptions)) ?>"
    data-wizard-target-url="<?= $attribute($builderUrl) ?>"
    data-public-selection="<?= $attribute(Json::encode($public)) ?>" data-picker-locale="<?= $attribute(strtolower((string) ($locale->tag ?? 'en-us'))) ?>"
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
    <p class="uaix-memory-wizard__hint" data-execution-language><?= Escaper::html(['en-us'=>'Execution prompts use the shared English technical guidance in every locale.','fr-fr'=>'Les prompts d’exécution utilisent les mêmes directives techniques en anglais dans toutes les langues.','es-es'=>'Los prompts de ejecución utilizan las mismas directrices técnicas en inglés en todos los idiomas.','zh-cn'=>'所有语言版本的执行提示词均使用统一的英文技术指南。'][$updateUiLocale]??'Execution prompts use the shared English technical guidance in every locale.') ?></p>
    <p role="alert" data-handoff-guidance-blocked <?= $isHandoffGuidance&&$guidanceBlocked?'':'hidden' ?>><?= Escaper::html(['en-us'=>'Operation guidance unavailable or inconsistent; execution blocked.','fr-fr'=>'Directives de l’opération indisponibles ou incohérentes ; exécution bloquée.','es-es'=>'Directrices de operación no disponibles o incoherentes; ejecución bloqueada.','zh-cn'=>'操作指南不可用或不一致；执行已阻止。'][$updateUiLocale]??'Operation guidance unavailable or inconsistent; execution blocked.') ?></p>
    <?php if($verifiedUpdate===null): ?><p role="alert"><?= Escaper::html(['en-us'=>'Update guidance unavailable or inconsistent; Update execution is blocked.','fr-fr'=>'Directives de mise à jour indisponibles ou incohérentes ; exécution bloquée.','es-es'=>'Directrices de actualización no disponibles o incoherentes; ejecución bloqueada.','zh-cn'=>'更新指南不可用或不一致；更新执行已阻止。'][$updateUiLocale]??'Update guidance unavailable or inconsistent; Update execution is blocked.') ?></p><?php endif; ?>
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
        $projectOptions=static function()use($groups,$attribute,$text,$translate){foreach($groups as $group=>$types){echo '<optgroup label="'.$attribute($translate($group)).'">';foreach($types as $type){echo '<option value="'.$attribute($type['id']).'">'.$text($type['label']).'</option>';}echo '</optgroup>';}};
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

<?php
$visCopy=[
'en-us'=>['Memory publication policy','Default — restricted until reviewed','Keep existing / recover','Private — restricted memory','Public — repository memory','Mixed — public and restricted material','Independent of storage and web hosting. Public repository memory can be denied on the website using .htaccess. Keep existing policy; this does not grant publication permission. Restrict genuinely sensitive or unclassified material separately.'],
'es-es'=>['Política de publicación de memoria','Predeterminado: restringida hasta su revisión','Conservar / recuperar','Privada: memoria restringida','Pública: memoria del repositorio','Mixta: material público y restringido','Independiente del almacenamiento y del alojamiento web. La memoria pública del repositorio puede estar bloqueada en el sitio web mediante .htaccess. Conservar la política existente; no concede permiso de publicación. Restringir por separado los datos sensibles o sin clasificar.'],
'fr-fr'=>['Politique de publication de la mémoire','Par défaut : accès restreint avant examen','Conserver / récupérer','Privée : mémoire restreinte','Publique : mémoire du dépôt','Mixte : contenu public et restreint','Indépendant du stockage et de l’hébergement web. La mémoire publique du dépôt peut être bloquée sur le site web par .htaccess. Conserver la politique existante ; ceci ne donne pas d’autorisation de publication. Restreindre séparément les données sensibles ou non classées.'],
'zh-cn'=>['记忆发布策略','默认：审核前限制访问','保留／恢复现有设置','私有：受限记忆','公开：仓库记忆','混合：公开与受限资料','独立于存储和网站托管。公开仓库记忆可通过 .htaccess 禁止网站直接访问。保留现有策略；此选项不授权发布。单独限制敏感或未分类资料。']];
$vl=$visCopy[$tag]??$visCopy['en-us'];
?>
        <div data-create-only <?= $defaultPromptMode==='create'?'':'hidden inert' ?>>
        <p class="uaix-memory-wizard__hint" data-setup-defaults><?= Escaper::html($flow[1]) ?></p>
        <fieldset class="uaix-project-selector" data-uaix-project-selector data-simple-project-selector data-project-controls-state="pending">
            <legend><?= $slabel(0) ?></legend>
            <select aria-label="<?= $attribute($sl[0]) ?>" data-project-primary><option value="__discover__" selected><?= $slabel(1) ?></option><?php $projectOptions(); ?></select>
            <label data-simple-custom hidden><?= $slabel(8) ?><input data-project-custom maxlength="240" autocomplete="off"></label>
            <details class="uaix-simple-details" data-simple-project-more hidden><summary><?= $slabel(2) ?></summary>

                <label><?= $slabel(3) ?><select multiple data-project-additional aria-label="<?= $attribute($sl[3]) ?>"><?php $projectOptions(); ?></select></label>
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
                            <?= $memoryId === ($public['memory'] ?? 'none') ? 'checked' : '' ?>
                        >
                        <span>
                            <strong><?= $text((string) ($memoryOption['label'] ?? $memoryId)) ?></strong>
                            <small><?= $text((string) ($memoryOption['description'] ?? '')) ?></small>
                        </span>
                    </label>
                <?php endforeach; ?>
            </div>
        </fieldset>

<fieldset class="uaix-memory-wizard__setup-url-memory"><legend><?= $attribute($vl[0]) ?></legend><label><select data-create-visibility aria-label="<?= $attribute($vl[0]) ?>"><option value=""><?= $text($vl[1]) ?></option><?php foreach(['private','public','mixed'] as $i=>$v): ?><option value="<?= $v ?>" <?= ($public['visibility']??null)===$v?'selected':'' ?>><?= $attribute($vl[$i+3]) ?></option><?php endforeach; ?></select></label><p class="uaix-memory-wizard__hint"><?= $attribute($vl[6]) ?></p></fieldset>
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
                            <?= ($public['features'][$featureId] ?? !empty($featureOption['default_selected'])) ? 'checked' : '' ?>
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
        // This catalog instance is a presentation projection; the canonical registry and IDs stay unchanged.
        foreach ($roleCatalog['roles'] as &$displayRole) {
            $displayRole['label'] = $translate($displayRole['label']);
        }
        unset($displayRole);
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
        $pickerLabels=[
          'en-us'=>['Memory & setup behaviors','Project structure','Add or remove individual project types','Replace the entire project type set','Choose one approach: incremental changes preserve other types; replacement specifies the complete ordered set. First selected is primary.','Private changes & notes','Browse the public role catalog by project type. Shared roles are reusable across project types; selecting the same role in another category selects the same ID. The agent checks the actual project and association; selection does not activate a role.'],
          'es-es'=>['Memoria y opciones','Estructura del proyecto','Añadir o retirar tipos de proyecto','Reemplazar todos los tipos de proyecto','Elige un método: los cambios incrementales conservan los demás tipos; el reemplazo indica el conjunto completo ordenado. El primero es el principal.','Cambios y notas privadas','Explora el catálogo por tipo de proyecto. Los roles comunes se reutilizan entre tipos de proyecto. El agente verifica el proyecto real y la asociación; la selección no activa un rol.'],
          'fr-fr'=>['Mémoire et options','Structure du projet','Ajouter ou retirer des types de projet','Remplacer tous les types de projet','Choisissez une méthode : les modifications incrémentales préservent les autres types ; le remplacement définit la liste complète ordonnée. Le premier est principal.','Modifications et notes privées','Parcourez le catalogue par type de projet. Les rôles communs apparaissent une fois. L’agent vérifie le projet réel et l’association ; le choix n’active aucun rôle.'],
          'zh-cn'=>['记忆和设置选项','项目结构','添加或移除单个项目类型','替换所有项目类型','请选择一种方式：增量更改保留其他类型；替换指定完整的有序类型列表。首项为主要类型。','私密更改和备注','按项目类型浏览公开角色目录。通用角色可在多个项目类型中重复使用。代理核实实际项目和关联；选择不会激活角色。']];
        $pl=$pickerLabels[strtolower((string) ($locale->tag ?? 'en-us'))]??$pickerLabels['en-us']; $pick=static fn(int $i):string=>Escaper::html($pl[$i]);
        ?>
        <fieldset class="uaix-project-selector" data-update-only <?= $defaultPromptMode==='update'?'':'hidden inert' ?>>
            <legend><?= $text('Update / Maintenance') ?></legend>
            <p><?= $text('Original setup is unknown to this form. Keep existing means recover and preserve the actual setting, not assume a default. Select only changes you want; current UAIX guidance is reviewed in every Update.') ?></p>
            <?php $uc=(array)($public['requestedChanges']??[]); ?>
            <section class="uaix-update-section"><h3><?= $pick(0) ?></h3><div class="uaix-update-grid">
            <label><?= $text('Long-term memory') ?><select data-update-param="memory"><option value=""><?= $text('Keep existing / recover') ?></option><?php foreach($agentContract['memoryOptions'] as $m): ?><option value="<?= $attribute($m['id']) ?>" <?= ($uc['memory']??null)===$m['id']?'selected':'' ?>><?= $text($m['label']) ?></option><?php endforeach; ?></select></label>
<label><?= $attribute($vl[0]) ?><select data-update-param="visibility"><option value=""><?= $attribute($vl[2]) ?></option><?php foreach(['private','public','mixed'] as $i=>$v): ?><option value="<?= $v ?>" <?= ($uc['visibility']??null)===$v?'selected':'' ?>><?= $attribute($vl[$i+3]) ?></option><?php endforeach; ?></select><small><?= $attribute($vl[6]) ?></small></label>
            <?php foreach($agentContract['features'] as $f): $uv=$uc['features'][$f['id']]??null; ?>
            <label><?= $text($f['label']) ?><select data-update-param="<?= $attribute($f['queryParameter']) ?>"><option value=""><?= $text('Keep existing / recover') ?></option><option value="1" <?= $uv===true?'selected':'' ?>><?= $text('Enable / improve if enabled') ?></option><option value="0" <?= $uv===false?'selected':'' ?>><?= $text('Disable / maintain disabled') ?></option></select></label>
            <?php endforeach; ?>
            <label><?= $text('Code scope') ?><select data-update-param="code"><option value=""><?= $text('Keep existing / recover') ?></option><?php foreach(['auto','yes','no'] as $v): ?><option value="<?= $v ?>" <?= ($uc['codeScope']??null)===$v?'selected':'' ?>><?= $text(['auto'=>'Auto — determine from actual evidence','yes'=>'Enable code scope','no'=>'Disable code scope'][$v]) ?></option><?php endforeach; ?></select></label>
</div></section>
<section class="uaix-update-section"><h3><?= $pick(1) ?></h3><p><?= $pick(4) ?></p>
            <datalist id="uaix-update-project-types"><?php foreach($agentContract['projectTypeIds'] as $id): ?><option value="<?= $attribute($id) ?>"></option><?php endforeach; ?></datalist>
<details class="uaix-update-structure" <?= (!empty($uc['projectTypesAdd'])||!empty($uc['projectTypesRemove'])||!empty($uc['primaryProjectType']))?'open':'' ?>><summary><?= $pick(2) ?></summary>
            <label><?= $text('Add project types — preserve other types') ?><input data-update-param="project-add" value="<?= $attribute(implode(',', $uc['projectTypesAdd']??[])) ?>" placeholder="<?= $attribute($translate('Keep existing / recover')) ?>" autocomplete="off"></label>
            <label><?= $text('Remove project types from active scope — preserve evidence') ?><input data-update-param="project-remove" value="<?= $attribute(implode(',', $uc['projectTypesRemove']??[])) ?>" placeholder="<?= $attribute($translate('Keep existing / recover')) ?>" autocomplete="off"></label>
            <label><?= $text('Change primary project type — must exist or be added') ?><select data-update-param="primary"><option value=""><?= $text('Keep existing / recover') ?></option><?php foreach($groups as $group=>$types): ?><optgroup label="<?= $attribute($translate($group)) ?>"><?php foreach($types as $type): $id=$type['id']; ?><option value="<?= $attribute($id) ?>" <?= ($uc['primaryProjectType']??null)===$id?'selected':'' ?>><?= $text($type['label']) ?></option><?php endforeach; ?></optgroup><?php endforeach; ?></select></label>
</details>
<details class="uaix-update-structure" <?= !empty($uc['projectTypes'])?'open':'' ?>><summary><?= $pick(3) ?></summary>
            <label><?= $text('Project types — replace desired set only when explicitly selected (first is primary)') ?><input data-update-param="project" value="<?= $attribute(implode(',', $uc['projectTypes']??[])) ?>" placeholder="<?= $attribute($translate('Keep existing / recover')) ?>" autocomplete="off"></label>
</details>
            <p data-update-conflict role="alert" hidden><?= $text('Invalid or conflicting project type or persona selections. Correct before copying.') ?></p>
            </section><section class="uaix-update-section"><h3><?= $pick(5) ?></h3><small><?= $text('Private notes are not in the URL. Send them in the agent conversation or copy the optional full prompt.') ?></small>
            <textarea aria-label="<?= $attribute($ul[0]) ?>" data-update-request maxlength="1000" rows="3" placeholder="<?= $attribute($ul[1]) ?>" disabled autocomplete="off"></textarea></section>
        </fieldset>
        <fieldset class="uaix-project-selector" data-add-agent-only <?= $defaultPromptMode==='add-agent-type'?'':'hidden inert' ?>>
            <legend><?= $text('Agent type to add') ?></legend><p><?= $pick(6) ?></p>
            <label><?= $text('Existing agent (optional if known)') ?><input data-add-agent-target maxlength="120" autocomplete="off" disabled></label>
            <label><?= $text('Agent type (optional if known)') ?><select data-add-agent-role disabled><option value=""><?= $text('Let my agent identify the role') ?></option><?php $seenRoles=[]; foreach($groups as $group=>$types): foreach($types as $type): $domainRoles=array_filter($roleCatalog['projectRoleIds'][$type['id']]??[],fn($id)=>!str_starts_with($id,'common.')&&!isset($seenRoles[$id])); if(!$domainRoles)continue; ?><optgroup label="<?= $attribute($translate($type['label'])) ?>"><?php foreach($domainRoles as $id): $seenRoles[$id]=true; ?><option value="<?= $attribute($id) ?>"><?= $text($roleCatalog['roles'][$id]['label']) ?></option><?php endforeach; ?></optgroup><?php endforeach; endforeach; ?><optgroup label="<?= $attribute($translate('Shared across project types')) ?>"><?php foreach($roleCatalog['roles'] as $id=>$role): if(isset($seenRoles[$id]))continue; ?><option value="<?= $attribute($id) ?>"><?= $text($role['label']) ?></option><?php endforeach; ?></optgroup><option value="__custom__"><?= $text('Other role') ?></option></select></label>
            <label data-add-agent-custom-row hidden><?= $text('Role name') ?><input data-add-agent-custom maxlength="120" autocomplete="off" disabled></label>
            <small><?= $text('Requires Multi-Agent. Add one type at a time; existing types stay available. The work prompt selects the active type.') ?></small>
        </fieldset>
        <fieldset class="uaix-project-selector" data-add-project-only <?= $defaultPromptMode==='add-project-type'?'':'hidden inert' ?>>
            <legend><?= $text('Project type to add') ?></legend>
            <select aria-label="<?= $attribute($translate('Project type to add')) ?>" data-add-project-type disabled><option value=""><?= $slabel(1) ?></option><?php $projectOptions(); ?></select>
            <label data-add-project-custom-row hidden><?= $slabel(8) ?><input data-add-project-custom maxlength="240" autocomplete="off" disabled></label>
            <small><?= $text('Your existing project type and settings are preserved.') ?></small>
        </fieldset>
        <?php
        // Local report form choices never enter the public selection or URL.
        $reportForm = json_decode(file_get_contents(dirname(__DIR__,3).'/config/report-prompt-form.json'), true, 512, JSON_THROW_ON_ERROR);
        $reportLabel = static fn(array $v): string => $v[$updateUiLocale] ?? $v['en-us'];
        $reportUi = static fn(string $k): string => $reportLabel($reportForm['ui'][$k]);
        foreach ($reportForm['forms'] as $reportMode=>$groups): $activeReport=$defaultPromptMode===$reportMode; ?>
        <fieldset class="uaix-project-selector uaix-report-form" data-report-only="<?= $attribute($reportMode) ?>" <?= $activeReport?'':'hidden inert' ?>>
            <legend><?= $text(array_column($promptModes,null,'id')[$reportMode]['label']) ?></legend>
            <p><?= Escaper::html($reportUi($reportMode==='create-report-request'?'intro-create':'intro-ingest')) ?></p>
            <p class="uaix-report-baseline"><?= Escaper::html($reportUi($reportMode==='create-report-request'?'baseline-create':'baseline-ingest')) ?></p>
            <?php foreach($groups as $group): ?>
            <section class="uaix-report-section"><h3><?= Escaper::html($reportLabel($group['label'])) ?></h3><div class="uaix-report-grid">
            <?php foreach($group['fields'] as $field): $conditional=isset($field['requiredWhen']); ?>
                <label class="<?= $field['kind']==='textarea'?'uaix-report-wide':'' ?>">
                    <span><?= Escaper::html($reportLabel($field['label'])) ?><?php if($field['required']||$conditional): ?> <small data-report-required-marker <?= $conditional?'hidden':'' ?>><?= Escaper::html($reportUi($conditional?'conditional':'required')) ?></small><?php endif; ?></span>
                    <?php $fieldAttrs='data-report-field="'.Escaper::attribute($field['id']).'" data-report-label="'.Escaper::attribute($field['label']['en-us']).'"'.($field['required']?' required':'').($conditional?' data-report-required-when="'.Escaper::attribute(Json::encode($field['requiredWhen'])).'"':'').($activeReport?'':' disabled').(isset($field['defaultText'])?' data-report-default-text="'.Escaper::attribute($reportLabel($field['defaultText'])).'"':''); ?>
                    <?php if($field['kind']==='select'): ?>
                    <select <?= $fieldAttrs ?> autocomplete="off"><?php if(!isset($field['default'])): ?><option value=""><?= Escaper::html($reportUi('select')) ?></option><?php endif; ?><?php foreach($field['options'] as $choice): ?><option value="<?= $attribute($choice['id']) ?>" data-report-instruction="<?= $attribute($choice['instruction']) ?>" <?= ($field['default']??null)===$choice['id']?'selected':'' ?>><?= Escaper::html($reportLabel($choice['label'])) ?></option><?php endforeach; ?></select>
                    <?php else: ?><textarea <?= $fieldAttrs ?> rows="3" maxlength="4000" autocomplete="off"><?= isset($field['defaultText'])?Escaper::html($reportLabel($field['defaultText'])):'' ?></textarea><?php endif; ?>
                </label>
            <?php endforeach; ?>
            </div></section>
            <?php endforeach; ?>
            <p data-report-incomplete role="status" aria-live="polite" hidden><?= Escaper::html($reportUi('invalid')) ?></p>
        </fieldset>
        <?php endforeach; ?>
        <p data-handoff-only <?= ($operation['operationKind']??'')==='session-handoff'?'':'hidden' ?> class="uaix-memory-wizard__hint"><?= $text('Use the attached project handoff or authorized workspace. Recover its existing settings; no new project configuration is needed.') ?></p>
        <p role="alert" data-invalid-selection <?= $public['selectionValid'] ? 'hidden' : '' ?>><?= $text('Invalid or conflicting URL selections. Review the retained selections and explicitly discard invalid URL input before copying.') ?></p>
        <button type="button" data-reset-invalid-url <?= $public['selectionValid'] ? 'hidden' : '' ?>><?= $text('Discard invalid URL input and use reviewed form selections') ?></button>
        <div data-project-gated-controls>
        <label class="uaix-memory-wizard__setup-url-output">
            <span><?= $text('Agent setup URL') ?></span>
            <input type="url" readonly data-memory-setup-url value="<?= $attribute($public['url']) ?>">
            <small data-nonreport-output <?= ($operation['operationKind']??'')==='report-workflow'?'hidden':'' ?>><?= Escaper::html($flow[2]) ?></small><small data-report-output <?= ($operation['operationKind']??'')==='report-workflow'?'':'hidden' ?>><?= Escaper::html($reportUi('generic')) ?></small>
        </label>
        <div class="uaix-memory-setup-url-builder__actions">
            <button type="button" class="uaix-memory-setup-url-builder__copy" data-memory-copy-setup-url disabled><?= $slabel(31) ?></button>
            <span aria-live="polite" data-memory-setup-url-status></span>
        </div>
        <label class="uaix-memory-setup-url-builder__prompt-output">
            <span data-nonreport-output <?= ($operation['operationKind']??'')==='report-workflow'?'hidden':'' ?>><?= $text('Tailored agent prompt') ?> (<?= $text('optional') ?>)</span><span data-report-tailored-label hidden><?= Escaper::html($reportUi('tailored')) ?></span><span data-report-generic-label <?= ($operation['operationKind']??'')==='report-workflow'?'':'hidden' ?>><?= Escaper::html($reportUi('generic-preview')) ?></span>
            <textarea readonly rows="24" wrap="soft" spellcheck="false" lang="en" data-memory-setup-prompt><?= Escaper::html($serverPrompt) ?></textarea>
        </label>
        <div class="uaix-memory-setup-url-builder__actions">
            <button type="button" class="uaix-memory-setup-url-builder__copy" data-memory-copy-setup-prompt disabled><?= $text('Copy prompt') ?></button>
            <span aria-live="polite" data-memory-setup-prompt-status></span>
        </div>

        </div>
    </div>
</section>
<p class="uaix-project-type-documentation">deployment 2026.12.06.52</p>
<script type="application/json" data-agent-url-only-entry><?= json_encode($public,JSON_HEX_TAG|JSON_HEX_AMP|JSON_HEX_APOS|JSON_HEX_QUOT|JSON_THROW_ON_ERROR) ?></script>
<link rel="stylesheet" href="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/project-types/profile.css')) ?>">
<script src="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/project-types/registry.js')) ?>" defer></script>
<script src="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/project-types/project-profile.js')) ?>" defer></script>
<script src="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/project-types/catalog-picker.js')) ?>" defer></script>
<script src="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/project-types/native-interface.js')) ?>" defer></script>
<script src="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/js/ai-memory-setup-url-builder.js')) ?>" defer></script>
