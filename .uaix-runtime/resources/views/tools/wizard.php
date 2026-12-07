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
$agentGuidance = '<aside class="uaix-project-type-documentation" aria-label="Agent-owned memory setup"><h2>Your agent creates your memory</h2><p>UAIX provides public configuration, instructions and reference material. Give the <a href="/en-us/tools/ai-memory-setup-url-builder/">setup prompt</a> to your agent. It inspects your actual project, authors or updates the correct memory files, and validates them locally. A project ZIP is not required. If you need one, ask your agent to create it from your reviewed project files in your authorized environment. Do not send private project data to UAIX.</p><p><a href="/docs/project-types/agent-memory-setup.html">Agent setup workflow and portable skill</a></p></aside>';
$agentMarkup = substr($wizardMarkup, 0, $rootEnd + 1) . $agentGuidance . $projectMarkup . substr($wizardMarkup, $rootEnd + 1);
$agentMarkup = preg_replace('~<button\b[^>]*\bdata-wizard-download-package-zip\b[^>]*>.*?</button>~is', '', $agentMarkup);
$agentMarkup = preg_replace('~<a\b[^>]*\bdata-wizard-download-zip\b[^>]*>.*?</a>~is', '', $agentMarkup);
if (!is_string($agentMarkup)) { throw new RuntimeException('Unable to render agent-first Wizard.'); }
echo $agentMarkup;
?>
<script src="/assets/js/advanced-persona-validator.js" defer></script>
<p class="uaix-project-type-documentation"><a href="/docs/project-types/advanced-persona-readiness.html" lang="en">Advanced Persona readiness and corrected generic review scaffold (English)</a> — structure is not activation.</p>
<p class="uaix-project-type-documentation"><a href="/docs/project-types/project-member-strategy.html">Existing project member tools</a> · <a href="/docs/project-types/existing-project-work-prompt.html">Work prompt</a> · <a href="/uaix-project-types.html">Universal project types</a> · <a href="/docs/project-types/book-workspace/index.html">Book writing workspace</a> · <a href="/assets/project-types/project-types.json">Project type registry (JSON)</a> · deployment 2026.12.06.26</p>
<link rel="stylesheet" href="/assets/project-types/profile.css?v=2026.12.06.26">
<script src="/assets/project-types/registry.js?v=2026.12.06.26" defer></script>
<script src="/assets/project-types/project-profile.js?v=2026.12.06.26" defer></script>
<script src="/assets/project-types/book-workspace.js?v=2026.12.06.16" defer></script>
<script src="/assets/project-types/book-ui.js?v=2026.12.06.26" defer></script>
<script src="/assets/project-types/native-interface.js?v=2026.12.06.26" defer></script>
<script src="/assets/js/ai-memory-wizard.js?v=2026.12.06.26" defer></script>
