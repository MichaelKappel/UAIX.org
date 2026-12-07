from pathlib import Path
import json,hashlib,zipfile,shutil
D=Path('/mnt/data');R=D/'uaix-additive-agent-types-release';B='2026.12.06.38';V='2026.12.06.39';P=R/'.uai/deployment'/V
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
 for n in ['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai']:assert n in preserved
 assert not any(n.startswith(('.uaix-runtime/data/wizard/','downloads/','docs/project-types/reports/','.uai/deployment/')) for n in changed),changed
with zipfile.ZipFile(R/'downloads/uaix-memory-setup-skill-v0.1.8.zip') as z:
 pref='uaix-memory-setup/references/public-guidance/';snap=json.loads(z.read(pref+'snapshot.json'));assert len(snap['files'])==20
 for f in snap['files']:assert z.read(pref+f['path'])==(R/f['path']).read_bytes()
assert len([l for l in (P/'setup-http-tests.txt').read_text().splitlines() if l.startswith('PASS ')])==90
assert json.loads((P/'staged-public-entry.json').read_text())['readyForHostAcceptance']
readme=f'''# UAIX.org root deployment — {V}

Owner-directed additive agent type lifecycle. Add exactly one approved type to an existing agent, preserve all other types, no-op if already associated. Multi-Agent required. Each individual work prompt selects exactly one active approved type for that assignment. No setup-time activation, inherited active role, automatic grants or permission union. Existing configuration URL unchanged. Create remains role-neutral. Four operations and approved layout retained. Browser work composer, shared guidance contract, MCP guidance, public work template and portable skill v0.1.8 updated. Public guidance does not perform actual user project work.

Local verification: 90 setup MCP checks, 30 staged public delivery checks, 43 Node guidance/composer assertions (including all 36 role IDs), 43 typed memory hashes, 20 exact skill snapshots. {len(preserved)} prior files unchanged before manifest rebuild. Prior reference packages and protected anchors unchanged. Node assertions assess prompt text, not independent agent behavior. Full browser and actual receiving-agent execution not performed in this release. Production and upstream editable generator unverified; plugin approval pending.

Deploy with authorization only. Back up live root; stage and extract all hidden files, preserve live-only credentials, SSL and data, minimally writable protected cache. Keep this deployment ZIP and .uai/private reports inaccessible. Run python .uai/deployment/{V}/verify-public-entry.py from extracted root to check public delivery. Verify actual independent agents' additive associations, task-specific role resolution, scope and readback. No automatic push, deploy, publish or runtime activation.
'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
j(P/'verification.json',{'setupMcpChecks':90,'stagedDeliveryChecks':30,'nodePromptAssertions':43,'typedMemoryHashes':43,'snapshotFiles':20,'priorFilesUnchangedBeforeManifest':len(preserved),'changedPriorFiles':changed,'productionDeployed':False,'independentAgentExecuted':False,'fullBrowserTested':False})
for f in ['uaix39.py','uaix39_pack.py','uaix39_finalize.py']:shutil.copyfile('/tmp/'+f,P/f)
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checksums=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checksums):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checksums,{'algorithm':'sha256','entries':entries});entries.append({'path':checksums.relative_to(R).as_posix(),'bytes':checksums.stat().st_size,'sha256':sha(checksums)});entries.sort(key=lambda x:x['path']);x=json.loads(manifest.read_text());x['deploymentVersion']=V;x['deploymentReleaseId']='uaix-'+V+'-root-deployment';x['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';x['upstreamSourceAuthorityNote']='Native overlay implements additive agent types and prompt-selected task activation; upstream generator metadata retained.';x['payload']={'files':len(entries),'bytes':sum(e['bytes'] for e in entries),'entries':entries};j(manifest,x)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(entries)+1
 for a in entries:assert hashlib.sha256(z.read(a['path'])).hexdigest()==a['sha256'],a['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n');print(out,out.stat().st_size,len(entries)+1,sha(out),len(preserved))
