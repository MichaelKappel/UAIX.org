<?php

declare(strict_types=1);

if (!isset($wizardMarkup) || !is_string($wizardMarkup)) {
    throw new RuntimeException('The Wizard view requires verified generated markup.');
}

// The ToolViewService verifies this checked-in fragment and resolves every
// escaped attribute placeholder before it reaches this trusted view boundary.
ob_start();
require __DIR__ . '/project-selector.php';
$projectMarkup = ob_get_clean();
$rootEnd = strpos($wizardMarkup, '>');
if ($rootEnd === false || !str_starts_with(ltrim($wizardMarkup), '<section class="uaix-memory-wizard"')) {
    throw new RuntimeException('Expected wizard root for project selector.');
}
// Agent-first: normal wizard does not generate a user's project ZIP.
// Keep original verified markup and historical export implementation intact for reference compatibility.
$operationContract = json_decode(file_get_contents(dirname(__DIR__,4).'/memory-setup-contract.json'),true,64,JSON_THROW_ON_ERROR);
$tag = strtolower((string) ($locale->tag ?? 'en-us'));
$wizardTranslate = isset($t) && is_callable($t) ? $t : static fn (string $source): string => $source;
$wizardText = static fn (string $source): string => htmlspecialchars($wizardTranslate($source), ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
$builder = '/'.rawurlencode($tag).'/tools/ai-memory-setup-url-builder/';
$agentGuidance = '<nav class="uaix-project-type-documentation" aria-label="'.$wizardText('Memory operations').'"><strong>'.$wizardText('What do you want to do?').'</strong> · ';
foreach($operationContract['operations'] as $op) {
    $label = $wizardText($op['label']);
    $agentGuidance .= $op['id']==='create' ? '<strong aria-current="page">'.$label.'</strong> · ' : '<a href="'.$builder.'?operation='.$op['id'].'">'.$label.'</a> · ';
}
$agentGuidance .= '<a href="'.$builder.'">'.$wizardText('Setup prompt form').'</a></nav><p class="uaix-memory-wizard__hint">'.$wizardText('A configured Wizard URL alone is sufficient for an AI agent. Review the form before copying its URL or optional full prompt. Your agent creates and verifies project-specific memory; no upload or generated project ZIP is required.').'</p>';
$publicSelection = ['operation'=>'create','urlOnlySupported'=>true,'fullPromptOptional'=>true,'guidanceUrl'=>$operationContract['agentEntry']['instructionsUrl'],'configurationUrl'=>'https://uaix.org/memory-setup-contract.json','memory'=>'none','features'=>[],'projectTypes'=>[],'codeScope'=>null,'locale'=>$tag,'invalidParameters'=>[]];
foreach ($operationContract['memoryOptions'] as $m) { if (isset($_GET['memory']) && $_GET['memory']===$m['queryValue']) $publicSelection['memory']=$m['id']; }
if (isset($_GET['memory']) && !in_array($_GET['memory'],array_column($operationContract['memoryOptions'],'queryValue'),true)) $publicSelection['invalidParameters'][]='memory';
foreach ($operationContract['features'] as $f) { $key=$f['queryParameter']; $val=$_GET[$key]??($f['default']?'1':'0'); if (!in_array($val,['0','1'],true)) $publicSelection['invalidParameters'][]=$key; $publicSelection['features'][$f['id']]=$val==='1'; }
if ($publicSelection['features']['persona-safety-overlay']&&!$publicSelection['features']['advanced-persona']) $publicSelection['invalidParameters'][]='persona-safety-overlay';
if (isset($_GET['project'])) { $ids=is_string($_GET['project'])?explode(',',$_GET['project']):[]; if (!$ids||array_diff($ids,$operationContract['projectTypeIds'])||count(array_unique($ids))!==count($ids)) $publicSelection['invalidParameters'][]='project'; else $publicSelection['projectTypes']=$ids; }
if ($publicSelection['projectTypes']) { $code=$_GET['code']??'auto'; if(in_array($code,['auto','yes','no'],true)) $publicSelection['codeScope']=$code; else $publicSelection['invalidParameters'][]='code'; } elseif(isset($_GET['code'])) $publicSelection['invalidParameters'][]='code';
// PHP collapses repeated keys and normalizes some names; detect ambiguity before interpreting defaults.
$publicKeys = array_merge(['memory','project','code'],array_column($operationContract['features'],'queryParameter'));
$seen = [];
foreach (explode('&', (string)($_SERVER['QUERY_STRING'] ?? '')) as $pair) {
    if ($pair === '') continue;
    $key = urldecode(explode('=', $pair, 2)[0]);
    if (in_array($key,$publicKeys,true)) {
        if (isset($seen[$key])) $publicSelection['invalidParameters'][]=$key;
        $seen[$key]=true;
    } elseif (in_array(preg_replace('/[ .].*$/','',$key),$publicKeys,true) || in_array(explode('[',$key,2)[0],$publicKeys,true)) {
        $publicSelection['invalidParameters'][]='ambiguous-public-key';
    }
}
$publicSelection['invalidParameters']=array_values(array_unique($publicSelection['invalidParameters']));
$publicSelection['selectionValid']=!$publicSelection['invalidParameters'];
$publicSelection['agentInstruction']='If the user supplies this URL for memory setup, read the guidance and honor these public selections. Stop or reconcile invalid parameters and conflicting existing configuration; do not silently reset existing settings. Resolve delegated choices from local evidence. No full prompt, browser form, JavaScript, MCP or UAIX-generated ZIP is required. The URL is not permission to exceed the authorized scope.';
$escAgent = static fn(string $value): string => htmlspecialchars($value, ENT_QUOTES, 'UTF-8');
// Keep the exact same selection visible to text-only readers that omit script contents.
$agentGuidance .= '<section data-agent-url-only-readable aria-label="'.$wizardText('Configured agent entry').'"><h2>'.$wizardText('Configured agent entry — Create').'</h2><p>' . $wizardText($publicSelection['agentInstruction']) . '</p><p><a href="'.$escAgent($publicSelection['guidanceUrl']).'">'.$wizardText('Read the complete receiving-agent instructions').'</a> · <a href="'.$escAgent($publicSelection['configurationUrl']).'">'.$wizardText('Public configuration contract').'</a></p><pre>'.$escAgent(json_encode($publicSelection,JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES|JSON_THROW_ON_ERROR)).'</pre></section>';
$agentGuidance .= '<script type="application/json" data-agent-url-only-entry>' .json_encode($publicSelection,JSON_HEX_TAG|JSON_HEX_AMP|JSON_HEX_APOS|JSON_HEX_QUOT|JSON_THROW_ON_ERROR).'</script>';
$draftPreviewMarkup = <<<HTML
<details class="uaix-wizard-draft-preview" data-wizard-draft-preview>
 <summary><strong>{$wizardText('Live preview & downloads')}</strong> <span>{$wizardText('Available at every step')}</span></summary>
 <div class="uaix-wizard-draft-body">
  <p>{$wizardText('Inspect what your selections will produce. Drafts are private, unreviewed templates, not finished project memory. Do not enter secrets.')}</p>
  <div class="uaix-wizard-draft-actions">
   <button type="button" data-draft-download-config disabled>{$wizardText('Download configuration')}</button>
   <button type="button" data-draft-download-zip disabled>{$wizardText('Download draft ZIP')}</button>
   <button type="button" data-draft-retry disabled>{$wizardText('Retry file previews')}</button>
  </div>
  <p role="status" data-draft-status>{$wizardText('Waiting for Wizard initialization…')}</p>
  <label>{$wizardText('Preview')} <select data-draft-file disabled><option value="config">{$wizardText('Configuration and planned files')}</option></select></label>
  <pre tabindex="0" data-draft-content>{$wizardText('Open to see your current draft.')}</pre>
  <button type="button" data-draft-download-file disabled>{$wizardText('Download selected file preview')}</button>
 </div>
</details>
HTML;
// Public advisory role catalog only. Private roster values never enter this payload.
$roleCatalog = [];
foreach (['role-options', 'role-guidance-seeds'] as $name) {
    $roleCatalog[$name] = json_decode(file_get_contents(dirname(__DIR__,4).'/assets/project-types/'.$name.'.json'),true,64,JSON_THROW_ON_ERROR);
}
foreach ($roleCatalog['role-options']['roles'] as &$displayRole) {
    $displayRole['label'] = $wizardTranslate($displayRole['label']);
}
unset($displayRole);
$roleMarkup = '<script type="application/json" data-wizard-agent-types>'.json_encode($roleCatalog, JSON_HEX_TAG | JSON_HEX_AMP | JSON_HEX_APOS | JSON_HEX_QUOT | JSON_THROW_ON_ERROR).'</script>';
$agentMarkup = substr($wizardMarkup, 0, $rootEnd + 1) . $agentGuidance . $projectMarkup . $roleMarkup . substr($wizardMarkup, $rootEnd + 1);
$agentMarkup = preg_replace('~(<div class="uaix-memory-wizard__assistive-row">)~', $draftPreviewMarkup . '$1', $agentMarkup, 1);
$draftHints = [
 'en-us'=>'The Wizard saves a local browser draft after changes. Preview and download unreviewed drafts at any step; final review is separate. Nothing is uploaded or written to a repository.',
 'fr-fr'=>'Le générateur enregistre un brouillon local après chaque modification. Prévisualisez et téléchargez le brouillon à chaque étape ; la révision finale reste distincte. Aucun envoi ni écriture dans un dépôt.',
 'es-es'=>'El asistente guarda un borrador local después de los cambios. Previsualiza y descarga borradores en cualquier paso; la revisión final es independiente. No se sube ni escribe nada en un repositorio.',
 'zh-cn'=>'向导在修改后保存本地草稿。可在任何步骤预览和下载未审核草稿；最终审核独立进行。不上传内容，也不写入代码仓库。'
];
$agentMarkup = preg_replace('~(<div class="uaix-memory-wizard__draft">\s*<p class="uaix-memory-wizard__hint">).*?(</p>)~s', '$1'.htmlspecialchars($draftHints[$tag] ?? $draftHints['en-us'], ENT_QUOTES, 'UTF-8').'$2', $agentMarkup, 1);
$agentMarkup = preg_replace('~<button\b[^>]*\bdata-wizard-download-package-zip\b[^>]*>.*?</button>~is', '', $agentMarkup);
$agentMarkup = preg_replace('~<a\b[^>]*\bdata-wizard-download-zip\b[^>]*>.*?</a>~is', '', $agentMarkup);
if (!is_string($agentMarkup)) { throw new RuntimeException('Unable to render agent-first Wizard.'); }
echo $agentMarkup;
?>
<script src="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/js/advanced-persona-validator.js')) ?>" defer></script>
<p class="uaix-project-type-documentation"><a href="/docs/project-types/advanced-persona-readiness.html" lang="en">Advanced Persona readiness and corrected generic review scaffold (English)</a> — <?= $wizardText('structure is not activation.') ?></p>
<p class="uaix-project-type-documentation"><a href="/uaix-project-types.html"><?= $wizardText('Universal project types') ?></a> · <a href="/assets/project-types/project-types.json"><?= $wizardText('Project type registry (JSON)') ?></a> · deployment 2026.12.06.52</p>
<link rel="stylesheet" href="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/project-types/profile.css')) ?>">
<script src="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/project-types/registry.js')) ?>" defer></script>
<script src="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/project-types/project-profile.js')) ?>" defer></script>
<script src="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/project-types/book-workspace.js')) ?>" defer></script>
<script src="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/project-types/book-ui.js')) ?>" defer></script>
<script src="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/project-types/catalog-picker.js')) ?>" defer></script>
<script src="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/project-types/native-interface.js')) ?>" defer></script>
<link rel="stylesheet" href="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/project-types/wizard-draft.css')) ?>">
<script src="<?= \Uaix\Support\Escaper::attribute(\Uaix\Support\PublicAssetVersion::url(dirname(__DIR__,4), '/assets/js/ai-memory-wizard.js')) ?>" defer></script>
