from pathlib import Path
import shutil,json,hashlib,re,base64,gzip
D=Path('/mnt/data');B='2026.12.06.44';V='2026.12.06.45';S=D/'uaix-roster-types-release';R=D/'uaix-draft-preview-release'
assert not R.exists();shutil.copytree(S,R)
P=R/'.uai/deployment'/V;P.mkdir(parents=True)
# Reuse the native module scope and existing file generators; no final-export bypass.
p=R/'assets/js/memory-wizard/controller.js';s=p.read_text();pos=s.index('  function populateWizardCatalogOptions()')
s=s[:pos]+'''  // Draft-only export. It is deliberately separate from exportBundle() and final review.
  let draftPanel = null;
  let draftTimer = null;
  let draftPending = null;
  let draftFailedKey = "";
  let draftFiles = [];

  function draftSnapshot(includeTemplates) {
    const bundle = s.currentBundle();
    const ready = !!bundle && s.payloadState === "catalog-ready" && s.bundlePayloadReady(bundle);
    const profile = window.UAIXNativeProject && window.UAIXNativeProject.selection(s.root);
    const snapshot = {
      schema: "uaix.wizard.draft-preview.v1", status: "unreviewed_draft", installable: false,
      note: "Configuration and advisory template previews only. The receiving agent must inspect, author and verify actual project memory. Do not install these as .uai files.",
      step: s.activeStep, total_steps: s.totalSteps,
      catalog_state: s.payloadState, template_state: includeTemplates && ready ? "previewed" : "not_previewed",
      setup_url: s.payloadState === "catalog-ready" ? s.setupModeUpdateUrl() : null,
      agent_instructions: "https://uaix.org/agent-setup.txt",
      project_profile: s.redactSecretValues(profile || null),
      configuration: s.collectDraft(), templates: []
    };
    if (!includeTemplates || !ready) return snapshot;
    const overlay = s.buildOverlay(bundle);
    const seen = new Set();
    const files = s.generatedFiles(bundle).concat(s.decoratedCanonicalFiles(bundle, overlay));
    files.forEach(function (file) {
      if (!file || typeof file.path !== "string" || typeof file.content !== "string" || !s.isPackageFileEnabled(file) || seen.has(file.path)) return;
      seen.add(file.path);
      // Never present draft content that the existing secret heuristic flags.
      const blocked = s.containsSecretMaterial(file.path) || s.containsSecretMaterial(file.content);
      snapshot.templates.push({ path: s.containsSecretMaterial(file.path) ? "[redacted path]" : file.path,
        content: blocked ? "[Withheld: possible secret-like material. Inspect locally and remove secrets before final review.]" : file.content,
        withheld: blocked });
    });
    return snapshot;
  }

  function draftConfigText(snapshot) {
    const config = Object.assign({}, snapshot);
    config.templates = snapshot.templates.map(function (file, i) {
      return { path: file.path, withheld: file.withheld, draft_file: "draft-templates/" + String(i + 1).padStart(3, "0") + ".txt" };
    });
    return JSON.stringify(config, null, 2) + "\\n";
  }

  function draftArchiveEntries(snapshot) {
    return [{path: "DRAFT-README.txt", content: snapshot.note + "\\nThis archive is not validated, activation-ready, or a completed project. The indexed text files are advisory previews, not installable paths. Treat as private.\\n"},
      {path: "draft-configuration.json", content: draftConfigText(snapshot)}].concat(snapshot.templates.map(function (file, i) {
      return {path: "draft-templates/" + String(i + 1).padStart(3, "0") + ".txt", content: file.content};
    }));
  }

  function draftStatus(message) {
    if (draftPanel) draftPanel.querySelector("[data-draft-status]").textContent = message;
  }

  function paintDraftPreview() {
    if (!draftPanel || !draftPanel.open) return;
    try {
      const snapshot = draftSnapshot(true);
      const selector = draftPanel.querySelector("[data-draft-file]");
      const selectedPath = draftFiles[Number(selector.value)] && draftFiles[Number(selector.value)].path;
      draftFiles = snapshot.templates;
      selector.textContent = "";
      const configOption = document.createElement("option");
      configOption.value = "config"; configOption.textContent = "Configuration and planned files";
      selector.appendChild(configOption);
      draftFiles.forEach(function (file, i) {
        const option = document.createElement("option");
        option.value = String(i); option.textContent = file.path + (file.withheld ? " (withheld)" : "");
        selector.appendChild(option);
      });
      const selectedIndex = draftFiles.findIndex(function (file) { return file.path === selectedPath; });
      selector.value = selectedIndex < 0 ? "config" : String(selectedIndex);
      draftPanel.querySelector("[data-draft-content]").textContent = selectedIndex < 0 ? draftConfigText(snapshot) : draftFiles[selectedIndex].content;
      draftPanel.querySelector("[data-draft-download-file]").disabled = selectedIndex < 0;
      draftStatus(snapshot.template_state === "previewed" ? draftFiles.length + " draft file preview(s). Final review still required." : "Configuration available. File previews not loaded yet.");
    } catch (_error) {
      draftFiles = [];
      draftPanel.querySelector("[data-draft-file]").textContent = "";
      draftPanel.querySelector("[data-draft-content]").textContent = "";
      draftPanel.querySelector("[data-draft-download-file]").disabled = true;
      draftStatus("Draft template preview unavailable. Download the configuration or retry.");
    }
  }

  async function loadDraftTemplates() {
    const bundle = s.currentBundle();
    if (!bundle || s.payloadState !== "catalog-ready") throw new Error("Catalog unavailable");
    const key = s.bundlePayloadKey(bundle);
    await s.loadBundlePayload(bundle);
    if (s.bundlePayloadKey(s.currentBundle()) !== key || !s.bundlePayloadReady(s.currentBundle())) throw new Error("Selection changed");
  }

  function refreshDraftPreview() {
    if (!draftPanel || !draftPanel.open) return;
    window.clearTimeout(draftTimer);
    draftTimer = window.setTimeout(function () {
      if (!draftPanel.open || s.root.hasAttribute("data-wizard-composing")) return;
      paintDraftPreview();
      const bundle = s.currentBundle();
      const key = s.bundlePayloadKey(bundle);
      if (s.payloadState !== "catalog-ready" || !key || s.bundlePayloadReady(bundle) || draftPending === key || draftFailedKey === key) return;
      draftPending = key;
      draftStatus("Loading current file templates…");
      loadDraftTemplates().then(function () { if (draftPanel.open) refreshDraftPreview(); }).catch(function () {
        draftFailedKey = key;
        if (draftPanel.open && s.bundlePayloadKey(s.currentBundle()) === key) draftStatus("File previews unavailable. Configuration download remains available; retry to load templates.");
      }).finally(function () { if (draftPending === key) draftPending = null; });
    }, 160);
  }

  function bindDraftPreview() {
    draftPanel = s.root.querySelector("[data-wizard-draft-preview]");
    if (!draftPanel) return;
    const controls = draftPanel.querySelectorAll("button, select");
    controls.forEach(function (node) { node.disabled = false; });
    draftPanel.querySelector("[data-draft-download-file]").disabled = true;
    draftPanel.addEventListener("toggle", refreshDraftPreview);
    draftPanel.querySelector("[data-draft-file]").addEventListener("change", paintDraftPreview);
    draftPanel.querySelector("[data-draft-retry]").addEventListener("click", function () { draftFailedKey = ""; refreshDraftPreview(); });
    draftPanel.querySelector("[data-draft-download-config]").addEventListener("click", function () {
      try {
        if (s.root.hasAttribute("data-wizard-composing")) throw new Error("Composition in progress");
        downloadText("uaix-draft-configuration.json", draftConfigText(draftSnapshot(false)), "application/json");
        draftStatus("Current configuration downloaded as an unreviewed draft.");
      } catch (_error) { draftStatus("Configuration download unavailable. Finish editing and retry."); }
    });
    draftPanel.querySelector("[data-draft-download-file]").addEventListener("click", function () {
      try {
        if (s.root.hasAttribute("data-wizard-composing")) throw new Error("Composition in progress");
        const index = Number(draftPanel.querySelector("[data-draft-file]").value);
        const oldFile = draftFiles[index];
        const current = draftSnapshot(true).templates.find(function (file) { return oldFile && file.path === oldFile.path; });
        if (!current) throw new Error("Template changed");
        downloadText("uaix-draft-template.txt", current.content, "text/plain");
        draftStatus("Selected draft preview downloaded.");
      } catch (_error) { draftStatus("Template changed or unavailable. Refresh and retry."); }
    });
    const zipButton = draftPanel.querySelector("[data-draft-download-zip]");
    zipButton.addEventListener("click", async function () {
      zipButton.disabled = true;
      try {
        if (s.root.hasAttribute("data-wizard-composing")) throw new Error("Composition in progress");
        draftStatus("Preparing draft ZIP…");
        await loadDraftTemplates();
        const packageModule = await s.modules.packageHandling.loadPackageModule();
        if (s.root.hasAttribute("data-wizard-composing")) throw new Error("Composition in progress");
        const snapshot = draftSnapshot(true);
        if (snapshot.template_state !== "previewed") throw new Error("Templates unavailable");
        const blob = packageModule.createZipBlob(draftArchiveEntries(snapshot));
        const url = URL.createObjectURL(blob);
        const link = document.createElement("a");
        link.href = url; link.download = "uaix-unreviewed-draft.zip";
        document.body.appendChild(link); link.click(); link.remove();
        window.setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
        draftStatus("Draft ZIP downloaded. Not a verified project package.");
      } catch (_error) { draftStatus("Draft ZIP unavailable. Download the configuration or retry after templates load."); }
      finally { zipButton.disabled = false; }
    });
    refreshDraftPreview();
  }

'''+s[pos:]
s=s.replace('''        bindNativeComposition();
        const { slugField''','''        bindNativeComposition();
        bindDraftPreview();
        const { slugField''',1)
s=s.replace('''    downloadText: downloadText,''','''    draftSnapshot: draftSnapshot,
    draftConfigText: draftConfigText,
    draftArchiveEntries: draftArchiveEntries,
    refreshDraftPreview: refreshDraftPreview,
    bindDraftPreview: bindDraftPreview,
    downloadText: downloadText,''',1)
p.write_text(s)
p=R/'assets/js/memory-wizard/renderer.js';s=p.read_text().replace('''        if (s.root.hasAttribute("data-wizard-composing")) { return; }
        const bundle = s.currentBundle();''','''        if (s.root.hasAttribute("data-wizard-composing")) { return; }
        if (s.refreshDraftPreview) s.refreshDraftPreview();
        const bundle = s.currentBundle();''',1);p.write_text(s)
# Add one disclosure panel outside the step panels. Preserve canonical stored fragments.
p=R/'.uaix-runtime/resources/views/tools/wizard.php';s=p.read_text();needle='// Public advisory role catalog only.'
markup='''$draftPreviewMarkup = <<<'HTML'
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
'''
assert needle in s;s=s.replace(needle,markup+needle,1);s=s.replace('''$agentMarkup = preg_replace('~<button\\b''','''$agentMarkup = preg_replace('~(<div class="uaix-memory-wizard__assistive-row">)~', $draftPreviewMarkup . '$1', $agentMarkup, 1);
$agentMarkup = preg_replace('~<button\\b''',1);s=s.replace(B,V);s=s.replace('<script src="/assets/js/ai-memory-wizard.js', '<link rel="stylesheet" href="/assets/project-types/wizard-draft.css?v='+V+'">\n<script src="/assets/js/ai-memory-wizard.js');p.write_text(s)
p=R/'assets/project-types/wizard-draft.css';p.write_text('''/* Draft preview only; leave existing Wizard and Builder controls unchanged. */
.uaix-memory-wizard .uaix-wizard-draft-preview { margin: .8rem 0; border: 1px solid #b9cbdc; border-radius: .45rem; background: #fff; color: #19354a; }
.uaix-memory-wizard .uaix-wizard-draft-preview summary { cursor: pointer; padding: .65rem .85rem; }
.uaix-memory-wizard .uaix-wizard-draft-preview summary span { font-size: .8em; margin-inline-start: .4rem; }
.uaix-memory-wizard .uaix-wizard-draft-body { padding: 0 .85rem .85rem; }
.uaix-memory-wizard .uaix-wizard-draft-actions { display: flex; flex-wrap: wrap; gap: .5rem; }
.uaix-memory-wizard .uaix-wizard-draft-preview button { color: #19354a; background: #fff; border: 1px solid #8ea8bf; border-radius: .3rem; padding: .45rem .7rem; cursor: pointer; }
.uaix-memory-wizard .uaix-wizard-draft-preview button:disabled { opacity: .55; cursor: not-allowed; }
.uaix-memory-wizard .uaix-wizard-draft-preview select { width: 100%; color: #19354a; background: #fff; border: 1px solid #8ea8bf; padding: .45rem; }
.uaix-memory-wizard .uaix-wizard-draft-preview pre { white-space: pre-wrap; overflow-wrap: anywhere; overflow: auto; max-height: 24rem; padding: .7rem; border: 1px solid #b9cbdc; background: #f6f8fa; color: #19354a; font-size: .85rem; }
''')
# refresh loader SRI for changed modules and cache-busting URL.
p=R/'assets/js/ai-memory-wizard.js';s=p.read_text()
for name in ['controller','renderer']:
 b=(R/f'assets/js/memory-wizard/{name}.js').read_bytes();s,n=re.subn(r'"integrity": "sha384-[^\"]+",\s*"url": "/assets/js/memory-wizard/'+name+r'\.js\?v=[^\"]+"','"integrity": "sha384-'+base64.b64encode(hashlib.sha384(b).digest()).decode()+'",\n    "url": "/assets/js/memory-wizard/'+name+'.js?v='+hashlib.sha256(b).hexdigest()[:16]+'"',s);assert n==1
p.write_text(s)
for name in ['.uaix-runtime/config/app.php','agent-discovery.json','.well-known/uaix.json','llms.txt','llms-full.txt','visitor-ai-digest.json','uaix-project-types.html','agent-capability-framework.md','public-answers.json','uaix-release.json']:
 p=R/name
 if p.exists():p.write_text(p.read_text().replace(B,V))
for name in ['assets/asset-manifest.json','assets/js/ai-memory-wizard-modules.json']:
 p=R/name;x=json.loads(p.read_text())
 def update(a):
  if isinstance(a,dict):
   u=a.get('public_url');q=R/u.lstrip('/') if isinstance(u,str) else None
   if q and q.is_file() and 'sha256' in a:
    b=q.read_bytes();a['sha256']=hashlib.sha256(b).hexdigest()
    if 'bytes' in a:a['bytes']=len(b)
    if 'gzip_bytes' in a:a['gzip_bytes']=len(gzip.compress(b,mtime=0))
   for v in a.values():update(v)
  elif isinstance(a,list):
   for v in a:update(v)
 update(x)
 if 'modules' in x:
  for m in x['modules']:
   b=(R/m['asset'].lstrip('/')).read_bytes();m['bytes']=len(b);m['gzip_bytes']=len(gzip.compress(b,mtime=0));m['sha256']=hashlib.sha256(b).hexdigest()
  x['deployment_patch']=V;x['function_hash_scope']='upstream generator snapshot; module-level hashes reflect deployed bytes';x['actual']['loader_raw_bytes']=(R/'assets/js/ai-memory-wizard.js').stat().st_size;x['actual']['physical_module_raw_bytes']=sum(m['bytes'] for m in x['modules']);x['actual']['largest_module_raw_bytes']=max(m['bytes'] for m in x['modules'])
 p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
print(R)
