from pathlib import Path
import json,hashlib,zipfile,shutil
R=Path('/tmp/uaix46');D=Path('/mnt/data');V='2026.12.06.46';B='2026.12.06.45';P=R/'.uai/deployment'/V;P.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
for f in ['uaix46_edit.py','uaix46_guidance.py','uaix46_test.py','uaix46_pack.py','uaix46-tests.txt']:shutil.copyfile('/tmp/'+f,P/f)
p=R/'uaix-release.json';x=json.loads(p.read_text());x.update(deployment_version=V,deployment_archive=f'UAIX.org-v{V}-root-deployment.zip');x['setup_builder_ux']['status']='Single form-generated prompt; defaults immediately available; technical reference links only inside prompts or integration documentation; configuration URL is secondary.';j(p,x)
report=R/'docs/project-types/reports/setup-form-authority.html';report.write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><title>Setup form authority — private development report</title><body><h1>Setup form authority</h1><h2 id="implementation">Implementation</h2><p>The setup builder is the single human prompt generator for Create, Update / Maintenance, Add Agent Type and Add Project Type. Default project discovery is selected; active memory only, Loops on, other behaviors off. Review and copy the generated prompt; no standalone guidance or session handoff links in the form. The configured URL and advanced Wizard link are secondary reference controls, not an alternative prompt. Technical guidance URLs remain stable for generated prompts and existing integrations; discovery and reference wording point humans back to the form. The receiving agent respects selected options and resolves only delegated choices.</p><h2 id="verification">Verification</h2><p>24 focused checks: twelve actual PHP-rendered locale markup checks and twelve isolated Chromium tests using real rendered form markup and actual native scripts, including copy interception. PHP and JavaScript syntax checks passed. Production deployment, full page browser integration, external MCP/skill installation and independent receiving-agent execution are not verified. Existing pinned portable skill snapshots are unchanged; upstream source regeneration and translation review remain pending.</p></body></html>\n''')
link='[Setup form authority](../docs/project-types/reports/setup-form-authority.html#implementation)'
for n in ['architecture','constraints','test-plan','index','report-synthesis']:
 p=R/f'.uai/{n}.uai';p.write_text(p.read_text().rstrip()+f'\n\n## Setup form authority\n\nThe setup form is the single human prompt generator for the four operations. Default discovery, active memory only and Loops on remain visible; other behaviors off. Review or keep selections then copy the complete generated prompt. Do not present direct instruction URLs, standalone generic prompts or unrelated session handoff links as alternatives. Technical guidance remains a stable reference within generated prompts. Configured URL and advanced Wizard are secondary. {link}.\n')
p=R/'.uai/progress.uai';s=p.read_text();a=s.index('## Current priority\n');b=s.index('\n## Current Memory State',a);p.write_text(s[:a]+f'## Current priority\n\nSingle authoritative setup form and immediately available default prompt implemented; competing shortcuts removed. {link}. 24 focused locale markup and isolated browser checks passed. Next: full-page browser and staged delivery acceptance of the four prompt operations, then independent agent verification. Wizard live draft and roster full-page acceptance remain pending.\n'+s[b:])
p=R/'.uai/short-term-memory.uai';s=p.read_text().replace('deployment/'+B+'/README-DEPLOYMENT.human','deployment/'+V+'/README-DEPLOYMENT.human');p.write_text(s.rstrip()+f'\n\nCurrent change: single form-generated setup prompt, default available immediately; no competing prompt entry. {link}.\n')
p=R/'.uai/next-recursive-prompt.uai';x=json.loads(p.read_text());x['next_loop']['Code/source changes'].insert(0,'Verify full-page setup form on all locale routes and production staging, default and modified prompts, all four operations, and correct reference links. No alternate prompt shortcuts. Verify actual receiving-agent behavior and selected configuration preservation.');x['provenance']['derived_from'].append('docs/project-types/reports/setup-form-authority.html');j(p,x)
p=R/'.uai/exports/manifest.json';x=json.loads(p.read_text());h={}
for a in x['files']:
 q=R/a['path'];a['bytes']=q.stat().st_size;a['sha256']=sha(q);h[a['path']]=a['sha256']
j(p,x)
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
p=R/'assets/asset-manifest.json';x=json.loads(p.read_text());count=0
for e in x['entries']:
 for o in e.get('outputs',[]):
  u=o.get('public_url');q=R/u.lstrip('/') if u else None
  if q and q.is_file() and o.get('sha256'):
   if sha(q)!=o['sha256']:
    assert u=='/assets/js/ai-memory-setup-url-builder.js',u
    o.update(bytes=q.stat().st_size,sha256=sha(q),transformation='native form-authority overlay; upstream source provenance unchanged')
   count+=1
x['deployment_patch']=V;j(p,x)
# Keep prior pinned source/skill artifacts and protected anchors byte-identical.
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:
 changed=[];preserved=[]
 for n in z.namelist():
  if n.endswith('/'):continue
  assert (R/n).is_file(),n
  (preserved if (R/n).read_bytes()==z.read(n) else changed).append(n)
 for n in ['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai','assets/js/memory-wizard/controller.js','assets/js/memory-wizard/renderer.js']:assert n in preserved,n
 assert not any(n.startswith(('downloads/','.uaix-runtime/data/wizard/','.uaix-runtime/data/api/prebuilt/','.uai/deployment/')) for n in changed),changed
checks=(P/'uaix46-tests.txt').read_text().count('PASS ');assert checks==24
readme=f'''# UAIX.org root deployment — {V}\n\nThe setup prompt form is the single human-facing generator. Review the visible defaults and choose an operation; copy the complete generated prompt. Default Create is immediately available: agent identifies project, active memory only, Loops on, other behaviors off. Removed direct agent guidance/JSON shortcuts, unrelated handoff links and separate instruction-link copy action. Configuration URL and advanced Wizard are collapsed secondary references, available for Create. Existing guidance endpoints remain stable as technical references. All four operation prompts retain their selected scope and links. Public discovery and technical reference wording point to the form. Existing portable skill archives, canonical starter payloads, Wizard draft implementation and protected anchors are unchanged.\n\nVerification: {checks} focused checks passed (12 PHP-rendered locale markup checks, 12 isolated Chromium checks with real form markup and real scripts including intercepted clipboard), PHP/JS syntax checks, {len(h)} typed memory hashes and {count} asset output fingerprints. {len(preserved)} prior files byte-identical before deployment manifest rebuild. No full-page browser navigation, live production deployment, independent receiving-agent execution, MCP installation, or native-speaker review was performed. Pinned portable skill snapshots remain older; upstream generator regeneration remains pending.\n\nDeploy only with authorization. Back up and stage the full root, extract hidden files, preserve live-only SSL/credentials/data and private access denials; grant only necessary cache permissions. Do not publish the ZIP. Test default prompt copy, each option change, Loops off, all four operations, locale routes, advanced Wizard navigation and actual receiving-agent adherence to selections.\n'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
j(P/'verification.json',{'focusedChecks':checks,'localeMarkupChecks':12,'isolatedBrowserChecks':12,'typedMemoryHashes':len(h),'assetFingerprints':count,'priorFilesUnchangedBeforeManifest':len(preserved),'changedPriorFiles':changed,'fullBrowserCompleted':False,'productionDeployed':False,'independentAgentExecuted':False,'pinnedPortableSkillUpdated':False})
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checksums=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checksums):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checksums,{'algorithm':'sha256','entries':entries});entries.append({'path':checksums.relative_to(R).as_posix(),'bytes':checksums.stat().st_size,'sha256':sha(checksums)});entries.sort(key=lambda x:x['path']);x=json.loads(manifest.read_text());x['deploymentVersion']=V;x['deploymentReleaseId']='uaix-'+V+'-root-deployment';x['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';x['upstreamSourceAuthorityNote']='Native overlay makes the setup form the single human prompt generator; upstream generator metadata retained.';x['payload']={'files':len(entries),'bytes':sum(e['bytes'] for e in entries),'entries':entries};j(manifest,x)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(entries)+1
 for a in entries:assert hashlib.sha256(z.read(a['path'])).hexdigest()==a['sha256'],a['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n');print(out,out.stat().st_size,len(entries)+1,sha(out),len(preserved),count,flush=True)
