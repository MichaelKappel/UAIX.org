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
$builder = '/'.rawurlencode($tag).'/tools/ai-memory-setup-url-builder/';
$agentGuidance = '<nav class="uaix-project-type-documentation" aria-label="Memory operations"><strong>What do you want to do?</strong> · ';
foreach($operationContract['operations'] as $op) {
    $label = htmlspecialchars($op['label'], ENT_QUOTES, 'UTF-8');
    $agentGuidance .= $op['id']==='create' ? '<strong aria-current="page">'.$label.'</strong> · ' : '<a href="'.$builder.'?operation='.$op['id'].'">'.$label.'</a> · ';
}
$agentGuidance .= '<a href="/agent-setup.txt" data-agent-setup-entry>Agent instructions</a></nav><p class="uaix-memory-wizard__hint">Your agent creates and verifies project-specific memory. No upload or generated project ZIP required.</p><p class="uaix-memory-wizard__hint" data-session-handoff-links><a href="/docs/project-types/session-handoff-prompts.html#finish-project">Finish and verify project</a> · <a href="/docs/project-types/session-handoff-prompts.html#open-project">Open and resume project</a></p>';
$draftPreviewMarkup = <<<'HTML'
<details class="uaix-wizard-draft-preview" data-wizard-draft-preview>
 <summary><strong>Live preview &amp; downloads</strong> <span>Available at every step</span></summary>
 <div class="uaix-wizard-draft-body">
  <p>Inspect what your selections will produce. Drafts are private, unreviewed templates, not finished project memory. Do not enter secrets.</p>
  <div class="uaix-wizard-draft-actions">
   <button type="button" data-draft-download-config disabled>Download configuration</button>
   <button type="button" data-draft-download-zip disabled>Download draft ZIP</button>
   <button type="button" data-draft-retry disabled>Retry file previews</button>
  </div>
  <p role="status" data-draft-status>Waiting for Wizard initialization…</p>
  <label>Preview <select data-draft-file disabled><option value="config">Configuration and planned files</option></select></label>
  <pre tabindex="0" data-draft-content>Open to see your current draft.</pre>
  <button type="button" data-draft-download-file disabled>Download selected file preview</button>
 </div>
</details>
HTML;
// Public advisory role catalog only. Private roster values never enter this payload.
$roleCatalog = [];
foreach (['role-options', 'role-guidance-seeds'] as $name) {
    $roleCatalog[$name] = json_decode(file_get_contents(dirname(__DIR__,4).'/assets/project-types/'.$name.'.json'),true,64,JSON_THROW_ON_ERROR);
}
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
<script src="/assets/js/advanced-persona-validator.js" defer></script>
<p class="uaix-project-type-documentation"><a href="/docs/project-types/advanced-persona-readiness.html" lang="en">Advanced Persona readiness and corrected generic review scaffold (English)</a> — structure is not activation.</p>
<p class="uaix-project-type-documentation"><a href="/docs/project-types/project-member-strategy.html">Existing project member tools</a> · <a href="/docs/project-types/existing-project-work-prompt.html">Work prompt</a> · <a href="/uaix-project-types.html">Universal project types</a> · <a href="/assets/project-types/project-types.json">Project type registry (JSON)</a> · deployment 2026.12.06.45</p>
<link rel="stylesheet" href="/assets/project-types/profile.css?v=2026.12.06.39">
<script src="/assets/project-types/registry.js?v=2026.12.06.39" defer></script>
<script src="/assets/project-types/project-profile.js?v=2026.12.06.39" defer></script>
<script src="/assets/project-types/book-workspace.js?v=2026.12.06.16" defer></script>
<script src="/assets/project-types/book-ui.js?v=2026.12.06.39" defer></script>
<script src="/assets/project-types/native-interface.js?v=2026.12.06.39" defer></script>
<link rel="stylesheet" href="/assets/project-types/wizard-draft.css?v=2026.12.06.45">
<script src="/assets/js/ai-memory-wizard.js?v=2026.12.06.45" defer></script>
