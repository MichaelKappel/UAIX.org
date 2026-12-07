from pathlib import Path
import json,hashlib,zipfile,shutil,urllib.request,urllib.error,subprocess,re,base64
D=Path('/mnt/data');B='2026.12.06.44';V='2026.12.06.45';R=D/'uaix-draft-preview-release';P=R/'.uai/deployment'/V
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
report='docs/project-types/reports/wizard-draft-preview.html';link=f'[Wizard live draft preview](../{report}#implementation)'
(R/report).write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><title>Wizard live draft preview — private development report</title><body><h1>Wizard live draft preview</h1><h2 id="implementation">Implementation</h2><p>One collapsed preview and download panel outside step-specific form/review panels, available on every Wizard step. The controller uses current normalized state and redacted draft persistence, selected configuration URL, existing generated-file names and existing generated/decorated canonical file functions. Selected templates load via the existing checked bundle request when needed. Configuration JSON can be downloaded before templates are available; individual TXT previews and a draft ZIP use the latest selected templates. Generated path wins over duplicate canonical path. Disabled files are excluded. Secret-like content detected by existing heuristic is withheld; this is not comprehensive secret detection. ZIP is deliberately non-installable: DRAFT-README.txt, draft-configuration.json, numbered draft-templates/*.txt and path index, no live .uai root. No upload, install, project memory authorship, final review bypass, activation, or authority grant. Existing final review and four operations remain unchanged.</p><h2 id="verification">Verification</h2><p>33 checks: 12 actual Apache markup checks across four locales, 21 isolated Chromium control/fixture checks with actual controller, persistence, validation and native ZIP writer. Captured download Blob bytes were verified with Python ZIP CRC and indexed text equality; fixture generators and template-loading state were controlled. Browser navigation to a full staged page was blocked by environment policy before initialization. Thus actual full Wizard generator integration, full-page browser rendering and production download behavior remain unverified. 67 prior roster renderer/model checks also passed. Synthetic example and screenshots are isolated test evidence, not actual complete project output.</p></body></html>\n''')
log=[]
for method in ['GET','HEAD']:
 try: urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18845/'+report,method=method),timeout=8);status=200
 except urllib.error.HTTPError as e:status=e.code
 assert status in (403,404),status;log.append('PASS private report '+method+' '+str(status))
(P/'http-privacy-tests.txt').write_text('\n'.join(log)+'\n');print('\n'.join(log),flush=True)
subprocess.run(['apache2','-f','/tmp/uaix45-http.conf','-k','stop'],check=True)
for p in (R/'.uaix-runtime/var/cache').iterdir():
 if p.name!='.keep':
  if p.is_dir():shutil.rmtree(p)
  else:p.unlink()
(R/'.uaix-runtime/var/cache').chmod(0o755)
for n in ['architecture','constraints','test-plan','index','report-synthesis']:
 p=R/f'.uai/{n}.uai';p.write_text(p.read_text().rstrip()+f'\n\n## Wizard live preview and draft downloads\n\nManual users can inspect current configuration and advisory file templates at any step, download configuration JSON, an individual text preview, or a non-installable indexed draft ZIP. Do not bypass review, generate finished project memory on UAIX, upload private data, or infer authority. Actual project memory remains agent-authored. {link}.\n')
p=R/'.uai/progress.uai';s=p.read_text();a=s.index('## Current priority\n');b=s.index('\n## Current Memory State',a);p.write_text(s[:a]+f'## Current priority\n\nWizard live preview and draft downloads are available throughout all steps; actual project memory remains agent-authored and final review remains separate. {link}. Next: full staged browser acceptance of draft and roster behavior, then independent agent handoff acceptance after public delivery. Full page browser navigation was blocked by the environment; isolated control and ZIP tests passed.\n'+s[b:])
p=R/'.uai/short-term-memory.uai';s=p.read_text().replace('deployment/'+B+'/README-DEPLOYMENT.human','deployment/'+V+'/README-DEPLOYMENT.human');p.write_text(s.rstrip()+f'\n\nCurrent change: Wizard live draft preview and downloads throughout steps. {link}.\n')
p=R/'.uai/next-recursive-prompt.uai';x=json.loads(p.read_text());x['next_loop']['Code/source changes'].insert(0,'Verify the full Wizard in an actual browser: open draft preview at every step, edit project and roster settings, compare preview and exact downloaded draft ZIP contents, handle loading failures, preserve final review and all four operations. Never treat draft as installed or verified memory.');x['provenance']['derived_from'].append(report);j(p,x)
p=R/'.uai/exports/manifest.json';x=json.loads(p.read_text());h={}
for a in x['files']:
 q=R/a['path'];a['bytes']=q.stat().st_size;a['sha256']=sha(q);h[a['path']]=a['sha256']
assert len(h)==43;j(p,x)
for n in ['knowledge-graph.json','manifest-overlay.json','package-model.json']:
 p=R/'.uai/exports'/n;x=json.loads(p.read_text())
 def sync(o):
  if isinstance(o,dict):
   if o.get('path') in h:
    if 'sha256' in o:o['sha256']=h[o['path']]
    if 'bytes' in o:o['bytes']=(R/o['path']).stat().st_size
   for v in o.values():sync(v)
  elif isinstance(o,list):
   for v in o:sync(v)
 sync(x);j(p,x)
assert all(sha(R/n)==v for n,v in h.items())
p=R/'assets/asset-manifest.json';x=json.loads(p.read_text());q=R/'assets/project-types/wizard-draft.css';u='/assets/project-types/wizard-draft.css';x['entries'].append({'source':'native deployment overlay: assets/project-types/wizard-draft.css','category':'native-wizard-draft-style','bytes':q.stat().st_size,'sha256':sha(q),'repository_targets':['public'+u],'public_urls':[u],'outputs':[{'repository_target':'public'+u,'public_url':u,'transformation':'native-overlay','bytes':q.stat().st_size,'sha256':sha(q)}]});x['deployment_patch']=V;j(p,x)
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:
 changed=[];preserved=[]
 for n in z.namelist():
  if n.endswith('/'):continue
  assert (R/n).is_file(),n
  (preserved if (R/n).read_bytes()==z.read(n) else changed).append(n)
 for n in ['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai','assets/js/ai-memory-setup-url-builder.js','assets/project-types/role-work.js','.uaix-runtime/resources/views/tools/setup-builder.php','assets/js/memory-wizard/model.js','assets/js/memory-wizard/package.js','assets/js/ai-memory-wizard-package.js']:assert n in preserved,n
 assert not any(n.startswith(('.uaix-runtime/data/wizard/','.uaix-runtime/data/api/prebuilt/','downloads/','docs/project-types/reports/','.uai/deployment/')) for n in changed),changed
for n in ['uaix45_build.py','uaix45_fix.py','uaix45_browser.py','uaix45_focus.py','uaix45_roster.cjs','uaix45_pack.py']:shutil.copyfile('/tmp/'+n,P/n)
for n,dest in [('uaix45_focus.log','focused-tests.txt'),('uaix45_roster.log','roster-regression.txt'),('uaix45_browser.log','blocked-full-browser.txt')]:shutil.copyfile('/tmp/'+n,P/dest)
assert (P/'focused-tests.txt').read_text().count('PASS ')==33 and (P/'roster-regression.txt').read_text().count('PASS ')==67
loader=(R/'assets/js/ai-memory-wizard.js').read_text()
for name in ['controller','renderer']:
 b=(R/f'assets/js/memory-wizard/{name}.js').read_bytes();assert 'sha384-'+base64.b64encode(hashlib.sha384(b).digest()).decode() in loader;assert name+'.js?v='+hashlib.sha256(b).hexdigest()[:16] in loader
count=0
for e in json.loads((R/'assets/asset-manifest.json').read_text())['entries']:
 for o in e.get('outputs',[]):
  u=o.get('public_url');q=R/u.lstrip('/') if u else None
  if q and q.is_file() and o.get('sha256'):assert sha(q)==o['sha256'],u;count+=1
readme=f'''# UAIX.org root deployment — {V}\n\nWizard: live draft preview and downloads available at every step. Configuration JSON works before template loading; selected draft text and non-installable indexed draft ZIP use existing template generation. Final review remains separate, no upload or automatic project creation, all four setup operations unchanged. Existing plugin v0.1.12 remains unchanged.\n\nVerification: 33 checks (12 actual locale markup, 21 isolated Chromium fixture/control and ZIP byte checks), 67 roster regression checks, 2 private report denials. All 43 typed memory hashes and {count} asset output fingerprints verified. {len(preserved)} prior files byte-identical before manifest rebuild. Full staged browser navigation was blocked by administrator policy before initialization. Isolated browser tests use controlled fixture generators, actual draft controller/persistence/validation/ZIP writer, intercepted download Blob bytes. Full Wizard template generation integration, real downloads, full-page browser rendering and production deployment remain unverified. The new panel is English across four locale routes. Native deployment overlay; upstream generator regeneration remains pending.\n\nDeploy only with authorization. Back up and stage the root, extract all hidden files, preserve live-only SSL, credentials and data, grant only necessary protected cache permissions. Do not publish the deployment ZIP or expose .uai, private reports or runtime.\n\nAfter deployment, open the Wizard preview at step one, change fields and agent types, inspect updated file previews, download configuration and draft ZIP, reopen and verify the indexed texts; repeat at step nine. Simulate unavailable template loading and verify configuration fallback. Confirm final review still validates and does not claim draft readiness.\n'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
j(P/'verification.json',{'focusedAndLocaleChecks':33,'rosterRegression':67,'privacyChecks':2,'typedMemoryHashes':43,'assetFingerprints':count,'priorFilesUnchangedBeforeManifest':len(preserved),'changedPriorFiles':changed,'fullBrowserCompleted':False,'productionDeployed':False,'independentAgentExecuted':False})
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checksums=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checksums):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checksums,{'algorithm':'sha256','entries':entries});entries.append({'path':checksums.relative_to(R).as_posix(),'bytes':checksums.stat().st_size,'sha256':sha(checksums)});entries.sort(key=lambda x:x['path']);x=json.loads(manifest.read_text());x['deploymentVersion']=V;x['deploymentReleaseId']='uaix-'+V+'-root-deployment';x['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';x['upstreamSourceAuthorityNote']='Native overlay adds Wizard live draft previews and downloads; upstream generator metadata retained.';x['payload']={'files':len(entries),'bytes':sum(e['bytes'] for e in entries),'entries':entries};j(manifest,x)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(entries)+1
 for a in entries:assert hashlib.sha256(z.read(a['path'])).hexdigest()==a['sha256'],a['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n');print(out,out.stat().st_size,len(entries)+1,sha(out),len(preserved),count,flush=True)
for n in ['desktop','mobile']:shutil.copyfile(P/f'draft-{n}.png',D/f'UAIX-wizard-draft-{n}-v{V}.png')
