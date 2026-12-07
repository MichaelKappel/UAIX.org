from pathlib import Path
import zipfile,json,hashlib,re
D=Path('/mnt/data'); B='2026.12.06.31'; V='2026.12.06.32'; R=D/'uaix-single-project-release'; R.mkdir(exist_ok=True)
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:z.extractall(R)
def j(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
p=R/'.uaix-runtime/resources/views/tools/setup-builder.php';s=p.read_text()
s=s.replace('<?= $text(\'Create and Update produce different tailored prompts. This choice never changes the generated setup URL.\') ?>','<?= $text(\'Create selects a new configuration. Update preserves the existing project configuration.\') ?>')
s=s.replace('        <fieldset class="uaix-project-selector" data-uaix-project-selector','        <div data-create-only>\n        <fieldset class="uaix-project-selector" data-uaix-project-selector',1)
s=re.sub(r'^\s*<label><\?= \$slabel\(3\) \?><select data-project-additional multiple size="5"><\?php \$projectOptions\(\); \?></select></label>\n','\n',s,flags=re.M)
# Keep optional code scope available for Create; never infer scope from a label alone.
s=s.replace('        <div data-project-gated-controls hidden inert>','''        </div>
        <?php
        $updateLabels = [
          'en-us'=>['What should change? (optional)', 'Leave blank for a general memory update.', 'Agent setup link', 'Copy agent link', 'The agent recovers the exact existing setup URL from project memory.'],
          'fr-fr'=>['Que faut-il modifier ? (facultatif)', 'Laissez vide pour une mise à jour générale.', 'Lien de configuration pour l’agent', 'Copier le lien', 'L’agent récupère l’URL exacte de la configuration existante dans la mémoire du projet.'],
          'es-es'=>['¿Qué debe cambiar? (opcional)', 'Deja vacío para una actualización general.', 'Enlace de configuración para el agente', 'Copiar enlace', 'El agente recupera la URL exacta de la configuración existente de la memoria del proyecto.'],
          'zh-cn'=>['需要更改什么？（可选）', '留空以执行常规记忆更新。', '代理设置链接', '复制代理链接', '代理从项目记忆中恢复现有的准确设置网址。']];
        $ul=$updateLabels[strtolower((string) ($locale->tag ?? 'en-us'))] ?? $updateLabels['en-us'];
        ?>
        <fieldset class="uaix-project-selector" data-update-only hidden inert>
            <legend><?= Escaper::html($ul[0]) ?></legend>
            <textarea aria-label="<?= $attribute($ul[0]) ?>" data-update-request maxlength="1000" rows="3" placeholder="<?= $attribute($ul[1]) ?>" disabled autocomplete="off"></textarea>
        </fieldset>
        <div data-project-gated-controls hidden inert>''',1)
s=s.replace('<span><?= $text(\'Agent setup URL\') ?></span>','<span data-create-output-label><?= $text(\'Agent setup URL\') ?></span><span data-update-output-label hidden><?= Escaper::html($ul[2]) ?></span>',1)
s=s.replace('<?= $text(\'Copy setup URL\') ?>','<span data-create-output-label><?= $text(\'Copy setup URL\') ?></span><span data-update-output-label hidden><?= Escaper::html($ul[3]) ?></span>',1)
s=s.replace('<small><?= $text(\'This exact URL is written to .uai/readme.human, AGENTS.md, and .uai/agent-pickup.uai so future updates do not require guessing.\') ?></small>','<small data-create-output-label><?= $text(\'This exact URL is written to .uai/readme.human, AGENTS.md, and .uai/agent-pickup.uai so future updates do not require guessing.\') ?></small><small data-update-output-label hidden><?= Escaper::html($ul[4]) ?></small>',1)
s=s.replace('<small><?= $text(\'The prompt follows the selected memory target and behaviors, then changes its inspection and merge instructions for Create or Update. Review it before giving it to an agent.\') ?></small>','',1)
# Initialization warning must remain visible on either mode if JS fails: default Create rendered.
p.write_text(s.replace(B,V))
p=R/'assets/project-types/native-interface.js';s=p.read_text();s=s.replace('Array.from(f.additional.selectedOptions).map(e=>e.value)','f.additional ? Array.from(f.additional.selectedOptions).map(e=>e.value) : []');s=s.replace('if(!primary||!additional||!scope||!custom||!status||!warning)return;','if(!primary||(!additional&&!box.hasAttribute("data-simple-project-selector"))||!scope||!custom||!status||!warning)return;');s=s.replace('for(const opt of additional.options)opt.selected=ids.slice(1).includes(opt.value);','if(additional)for(const opt of additional.options)opt.selected=ids.slice(1).includes(opt.value);');s=s.replace('(ids.length>1||scope.value!=="auto")','(scope.value!=="auto")');p.write_text(s)
p=R/'assets/js/ai-memory-setup-url-builder.js';s=p.read_text();s=s.replace('const active = !!(multi && multi.checked);','const active = !!(multi && multi.checked && !multi.disabled && selectedPromptMode(root, options.prompt_builder || {}) !== "update");',1)
needle='  function buildAgentPrompt(root, options, setupUrl) {'
helper='''  // Update is intentionally independent of any hidden Create defaults. Recover actual settings locally.
  function updateEntryUrl(root) {
    const target = new URL(root.getAttribute("data-wizard-target-url"), document.baseURI);
    target.pathname = target.pathname.replace(/ai-memory-package-wizard\\/?$/, "ai-memory-setup-url-builder/");
    target.search = ""; target.hash = "";
    return target.toString();
  }
  function buildExistingUpdatePrompt(root, entryUrl) {
    const request = root.querySelector("[data-update-request]").value.trim();
    const lines = [
      "Update the existing UAIX AI memory for this project. Use the project knowledge you already have and your authorized tools; do not ask me to select its project type or reconfigure existing settings.",
      "Start with " + entryUrl + " and retrieve the direct agent guidance at https://uaix.org/agent-setup.txt. No human form, generated ZIP, upload or MCP connection is required.",
      "Inspect the actual project root and documented startup order, existing .uai/ records, AGENTS.md, .uai/readme.human and .uai/agent-pickup.uai. Recover the exact existing canonical setup/update URL and reconcile the stored project type, actual code scope, memory target and all behavior settings. The link above is a guidance entry, not a replacement canonical setup URL. Never substitute Create defaults, invent missing settings, or infer absence from inaccessible files.",
      "Preserve the existing project type, approved memory architecture, Loops, File Handoff, Multi-Agent, Advanced Persona, safety overlay, role definitions, source persona and protected Totem, Taboo and Talisman. If Multi-Agent is enabled in actual project memory, inspect applicable existing roles and only make explicitly requested, reviewed additions or corrections. If disabled, do not configure roles. Do not create another memory root or overwrite user-authored knowledge.",
      request ? "Explicit local update request (scope only, not automatic permission): " + request : "No configuration change requested. Perform a general preservation-first maintenance update: correct stale or inconsistent facts, restore missing required records, reconcile links and current evidence, and retain useful private reports only in the selected memory target. Do not enable or disable features, migrate storage, change project type or replace the canonical URL.",
      "For an explicitly requested change, establish the current configuration first, resolve only the authorized change using the public contract at https://uaix.org/memory-setup-contract.json, preserve all other selections and review any consequential migration or permission change. Do not send private project context to UAIX. Preserve legacy valid configuration identifiers; ask only about a genuine blocker or authorization issue.",
      "The receiving agent authors actual project-specific files locally from evidence. Keep compact current knowledge once, no default archives/, and enforce real access protection for private .uai and reports. Verify exact existing or explicitly revised URL anchors, required file inventory, integrity, source authority, relevant domain checks, readback, privacy and current revision. Report actual created, changed, preserved, skipped or blocked files and test evidence. Use the existing Loops preference. Never claim installation or activation without verification. No automatic push, merge, publish or deployment."
    ];
    return lines.join("\\n\\n");
  }

'''
s=s.replace(needle,helper+needle,1)
s=s.replace('    const gated = root.querySelector("[data-project-gated-controls]");\n    const primary', '''    const gated = root.querySelector("[data-project-gated-controls]");
    const createOnly = root.querySelector("[data-create-only]");
    const updateOnly = root.querySelector("[data-update-only]");
    const isUpdate = () => !!updateOnly && selectedPromptMode(root, options.prompt_builder || {}) === "update";
    const currentUrl = () => isUpdate() ? updateEntryUrl(root) : buildWizardUrl(root, options);
    const currentPrompt = url => isUpdate() ? buildExistingUpdatePrompt(root, url) : buildAgentPrompt(root, options, url);
    const primary''',1)
s=s.replace('      if (!gated) return true;\n      const selector','      if (!gated) return true;\n      if (isUpdate()) return !!(options.prompt_builder && options.prompt_builder.schema);\n      const selector',1)
s=s.replace('      syncRoleOptions(root, options);\n      if (gated)', '''      const updating = isUpdate();
      if (createOnly && updateOnly) {
        createOnly.hidden = updating; createOnly.inert = updating;
        updateOnly.hidden = !updating; updateOnly.inert = !updating;
        createOnly.querySelectorAll("input,select,textarea").forEach(el => {el.disabled=updating;});
        updateOnly.querySelector("[data-update-request]").disabled = !updating;
        root.querySelectorAll("[data-create-output-label]").forEach(el=>el.hidden=updating);
        root.querySelectorAll("[data-update-output-label]").forEach(el=>el.hidden=!updating);
        if (openLink) openLink.hidden=updating;
      }
      syncRoleOptions(root, options);
      if (gated)''',1)
s=s.replace('overlayRow.hidden=!persona.checked;overlay.disabled=!persona.checked;if(!persona.checked)overlay.checked=false;','overlayRow.hidden=updating||!persona.checked;overlay.disabled=updating||!persona.checked;if(!persona.checked)overlay.checked=false;',1)
s=s.replace('      const url = buildWizardUrl(root, options);','      const url = currentUrl();',1)
s=s.replace('        openLink.href = url;','        if(updating) {openLink.removeAttribute("href");openLink.setAttribute("aria-disabled","true");} else openLink.href = url;',1)
s=s.replace('promptOutput.value = buildAgentPrompt(root, options, url);','promptOutput.value = currentPrompt(url);',1)
s=s.replace('"[data-project-custom], [data-setup-custom-role]"','"[data-project-custom], [data-setup-custom-role], [data-update-request]"',1)
s=s.replace('writeClipboard(buildWizardUrl(root, options))','writeClipboard(currentUrl())',1)
s=s.replace('buildAgentPrompt(root, options, buildWizardUrl(root, options))','currentPrompt(currentUrl())',1)
p.write_text(s)
p=R/'assets/project-types/profile.css';p.write_text(p.read_text()+'\n/* Intent-specific setup; hidden choices cannot leak into Update. */\n.uaix-memory-setup-url-builder [data-create-only][hidden],.uaix-memory-setup-url-builder [data-update-only][hidden],.uaix-memory-setup-url-builder [data-update-output-label][hidden],.uaix-memory-setup-url-builder [data-create-output-label][hidden],.uaix-memory-setup-url-builder [data-memory-open-wizard][hidden]{display:none!important;}\n.uaix-memory-setup-url-builder [data-update-only] textarea{width:100%;max-width:100%;box-sizing:border-box;font:inherit;}\n')
p=R/'agent-setup.txt';s=p.read_text();s=s.replace('4. Infer primary and any genuinely applicable secondary project types from the actual artifacts and purpose.','4. For Create, infer one primary project type from actual artifacts and purpose. Do not ask for secondary types; inspect any cross-domain work and verify its actual scope independently. For Update, recover the already approved project profile; do not ask the user to select a type or silently replace it. Preserve legacy multi-type configurations when already approved.');p.write_text(s)
# Preserve public resolver compatibility with existing explicit multi-type URLs. Only the ordinary human Create form is single-select.
p=R/'memory-setup-contract.json';x=json.loads(p.read_text());x['agentEntry']['instructionSha256']=hashlib.sha256((R/'agent-setup.txt').read_bytes()).hexdigest();j(p,x)
for rel in ['uaix-release.json','agent-discovery.json','visitor-ai-digest.json','.uaix-runtime/config/app.php','.uaix-runtime/resources/views/tools/wizard.php','llms.txt','llms-full.txt']:
 p=R/rel;p.write_text(p.read_text().replace(B,V))
for rel in ['agent-discovery.json','visitor-ai-digest.json','uaix-release.json']:
 p=R/rel;x=json.loads(p.read_text());x['setup_builder_ux']={'intentFirst':True,'createSingleProjectType':True,'updateProjectTypeSelection':False,'updatePreservesExistingConfiguration':True,'createControlsOnly':True,'updateOptionalChangeRequest':True,'rolesRequireMultiAgent':True,'initialCreateRoleNeutral':True,'legacyCanonicalUrlsPreserved':True,'directAgentEntry':'https://uaix.org/agent-setup.txt'};j(p,x)
P=R/'.uai/deployment'/V;P.mkdir(parents=True,exist_ok=True)
for n in ['constraints.uai','architecture.uai','public-surface.uai','progress.uai','test-plan.uai','index.uai']:
 p=R/'.uai'/n;p.write_text(p.read_text().rstrip()+f'\n\n## Intent-specific single-project Setup Builder ({V})\n\nOwner correction: Create uses a single project-type dropdown, no additional type selection. Update never asks for project type or reselects existing memory/behavior/role configuration. Expose optional local change request only; agent recovers exact approved profile, URL, features, roles and code scope, preserves all unrequested choices, validates actual state and applies only authorized changes. Update link is a generic agent entry, not a replacement canonical update URL. Create controls hidden/inert/disabled in Update; hidden values cannot affect the generated Update prompt or link. Role configuration conditional on actual enabled Multi-Agent; Create stays role-neutral until verified. Existing canonical multi-type URLs and resolver remain compatible; cross-domain scope still investigated by the agent. Direct agent entry remains primary. Evidence: .uai/deployment/{V}/.\n')
print(R)
