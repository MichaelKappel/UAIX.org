from pathlib import Path
import json,hashlib,zipfile,shutil
D=Path('/mnt/data');B='2026.12.06.41';V='2026.12.06.42';R=D/'uaix-session-continuity-release';P=R/'.uai/deployment'/V
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
for p in (R/'.uaix-runtime/var/cache').iterdir():
 if p.name!='.keep':
  if p.is_dir():shutil.rmtree(p)
  else:p.unlink()
(R/'.uaix-runtime/var/cache').chmod(0o755)
for p in list(R.rglob('__pycache__')):shutil.rmtree(p)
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
 for n in ['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai','assets/js/ai-memory-setup-url-builder.js']:assert n in preserved,n
 n='.uaix-runtime/resources/views/tools/setup-builder.php';a=(R/n).read_text();b=z.read(n).decode();addition="\n// Add current execution guidance to the Create prompt, not to the visible form.\n$setupOptions['prompt_builder']['completion'][] = $agentContract['workflows']['create'][count($agentContract['workflows']['create'])-1];";assert a.replace(addition,'')==b
 n='docs/project-types/existing-project-work-prompt.html';a=(R/n).read_text();b=z.read(n).decode();assert a.replace('Deployment '+V,'Deployment 2026.12.06.40').replace('role-work.js?v='+V,'role-work.js?v=2026.12.06.40')==b
 assert not any(n.startswith(('.uaix-runtime/data/wizard/','.uaix-runtime/data/api/prebuilt/','downloads/','docs/project-types/reports/','.uai/deployment/')) for n in changed),changed
counts={'continuity-tests.txt':43,'guidance-tests.txt':54,'task-activation-tests.txt':46,'work-mcp-tests.txt':45,'setup-http-tests.txt':90,'task-http-tests.txt':22}
for n,num in counts.items():assert len([l for l in (P/n).read_text().splitlines() if l.startswith('PASS ')])==num,(n,num)
staged=json.loads((P/'staged-public-entry.json').read_text());assert staged['readyForHostAcceptance'] and len(staged['results'])==32
assert (P/'report-privacy.txt').read_text().splitlines()==['GET 403','HEAD 403']
count=0
for e in json.loads((R/'assets/asset-manifest.json').read_text())['entries']:
 for o in e.get('outputs',[]):
  u=o.get('public_url');q=R/u.lstrip('/') if u else None
  if q and q.is_file() and o.get('sha256'):assert sha(q)==o['sha256'],u;count+=1
readme=f'''# UAIX.org root deployment — {V}

Ordinary work now resolves applicable approved domains from actual artifacts and dependencies, checks task-local roles only where applicable, reconciles current revisions and report owners at the work boundary, respects Loops including truthful stop conditions, and verifies future pickup without inheriting prior authority or active types. Read-only assignments do not authorize writes. Direct guide, MCP work template, browser composer, Create/Update guidance and skill v0.1.11 agree. Four setup operations retained; form markup, controls and styles unchanged. Canonical Wizard payloads and existing resolver unchanged. Corrected stale portable snapshot deployment field. No generated user-project packages.

Local verification: 43 new continuity assertions, 54 guidance/snapshot assertions, 46 work composer checks, 45 work MCP checks, 90 setup MCP checks, 22 route/privacy checks, 32 staged delivery checks, 2 report denial checks = 334. All 43 typed memory hashes and {count} available asset fingerprints verified. {len(preserved)} prior files unchanged before manifest rebuild. Limited overlay path readback recorded; external source workspace, root AGENTS.md and live intake unavailable here. Independent receiving-agent execution, independent pickup, full browser regression, production deployment and upstream generator integration remain unverified. Plugin not approved.

Deploy with authorization only. Back up live root, stage and extract every file including hidden files; preserve live-only credentials/SSL/data, grant only necessary protected cache permissions. Keep deployment archive, .uai, private reports and runtime inaccessible. Run python .uai/deployment/{V}/verify-public-entry.py after deployment. Use private report docs/project-types/reports/session-continuity.html#acceptance for independent task continuity testing. No automatic deployment or commit/push.
'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
j(P/'verification.json',{'localChecks':{**counts,'stagedDelivery':32,'reportDenial':2},'totalLocalChecks':334,'typedMemoryHashes':43,'presentAssetOutputFingerprints':count,'priorFilesUnchangedBeforeManifest':len(preserved),'changedPriorFiles':changed,'productionDeployed':False,'independentAgentExecuted':False,'fullBrowserTested':False,'externalSourceWorkspaceVerified':False})
for n in ['uaix42.py','uaix42_memory.py','uaix42_pack.py']:shutil.copyfile('/tmp/'+n,P/n)
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checksums=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checksums):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checksums,{'algorithm':'sha256','entries':entries});entries.append({'path':checksums.relative_to(R).as_posix(),'bytes':checksums.stat().st_size,'sha256':sha(checksums)});entries.sort(key=lambda x:x['path']);x=json.loads(manifest.read_text());x['deploymentVersion']=V;x['deploymentReleaseId']='uaix-'+V+'-root-deployment';x['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';x['upstreamSourceAuthorityNote']='Native overlay aligns task domain resolution and work-boundary continuity guidance; upstream generator metadata retained.';x['payload']={'files':len(entries),'bytes':sum(e['bytes'] for e in entries),'entries':entries};j(manifest,x)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(entries)+1
 for a in entries:assert hashlib.sha256(z.read(a['path'])).hexdigest()==a['sha256'],a['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n');shutil.copyfile(R/'assets/agent-setup-guidance/individual-work.txt',D/f'UAIX-individual-work-instructions-v{V}.txt');print(out,out.stat().st_size,len(entries)+1,sha(out),len(preserved),count)
