from pathlib import Path
import json,hashlib,base64,re,gzip
R=Path('/mnt/data/uaix-draft-preview-release');V='2026.12.06.45'
p=R/'.uaix-runtime/resources/views/tools/wizard.php';s=p.read_text();a="$agentMarkup = preg_replace('~(<div class=\"uaix-memory-wizard__assistive-row\">)~', $draftPreviewMarkup . '$1', $agentMarkup, 1);";assert a in s
s=s.replace(a,a+'''\n$draftHints = [
 'en-us'=>'The Wizard saves a local browser draft after changes. Preview and download unreviewed drafts at any step; final review is separate. Nothing is uploaded or written to a repository.',
 'fr-fr'=>'Le générateur enregistre un brouillon local après chaque modification. Prévisualisez et téléchargez le brouillon à chaque étape ; la révision finale reste distincte. Aucun envoi ni écriture dans un dépôt.',
 'es-es'=>'El asistente guarda un borrador local después de los cambios. Previsualiza y descarga borradores en cualquier paso; la revisión final es independiente. No se sube ni escribe nada en un repositorio.',
 'zh-cn'=>'向导在修改后保存本地草稿。可在任何步骤预览和下载未审核草稿；最终审核独立进行。不上传内容，也不写入代码仓库。'
];
$agentMarkup = preg_replace('~(<div class="uaix-memory-wizard__draft">\\s*<p class="uaix-memory-wizard__hint">).*?(</p>)~s', '$1'.htmlspecialchars($draftHints[$tag] ?? $draftHints['en-us'], ENT_QUOTES, 'UTF-8').'$2', $agentMarkup, 1);''');p.write_text(s)
# Configuration snapshot includes planned generated paths even if templates have not loaded.
p=R/'assets/js/memory-wizard/controller.js';s=p.read_text().replace('configuration: s.collectDraft(), templates: []','configuration: s.collectDraft(), planned_generated_paths: [], templates: []',1).replace('''    if (!includeTemplates || !ready) return snapshot;
    const overlay = s.buildOverlay(bundle);''','''    // The catalog alone can describe planned generated paths; failure to derive a plan must not block configuration download.
    let overlay = null;
    if (bundle && s.payloadState === "catalog-ready") {
      try {
        overlay = s.buildOverlay(bundle);
        snapshot.planned_generated_paths = s.generatedFileNames(overlay).map(function (path) {
          return s.containsSecretMaterial(path) ? "[redacted path]" : path;
        });
      } catch (_error) { overlay = null; }
    }
    if (!includeTemplates || !ready) return snapshot;
    if (!overlay) throw new Error("Draft overlay unavailable");''',1)
# avoid potentially duplicated redacted path identity; use the stable indexed position only if current path and generation match
s=s.replace('''const current = draftSnapshot(true).templates.find(function (file) { return oldFile && file.path === oldFile.path; });''','''const matches = draftSnapshot(true).templates.filter(function (file) { return oldFile && file.path === oldFile.path; });
        const current = matches.length === 1 ? matches[0] : null;''',1)
# keep state selectors accurate if bundle changes during async zip load: latest fully ready selection only; if new bundle incomplete error and no stale zip.
p.write_text(s)
p=R/'assets/js/ai-memory-wizard.js';s=p.read_text();b=(R/'assets/js/memory-wizard/controller.js').read_bytes();s,n=re.subn(r'"integrity": "sha384-[^\"]+",\s*"url": "/assets/js/memory-wizard/controller\.js\?v=[^\"]+"','"integrity": "sha384-'+base64.b64encode(hashlib.sha384(b).digest()).decode()+'",\n    "url": "/assets/js/memory-wizard/controller.js?v='+hashlib.sha256(b).hexdigest()[:16]+'"',s);assert n==1;p.write_text(s)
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
  x['actual']['loader_raw_bytes']=(R/'assets/js/ai-memory-wizard.js').stat().st_size;x['actual']['physical_module_raw_bytes']=sum(m['bytes'] for m in x['modules']);x['actual']['largest_module_raw_bytes']=max(m['bytes'] for m in x['modules'])
 p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
