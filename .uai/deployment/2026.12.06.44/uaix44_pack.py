from pathlib import Path
import json,hashlib,zipfile,shutil,urllib.request,urllib.error,subprocess,re,base64
from bs4 import BeautifulSoup
D=Path('/mnt/data');B='2026.12.06.43';V='2026.12.06.44';R=D/'uaix-roster-types-release';P=R/'.uai/deployment'/V
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
report='docs/project-types/reports/wizard-agent-type-dropdown.html';link=f'[Wizard Agent Type dropdown](../{report}#finding)'
(R/report).write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><title>Wizard agent type dropdown — private development report</title><body><h1>Wizard agent type dropdown</h1><h2 id="finding">Implementation</h2><p>Advanced workload roster uses one project-filtered advisory Agent type dropdown per row, based on the same existing role-options and role-guidance-seeds catalogs. Other reveals local custom name. Existing selected types and custom text survive domain changes; empty/untouched templates are populated or replaced from selected responsibilities, intended work, reading order (where present) and verification/limits. Reviewed custom instructions require explicit replacement. New rows start without assumed types. No credentials, scopes, grants, assignments, active role, enrollment, project-type expansion or runtime changes. The saved role and responsibilities use the existing normalized model; review invalidates and draft save is scheduled. This does not change the existing advanced workload roster into an ordinary multi-agent requirement, or replace the additive Add Agent Type operation.</p><h2 id="verification">Verification</h2><p>67 focused actual renderer/model assertions with a Node DOM test double, not a browser. All 43 project mappings checked. PHP and JS syntax checks, locale-rendered catalog and archive integrity checks. Full Wizard browser initialization timed out before dropdown interaction; full layout and end-to-end browser export remain unverified. No production deployment.</p></body></html>\n''')
log=[]
for loc in ['en-us','es-es','fr-fr','zh-cn']:
 with urllib.request.urlopen('http://127.0.0.1:18844/'+loc+'/tools/ai-memory-package-wizard/',timeout=12) as r:
  soup=BeautifulSoup(r.read(),'html.parser');x=json.loads(soup.select_one('[data-wizard-agent-types]').text);assert x['role-options']==json.loads((R/'assets/project-types/role-options.json').read_text());assert x['role-guidance-seeds']==json.loads((R/'assets/project-types/role-guidance-seeds.json').read_text());log.append('PASS '+loc+' HTTP embedded catalog exact')
for method in ['GET','HEAD']:
 try: urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18844/'+report,method=method),timeout=8);status=200
 except urllib.error.HTTPError as e:status=e.code
 assert status in (403,404),status;log.append('PASS private report '+method+' '+str(status))
(P/'http-tests.txt').write_text('\n'.join(log)+'\n');print('\n'.join(log),flush=True)
subprocess.run(['apache2','-f','/tmp/uaix44-http.conf','-k','stop'],check=True)
for p in (R/'.uaix-runtime/var/cache').iterdir():
 if p.name!='.keep':
  if p.is_dir():shutil.rmtree(p)
  else:p.unlink()
(R/'.uaix-runtime/var/cache').chmod(0o755)
for n in ['architecture','constraints','test-plan','index','report-synthesis']:
 p=R/f'.uai/{n}.uai';p.write_text(p.read_text().rstrip()+f'\n\n## Advanced Wizard agent type selection\n\nThe advanced roster uses project-aware advisory type options and templates, with Other for custom roles. Preserve existing custom responsibilities unless explicitly replaced; do not infer authority, install an agent type, or activate a task. Keep ordinary setup role-neutral and the additive type lifecycle separate. {link}.\n')
p=R/'.uai/progress.uai';s=p.read_text();a=s.index('## Current priority\n');b=s.index('\n## Current Memory State',a);p.write_text(s[:a]+f'## Current priority\n\nAdvanced Wizard Agent Type dropdown uses existing shared catalog, safe template selection and custom Other. {link}. Next: actual browser acceptance of the advanced roster and prior independent session handoff acceptance after public delivery. Full Wizard browser initialization timed out in this environment.\n'+s[b:])
p=R/'.uai/short-term-memory.uai';s=p.read_text().replace('deployment/'+B+'/README-DEPLOYMENT.human','deployment/'+V+'/README-DEPLOYMENT.human');p.write_text(s.rstrip()+f'\n\nCurrent change: advanced Wizard roster role dropdown and advisory templates. {link}.\n')
p=R/'.uai/next-recursive-prompt.uai';x=json.loads(p.read_text());x['next_loop']['Code/source changes'].insert(0,'Verify advanced Wizard roster dropdown in actual browser, including project-filtered types, custom preservation, selected templates and review/export behavior. Preserve existing authority and separate Add Agent Type lifecycle.');x['provenance']['derived_from'].append(report);j(p,x)
p=R/'uaix-release.json';p.write_text(p.read_text().replace(B,V))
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
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:
 changed=[];preserved=[]
 for n in z.namelist():
  if n.endswith('/'):continue
  assert (R/n).is_file(),n
  (preserved if (R/n).read_bytes()==z.read(n) else changed).append(n)
 for n in ['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai','assets/js/ai-memory-setup-url-builder.js','assets/project-types/role-work.js','.uaix-runtime/resources/views/tools/setup-builder.php']:assert n in preserved,n
 assert not any(n.startswith(('.uaix-runtime/data/wizard/','.uaix-runtime/data/api/prebuilt/','downloads/','docs/project-types/reports/','.uai/deployment/')) for n in changed),changed
for n in ['uaix44.py','uaix44_fix.py','uaix44_focus.cjs','uaix44_test.py','uaix44_pack.py']:shutil.copyfile('/tmp/'+n,P/n)
shutil.copyfile('/tmp/uaix44_focus.log',P/'focused-tests.txt');shutil.copyfile('/tmp/uaix44_test.log',P/'incomplete-browser-test.txt');assert (P/'focused-tests.txt').read_text().count('PASS ')==67
loader=(R/'assets/js/ai-memory-wizard.js').read_text()
for name in ['model','renderer']:
 b=(R/f'assets/js/memory-wizard/{name}.js').read_bytes();assert 'sha384-'+base64.b64encode(hashlib.sha384(b).digest()).decode() in loader;assert name+'.js?v='+hashlib.sha256(b).hexdigest()[:16] in loader
count=0
for e in json.loads((R/'assets/asset-manifest.json').read_text())['entries']:
 for o in e.get('outputs',[]):
  u=o.get('public_url');q=R/u.lstrip('/') if u else None
  if q and q.is_file() and o.get('sha256'):assert sha(q)==o['sha256'],u;count+=1
readme=f'''# UAIX.org root deployment — {V}\n\nAdvanced Multi-Agent Wizard roster: project-aware Agent Type dropdown with Other; selected templates populate responsibilities, intended work, applicable read order and verification/limits. Existing custom text and role are preserved on scope changes; explicit template replacement available. No automatic grants, association, activation, or changes to the four memory operations. Existing plugin v0.1.12 remains unchanged.\n\nVerification: 67 focused renderer/model assertions with a Node DOM test double, 4 locale catalog HTTP checks, 2 private report denials. All 43 typed memory hashes and {count} asset output fingerprints verified. {len(preserved)} prior files byte-identical before manifest rebuild. Full Wizard browser initialization timed out before interaction; end-to-end browser and production deployment remain unverified. This is a native overlay; upstream source generator regeneration remains pending.\n\nDeploy only with authorization. Back up and stage the root, extract all hidden files, preserve live-only SSL, credentials and data, grant only necessary protected cache permissions. Do not publish the deployment ZIP or expose .uai, private reports or runtime.\n\nAfter deployment, select an advanced workload in the Wizard, select a project type, test Agent Type and Other, edit responsibilities, change project scope, verify preserved values, and review resulting roster export. Verify ordinary setup remains role-neutral.\n'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
j(P/'verification.json',{'focusedNodeAssertions':67,'httpChecks':6,'typedMemoryHashes':43,'assetFingerprints':count,'priorFilesUnchangedBeforeManifest':len(preserved),'changedPriorFiles':changed,'fullBrowserCompleted':False,'productionDeployed':False,'independentAgentExecuted':False})
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checksums=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checksums):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checksums,{'algorithm':'sha256','entries':entries});entries.append({'path':checksums.relative_to(R).as_posix(),'bytes':checksums.stat().st_size,'sha256':sha(checksums)});entries.sort(key=lambda x:x['path']);x=json.loads(manifest.read_text());x['deploymentVersion']=V;x['deploymentReleaseId']='uaix-'+V+'-root-deployment';x['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';x['upstreamSourceAuthorityNote']='Native overlay adds advanced roster Agent Type dropdown; upstream generator metadata retained.';x['payload']={'files':len(entries),'bytes':sum(e['bytes'] for e in entries),'entries':entries};j(manifest,x)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(entries)+1
 for a in entries:assert hashlib.sha256(z.read(a['path'])).hexdigest()==a['sha256'],a['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n');print(out,out.stat().st_size,len(entries)+1,sha(out),len(preserved),count,flush=True)
