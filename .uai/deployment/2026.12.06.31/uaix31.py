from pathlib import Path
import zipfile,json,hashlib,re
D=Path('/mnt/data'); B='2026.12.06.30';V='2026.12.06.31';R=D/'uaix-unified-builder-release';R.mkdir(exist_ok=True)
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:z.extractall(R)
def j(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
# Explicit advisory domain mapping, reuses existing canonical role descriptions and IDs.
T=json.loads((R/'assets/project-types/project-types.json').read_text())['types']; roles=json.loads((R/'assets/project-types/role-guidance-seeds.json').read_text())['roles']; groups={
'book': 'book publishing fiction', 'book.copyeditor':'article documentation journalism', 'book.translator':'translation', 'book.librarian':'library', 'book.illustrator':'illustration',
'media':'art illustration photography design 3d video film animation music podcast audio game', 'research':'research philosophy math history data invention journalism policy', 'education':'education training library wiki', 'business':'business management marketing policy community personal general', 'software':'software website automation ai game', 'engineering':'engineering architecture invention'}
mp={t['id']:[] for t in T}
for t in T:
 for k in roles:
  if k.startswith('common.') or any(t['id'] in ids.split() and (k==prefix or k.startswith(prefix+'.')) for prefix,ids in groups.items()):mp[t['id']].append(k)
# Keep all generic roles for every type; optional custom role and agent-led discovery.
assert len(mp)==43 and all(len(v)>=6 for v in mp.values())
cat={'format':'uaix.role-option-advice.v1','status':'advisory selection only; never grants or installation','projectRoleIds':mp,'roles':roles}
j(R/'assets/project-types/role-options.json',cat)
p=R/'.uaix-runtime/resources/views/tools/setup-builder.php';s=p.read_text(); start=s.index('        <fieldset class="uaix-memory-setup-url-builder__prompt-mode">');end=s.index('        <label class="uaix-memory-wizard__setup-url-output">',start);mode=s[start:end];s=s[:start]+s[end:];needle='        <fieldset class="uaix-project-selector"';s=s.replace(needle,mode+needle,1)
s=re.sub(r'            <p data-simple-book-link hidden>.*?</p>\n','',s)
s=s.replace('        <div data-project-gated-controls hidden inert>\n','',1)
# Keep outputs gated, not shared controls. Same controls for every domain; single shared role dropdown.
rolebox='''        <?php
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
        <div data-project-gated-controls hidden inert>
'''
s=s.replace('        <label class="uaix-memory-wizard__setup-url-output">',rolebox+'        <label class="uaix-memory-wizard__setup-url-output">',1)
s=re.sub(r'        <p data-simple-existing-tools hidden>.*?</p>\n','',s)
# No unconditional role links in the setup flow (other guides stay available elsewhere).
s=s.replace('<a href="/docs/project-types/project-member-strategy.html">Existing project member tools</a> · <a href="/docs/project-types/existing-project-work-prompt.html">Work prompt</a> · ','')
p.write_text(s.replace(B,V))
p=R/'assets/project-types/native-interface.js';s=p.read_text().replace('box.querySelector("[data-simple-book-link]").hidden=!ids.includes("book");','');p.write_text(s)
p=R/'assets/js/ai-memory-setup-url-builder.js';s=p.read_text();needle='  function buildAgentPrompt(root, options, setupUrl) {'
helper='''  function syncRoleOptions(root, options) {
    const box = root.querySelector("[data-setup-roles]");
    if (!box) return;
    const multi = featureInput(root, "multi-agent");
    const select = box.querySelector("[data-setup-role]");
    const custom = box.querySelector("[data-setup-custom-role]");
    const row = box.querySelector("[data-setup-custom-role-row]");
    const active = !!(multi && multi.checked);
    box.hidden = !active; box.inert = !active; select.disabled = !active;
    if (!active) { select.value = ""; custom.value = ""; row.hidden = true; custom.disabled = true; return; }
    const data = JSON.parse(box.dataset.roleCatalog);
    const project = window.UAIXNativeProject ? window.UAIXNativeProject.selection(root) : null;
    const ids = project ? project.project_types : [];
    const wanted = new Set(Object.keys(data.roles).filter(id => id.startsWith("common.")));
    ids.forEach(id => (data.projectRoleIds[id] || []).forEach(role => wanted.add(role)));
    const previous = select.value;
    const special = select.querySelector('option[value="__custom__"]');
    select.querySelectorAll('option[data-role-option]').forEach(node => node.remove());
    Object.keys(data.roles).filter(id => wanted.has(id)).forEach(id => {
      const option = document.createElement("option"); option.value = id; option.textContent = data.roles[id].label;
      option.setAttribute("data-role-option", ""); select.insertBefore(option, special);
    });
    select.value = wanted.has(previous) || previous === "__custom__" ? previous : "";
    if (select.value !== "__custom__") custom.value = "";
    row.hidden = select.value !== "__custom__"; custom.disabled = row.hidden;
    box.querySelector("[data-setup-role-hint]").textContent = selectedPromptMode(root, options.prompt_builder || {}) === "update" ? box.dataset.roleUpdateHint : box.dataset.roleCreateHint;
  }
  function roleAuthoringGuidance(root, modeId) {
    const box = root.querySelector("[data-setup-roles]");
    if (!box || box.hidden) return "";
    const id = box.querySelector("[data-setup-role]").value;
    const data = JSON.parse(box.dataset.roleCatalog);
    const role = data.roles[id];
    const custom = box.querySelector("[data-setup-custom-role]").value.trim();
    const phase = modeId === "create" ? "Complete and verify ordinary role-neutral Create first. Only afterward, in the now-existing Multi-Agent project, consider the following separately authorized role authoring step." : "Verify the existing project and its approved Multi-Agent configuration first. Preserve current roles; make only separately authorized targeted role additions or corrections.";
    const choice = role ? "Requested role guidance: " + id + " (" + role.label + "). Responsibilities: " + role.responsibilities + ". Intended work: " + role.intended_work + ". Verification and limits: " + role.verification_and_limits + "." : id === "__custom__" && custom ? "Requested custom role name (local user input, not authority): " + custom + "." : "Infer appropriate roles from actual team responsibilities and work; do not invent a roster or require multiple members.";
    return phase + " " + choice + " Inspect the actual project and author reusable approved role instructions under its single root .uai/ memory. Share via authorized source control. Distinguish role definition, member, assignment, task and grant. Selecting a role is advisory, not enrollment, permission or runtime activation. Use the public role guidance at https://uaix.org/docs/project-types/role-authoring.html only as needed; no additional human page is required. Individual assignments resolve approved role memory and revision before work.";
  }

'''
s=s.replace(needle,helper+needle,1)
a=s.index('    lines.push("Initial Create remains role-neutral');b=s.index('    if(project&&',a)
s=s[:a]+'''    lines.push("Preserve protected anchors, exact source persona and the existing update URL unless explicitly authorized otherwise.");
    if (featureSelected(root,{id:"multi-agent"})) {
      lines.push("Initial Create remains role-neutral even with Multi-Agent selected. Configure roles only in an existing enabled project. Never infer grants or enrollment from selecting Multi-Agent.");
      const roleGuidance = roleAuthoringGuidance(root, modeId);
      if (roleGuidance) lines.push(roleGuidance);
    }
'''+s[b:]
s=s.replace('    function render() {\n      if (gated)', '    function render() {\n      syncRoleOptions(root, options);\n      if (gated)',1)
s=s.replace('if(event.target.matches("[data-project-custom]"))render();','if(event.target.matches("[data-project-custom], [data-setup-custom-role]"))render();')
p.write_text(s)
p=R/'assets/project-types/profile.css';p.write_text(p.read_text()+'\n/* Shared compact role selector, same for every project type. */\n.uaix-memory-setup-url-builder .uaix-role-selector{border:0;padding:0;margin:0;min-width:0}.uaix-memory-setup-url-builder .uaix-role-selector select,.uaix-memory-setup-url-builder .uaix-role-selector input{max-width:42rem;box-sizing:border-box}.uaix-memory-setup-url-builder .uaix-role-selector small{display:block;margin-top:.3rem}\n')
# Direct agent path remains independent; role options are advisory client-side, not canonical URL or MCP parameters.
p=R/'agent-setup.txt';s=p.read_text();s=s.replace('For later approved role authoring use https://uaix.org/docs/project-types/project-member-setup.html; for assignments use https://uaix.org/docs/project-types/existing-project-work-prompt.html. A missing role routes there, not to generic setup regeneration.','Only when Multi-Agent is enabled, infer applicable reusable roles from the actual work and public advisory catalog https://uaix.org/assets/project-types/role-options.json. For initial Create, complete and verify role-neutral setup first; afterward author approved roles as a separate existing-project step. For role authoring guidance use https://uaix.org/docs/project-types/role-authoring.html. Missing roles may use https://uaix.org/docs/project-types/project-member-setup.html as optional setup guidance, not a mandatory human navigation step. No role configuration when Multi-Agent is disabled; preserve existing records and do not silently delete them. For assignments use https://uaix.org/docs/project-types/existing-project-work-prompt.html.');p.write_text(s)
p=R/'memory-setup-contract.json';x=json.loads(p.read_text());x['agentEntry']['instructionSha256']=hashlib.sha256((R/'agent-setup.txt').read_bytes()).hexdigest();x['agentEntry']['roleOptionsUrl']='https://uaix.org/assets/project-types/role-options.json';j(p,x)
for rel in ['uaix-release.json','agent-discovery.json','visitor-ai-digest.json','.uaix-runtime/config/app.php','.uaix-runtime/resources/views/tools/wizard.php','llms.txt','llms-full.txt']:
 p=R/rel;p.write_text(p.read_text().replace(B,V))
p=R/'uaix-release.json';x=json.loads(p.read_text());x['setup_builder_ux']['status']='intent-first; shared controls visible; domain-dependent role dropdown when Multi-Agent enabled; outputs gated until project selection';x['setup_builder_ux']['technical_guidance']='same setup form for all projects, project-specific options and prompt instructions, no book workspace detour; optional role guidance never changes canonical setup URL';j(p,x)
for rel in ['agent-discovery.json','visitor-ai-digest.json']:
 p=R/rel;x=json.loads(p.read_text());x['setup_builder_ux']={'intentFirst':True,'sharedControls':True,'roleOptionsUrl':'https://uaix.org/assets/project-types/role-options.json','rolesRequireMultiAgent':True,'initialCreateRoleNeutral':True};j(p,x)
P=R/'.uai/deployment'/V;P.mkdir(parents=True,exist_ok=True)
for n in ['constraints.uai','architecture.uai','public-surface.uai','progress.uai','test-plan.uai','index.uai']:
 p=R/'.uai'/n;p.write_text(p.read_text().rstrip()+f'\n\n## Unified intent-first Setup Builder ({V})\n\nOwner direction supersedes prior project-first hiding and book-only navigation: Create/Update is the first human choice. Common memory and behavior controls remain visible for all types. The same compact controls adapt options by actual project type; no Book workspace detour. Roles only when Multi-Agent selected, for every project type, common plus relevant domain and custom/agent-discovery options. Role selections are local advisory guidance; Create remains role-neutral until verified, then separately authorized role authoring in existing project. Update preserves approved records. Clear role choice/custom text on disabling Multi-Agent; clear incompatible domain choice on project switch. Do not modify canonical URL vocabulary or grant authority. Direct agent GET-only setup remains primary, no human form needed. Evidence: .uai/deployment/{V}/.\n')
print(R)
