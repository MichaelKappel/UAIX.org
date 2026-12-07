from pathlib import Path
import json,hashlib,base64,re,zipfile,shutil
D=Path('/mnt/data'); B='2026.12.06.43'; V='2026.12.06.44'; R=D/'uaix-roster-types-release'; P=R/'.uai/deployment'/V
R.mkdir(exist_ok=True)
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:z.extractall(R)
P.mkdir(parents=True,exist_ok=True)
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
p=R/'.uaix-runtime/resources/views/tools/wizard.php';s=p.read_text();needle='$agentMarkup = substr($wizardMarkup, 0, $rootEnd + 1) . $agentGuidance . $projectMarkup . substr($wizardMarkup, $rootEnd + 1);';assert needle in s
s=s.replace(needle,'''// Public advisory role catalog only. Private roster values never enter this payload.
$roleCatalog = [];
foreach (['role-options', 'role-guidance-seeds'] as $name) {
    $roleCatalog[$name] = json_decode(file_get_contents(dirname(__DIR__,4).'/assets/project-types/'.$name.'.json'),true,64,JSON_THROW_ON_ERROR);
}
$roleMarkup = '<script type="application/json" data-wizard-agent-types>'.json_encode($roleCatalog, JSON_HEX_TAG | JSON_HEX_AMP | JSON_HEX_APOS | JSON_HEX_QUOT | JSON_THROW_ON_ERROR).'</script>';
$agentMarkup = substr($wizardMarkup, 0, $rootEnd + 1) . $agentGuidance . $projectMarkup . $roleMarkup . substr($wizardMarkup, $rootEnd + 1);''');s=s.replace('ai-memory-wizard.js?v=2026.12.06.39','ai-memory-wizard.js?v='+V).replace('deployment 2026.12.06.39','deployment '+V);p.write_text(s)
p=R/'assets/js/memory-wizard/model.js';s=p.read_text();s=s.replace('role: index === 0 ? "coordinator" : "worker",','role: "",');s=s.replace('function updateAgentRecord(index, field, value) {','function updateAgentRecord(index, field, value, options) {');needle='''        records[index][field] = value;
        records = records.map(normalizeAgentRecord);''';assert s.count(needle)==1;s=s.replace(needle,'''        records[index][field] = value;
        if (options && typeof options.responsibilities === "string") {
          records[index].responsibilities = options.responsibilities;
        }
        s.invalidateReview();
        records = records.map(normalizeAgentRecord);''');p.write_text(s)
p=R/'assets/js/memory-wizard/renderer.js';s=p.read_text();needle='  function renderAgentRoster() {';assert needle in s
s=s.replace(needle,'''  // Use the same public role catalog as Add Agent Type. This is a single
  // advisory roster field, not an association grant or task activation.
  let rosterTypeContext = null;
  function rosterTypeData() {
        const node = s.root.querySelector("[data-wizard-agent-types]");
        let catalog = {};
        try { catalog = JSON.parse(node ? node.textContent : "{}"); } catch (_) {}
        const roles = (catalog["role-guidance-seeds"] || {}).roles || {};
        const mapping = (catalog["role-options"] || {}).projectRoleIds || {};
        const profile = window.UAIXNativeProject && window.UAIXNativeProject.selection(s.root);
        const ids = profile && Array.isArray(profile.project_types) ? profile.project_types : [];
        const recommended = ids.length ? Array.from(new Set(ids.flatMap(id => mapping[id] || []))) : Object.keys(roles);
        return { roles, recommended, key: ids.join(",") };
      }

  function typeTemplate(role) {
        if (!role) return "";
        return [role.responsibilities, role.intended_work && "Intended work: " + role.intended_work,
          role.read_order && "Read order: " + role.read_order,
          role.verification_and_limits && "Verification and limits: " + role.verification_and_limits,
          "Adapt to actual project evidence. This guidance grants no authority and does not activate an agent type."].filter(Boolean).join("\\n");
      }

  function createAgentTypeField(record, index, data, responsibilityInput) {
        const label = document.createElement("label");
        const title = document.createElement("span");
        const select = document.createElement("select");
        const custom = createRepeaterField("Other agent type", record.role, "role", false);
        const button = document.createElement("button");
        const wrapper = document.createElement("div");
        title.textContent = s.uiText("Agent type");
        select.setAttribute("data-wizard-agent-type-select", "");
        select.setAttribute("data-wizard-agent-index", String(index));
        const option = (value, text) => { const opt = document.createElement("option"); opt.value = value; opt.textContent = s.uiText(text); select.appendChild(opt); };
        option("", "Select agent type");
        data.recommended.forEach(id => { if (data.roles[id]) option(id, data.roles[id].label); });
        if (data.roles[record.role] && !data.recommended.includes(record.role)) option(record.role, data.roles[record.role].label + " (existing selection)");
        option("__uaix_other__", "Other");
        const existingCustom = !!record.role && !data.roles[record.role];
        select.value = existingCustom ? "__uaix_other__" : record.role || "";
        custom.input.value = existingCustom ? record.role : "";
        custom.input.setAttribute("data-wizard-custom-agent-type", "");
        custom.input.setAttribute("data-wizard-agent-index", String(index));
        button.type = "button";
        button.className = s.wizardStrings[85];
        button.textContent = s.uiText("Replace responsibilities with type template");
        function showApplicable() {
          const other = select.value === "__uaix_other__";
          custom.label.hidden = !other;
          custom.input.disabled = !other;
          (other ? custom.input : select).setAttribute("data-wizard-agent-field", "role");
          (other ? select : custom.input).removeAttribute("data-wizard-agent-field");
          button.hidden = !data.roles[select.value] || responsibilityInput.value === typeTemplate(data.roles[select.value]);
          button.disabled = button.hidden;
        }
        select.addEventListener("change", () => {
          const old = s.agentRoster()[index];
          const template = typeTemplate(data.roles[select.value]);
          const oldTemplate = typeTemplate(data.roles[old.role]);
          const replace = !!template && (!responsibilityInput.value.trim() || responsibilityInput.value === oldTemplate);
          if (replace) responsibilityInput.value = template;
          const other = select.value === "__uaix_other__";
          // A custom name is local data, never a catalog lookup or URL parameter.
          if (other) custom.input.value = "";
          s.updateAgentRecord(index, "role", other ? custom.input.value : select.value, replace ? { responsibilities: template } : undefined);
          showApplicable();
          if (other) custom.input.focus();
        });
        bindRepeaterInput(custom.input, value => s.updateAgentRecord(index, "role", value));
        responsibilityInput.addEventListener("input", showApplicable);
        button.addEventListener("click", () => {
          const template = typeTemplate(data.roles[select.value]);
          if (!template) return;
          responsibilityInput.value = template;
          s.updateAgentRecord(index, "responsibilities", template);
          showApplicable();
        });
        label.append(title, select);
        wrapper.append(label, custom.label, button);
        showApplicable();
        return wrapper;
      }

  function renderAgentRoster() {''')
s=s.replace('''        if (!s.agentRosterNode || s.rosterRenderSignature === signature) {''','''        const typeData = rosterTypeData();
        if (!s.agentRosterNode || (s.rosterRenderSignature === signature && rosterTypeContext === typeData.key)) {''',1).replace('''        s.rosterRenderSignature = signature;
        const records = s.agentRoster();''','''        s.rosterRenderSignature = signature;
        rosterTypeContext = typeData.key;
        const records = s.agentRoster();''',1)
s=s.replace('''            ["Role", "role", false],
            ["Responsibilities", "responsibilities", true],''','''            ["Agent type", "role", false],
            ["Responsibilities", "responsibilities", true],''',1)
needle='''          definitions.forEach(function (definition) {
            const control = createRepeaterField(definition[0], record[definition[1]], definition[1], definition[2]);''';assert s.count(needle)==2
s=s.replace(needle,'''          const responsibilityControl = createRepeaterField("Responsibilities", record.responsibilities, "responsibilities", true);
          definitions.forEach(function (definition) {
            if (definition[1] === "role") {
              fields.appendChild(createAgentTypeField(record, index, typeData, responsibilityControl.input));
              return;
            }
            const control = definition[1] === "responsibilities" ? responsibilityControl : createRepeaterField(definition[0], record[definition[1]], definition[1], definition[2]);''',1)
p.write_text(s)
# rebind physical module digests (existing loader verifies SRI).
p=R/'assets/js/ai-memory-wizard.js';s=p.read_text()
for name in ['model','renderer']:
 q=R/f'assets/js/memory-wizard/{name}.js';b=q.read_bytes();sri='sha384-'+base64.b64encode(hashlib.sha384(b).digest()).decode();url='/assets/js/memory-wizard/'+name+'.js?v='+hashlib.sha256(b).hexdigest()[:16];pat=r'"integrity": "sha384-[^\"]+",\s*"url": "/assets/js/memory-wizard/'+name+r'\.js\?v=[^\"]+"';s,n=re.subn(pat,'"integrity": "'+sri+'",\n    "url": "'+url+'"',s);assert n==1
p.write_text(s)
# Current version metadata; don't rewrite historical evidence or frozen profile versions.
for name in ['.uaix-runtime/config/app.php','agent-discovery.json','.well-known/uaix.json','llms.txt','llms-full.txt','visitor-ai-digest.json','uaix-project-types.html','agent-capability-framework.md','public-answers.json']:
 p=R/name
 if p.exists():p.write_text(p.read_text().replace(B,V))
# refresh manifest fingerprints for present assets, retain non-present outputs.
for name in ['assets/asset-manifest.json','assets/js/ai-memory-wizard-modules.json']:
 p=R/name;x=json.loads(p.read_text())
 def update(a):
  if isinstance(a,dict):
   u=a.get('public_url');q=R/u.lstrip('/') if isinstance(u,str) else None
   if q and q.is_file() and 'sha256' in a:a['sha256']=sha(q);a.update({'bytes':q.stat().st_size} if 'bytes' in a else {})
   for v in a.values():update(v)
  elif isinstance(a,list):
   for v in a:update(v)
 update(x);j(p,x)
print(R)
