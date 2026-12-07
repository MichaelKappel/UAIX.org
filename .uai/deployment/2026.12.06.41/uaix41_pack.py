from pathlib import Path
import json,hashlib,zipfile,shutil
D=Path('/mnt/data');B='2026.12.06.40';V='2026.12.06.41';R=D/'uaix-project-extension-release';P=R/'.uai/deployment'/V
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
 for n in ['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai','.uaix-runtime/resources/views/tools/setup-builder.php','assets/js/ai-memory-setup-url-builder.js']:assert n in preserved
 assert not any(n.startswith(('.uaix-runtime/data/wizard/','.uaix-runtime/data/api/prebuilt/','downloads/','docs/project-types/reports/','.uai/deployment/')) for n in changed),changed
for n,num in [('setup-http-tests.txt',90),('extension-tests.txt',1810),('guidance-tests.txt',42)]:assert len([l for l in (P/n).read_text().splitlines() if l.startswith('PASS ')])==num
staged=json.loads((P/'staged-public-entry.json').read_text());assert staged['readyForHostAcceptance'] and len(staged['results'])==31
assert (P/'report-privacy.txt').read_text().splitlines()==['GET 403','HEAD 403']
count=0
for e in json.loads((R/'assets/asset-manifest.json').read_text())['entries']:
 for o in e.get('outputs',[]):
  u=o.get('public_url');q=R/u.lstrip('/') if u else None
  if q and q.is_file() and o.get('sha256'):assert sha(q)==o['sha256'];count+=1
readme=f'''# UAIX.org root deployment — {V}

Add Project Type guidance now requires complete recovered configuration comparison and one additive domain, preserving the primary, all previous types, storage, five booleans and locale; code scope changes require evidence and authorization. The stateless resolver is not a delta API. Repeated healthy Add preserves exact URL and files. Custom ID appears once; local custom scopes stay private. Shared direct text, JSON, Builder prompts, MCP and portable skill v0.1.10 are aligned. Corrected stale discovery metadata and role-recovery policy links. No form markup, JS, canonical Wizard payload or public resolver algorithm changed. No project packages generated.

Local verification: 1,810 native resolver checks (1,806 distinct ordered pairs and four additional checks), 90 MCP checks, 42 guidance and snapshot checks, 31 staged delivery checks, 2 private report denial checks = 1,975. All 43 typed memory hashes and {count} available asset fingerprints verified. {len(preserved)} prior files unchanged before manifest rebuild. Independent agent semantic execution, full browser regression, production delivery and upstream generator integration remain unverified. Plugin not approved.

Deploy with authorization only. Back up live root, stage and extract every file including hidden files; preserve live-only credentials/SSL/data, grant only necessary protected cache permissions. Keep root deployment archive, .uai, private reports and runtime inaccessible. Run python .uai/deployment/{V}/verify-public-entry.py after deployment. Use the private report docs/project-types/reports/additive-project-type-extension.html#acceptance for independent extension tests. No automatic deployment or commit/push.
'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
j(P/'verification.json',{'nativeResolverChecks':1810,'setupMcpChecks':90,'guidanceChecks':42,'stagedDeliveryChecks':31,'reportDenialChecks':2,'totalLocalChecks':1975,'typedMemoryHashes':43,'presentAssetOutputFingerprints':count,'priorFilesUnchangedBeforeManifest':len(preserved),'changedPriorFiles':changed,'productionDeployed':False,'independentAgentExecuted':False,'fullBrowserTested':False})
for n in ['uaix41.py','uaix41_finalize.py','uaix41_pack.py']:shutil.copyfile('/tmp/'+n,P/n)
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checksums=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checksums):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checksums,{'algorithm':'sha256','entries':entries});entries.append({'path':checksums.relative_to(R).as_posix(),'bytes':checksums.stat().st_size,'sha256':sha(checksums)});entries.sort(key=lambda x:x['path']);x=json.loads(manifest.read_text());x['deploymentVersion']=V;x['deploymentReleaseId']='uaix-'+V+'-root-deployment';x['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';x['upstreamSourceAuthorityNote']='Native overlay updates additive domain-extension guidance and discovery parity; upstream generator metadata retained.';x['payload']={'files':len(entries),'bytes':sum(e['bytes'] for e in entries),'entries':entries};j(manifest,x)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(entries)+1
 for a in entries:assert hashlib.sha256(z.read(a['path'])).hexdigest()==a['sha256'],a['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n');shutil.copyfile(R/'assets/agent-setup-guidance/add-project-type.txt',D/f'UAIX-add-project-type-instructions-v{V}.txt');print(out,out.stat().st_size,len(entries)+1,sha(out),len(preserved),count)
