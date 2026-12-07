from pathlib import Path
import json,hashlib,zipfile,shutil
R=Path('/tmp/ua47');D=Path('/mnt/data');V='2026.12.06.47';B='2026.12.06.46';P=R/'.uai/deployment'/V;P.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
for f in ['uaix47_edit.py','uaix47_test.py','uaix47_pack.py','uaix47-tests.txt']:shutil.copyfile('/tmp/'+f,P/f)
# Refresh active memory exports and fingerprints, including explicitly authorized Totem addition.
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
    o.update(bytes=q.stat().st_size,sha256=sha(q),transformation='native URL-only and six-operation builder overlay; upstream source provenance unchanged')
   count+=1
x['deployment_patch']=V;j(p,x)
contract=json.loads((R/'memory-setup-contract.json').read_text());entry=contract['agentEntry'];assert len(contract['operations'])==6
for op in contract['operations']:
 q=R/op['guidanceUrl'].replace('https://uaix.org/','');assert sha(q)==entry['operationGuidanceSha256'][op['id']],op['id']
assert sha(R/'agent-setup.txt')==entry['instructionSha256']
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:
 changed=[];preserved=[]
 for n in z.namelist():
  if n.endswith('/'):continue
  assert (R/n).is_file(),n
  (preserved if (R/n).read_bytes()==z.read(n) else changed).append(n)
 for n in ['.uai/taboo.uai','.uai/talisman.uai','assets/js/memory-wizard/controller.js','assets/js/memory-wizard/renderer.js']:assert n in preserved,n
 old=z.read('.uai/totem.uai').decode();new=(R/'.uai/totem.uai').read_text();start=new.index('- The homepage promise is a protected product requirement:');end=new.index('- File Handoff is reviewed chat pickup',start);assert new[:start]+new[end:]==old
 assert not any(n.startswith(('downloads/','.uaix-runtime/data/wizard/','.uaix-runtime/data/api/prebuilt/','.uai/deployment/')) for n in changed),changed
checks=(P/'uaix47-tests.txt').read_text().count('PASS ');assert checks==54
readme=f'''# UAIX.org root deployment — {V}

User-authorized correction: the single setup URL builder supports six operations. Each displays an independent, copyable configured URL and optional full prompt with the same URL and operation instructions. URL alone is a supported entry: Create retains the canonical configured Wizard URL, with a server-rendered public selection digest; existing operations use stable operation guidance URLs, including public role/project IDs for extension when selected. Private names, notes and custom descriptions stay in the optional prompt or local conversation, never the URL. Loops remains on by default for Create; existing-project and handoff operations preserve recovered settings. Restore from Handoff reuses read-only open-project guidance; Reinforce and Clean for Pre-Handoff reuses finish/verify guidance (verified private ZIP returned by default when closing work on an attached ZIP; live folder ZIP only on request). The old handoff page is now navigation to the same builder. Added the explicit owner-approved URL-only and six-intent requirements to .uai/totem.uai; all preceding Totem bytes and Taboo/Talisman are preserved. Public discovery, agent guidance and memory exports synchronized. No UAIX project ZIP required for agent setup.

Verification: {checks} focused checks passed: PHP-rendered markup in four locales, server-rendered URL selection without JS, isolated Chromium form tests using real markup and scripts with clipboard interception, local HTTP guidance retrieval, and direct PHP setup-facade checks for both handoff workflows and canonical resolver. PHP/JS syntax checks passed, {len(h)} typed memory hashes and {count} asset output fingerprints refreshed/verified. {len(preserved)} prior files byte-identical before deployment manifest rebuild. Full browser navigation was blocked by the local environment (ERR_BLOCKED_BY_ADMINISTRATOR), so isolated browser tests are not full-page acceptance. No production deployment, independent receiving-agent execution, external MCP installation, native-speaker review, or regeneration of pinned portable skill archives/upstream Wizard source was performed. Local HTTP static-serving shim is not Apache production verification.

Deploy only with authorization. Back up and stage the full root, extract hidden files, preserve live-only SSL/credentials/data and private access denials; grant only necessary cache permissions. Do not publish the ZIP. Verify full browser navigation for four locale routes, both copy controls on all six intents, default and modified URLs, handoff deep links, actual fresh-agent URL-only execution and parity with optional full prompt, private text not transmitted, protected anchors, and current public discovery. Check old handoff bookmarks. Regenerate upstream and pinned distributions separately.
'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
j(P/'verification.json',{'focusedChecks':checks,'typedMemoryHashes':len(h),'assetFingerprints':count,'priorFilesUnchangedBeforeManifest':len(preserved),'changedPriorFiles':changed,'fullBrowserCompleted':False,'isolatedBrowserCompleted':True,'productionDeployed':False,'independentAgentExecuted':False,'pinnedPortableSkillUpdated':False,'totemChange':'explicit owner authorization; two new requirements; previous content retained','handoffGuidanceUnchanged':True})
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checksums=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checksums):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checksums,{'algorithm':'sha256','entries':entries});entries.append({'path':checksums.relative_to(R).as_posix(),'bytes':checksums.stat().st_size,'sha256':sha(checksums)});entries.sort(key=lambda x:x['path']);x=json.loads(manifest.read_text());x['deploymentVersion']=V;x['deploymentReleaseId']='uaix-'+V+'-root-deployment';x['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';x['upstreamSourceAuthorityNote']='Native overlay restores the first-class URL-only option and unifies six operations; upstream generator metadata retained.';x['payload']={'files':len(entries),'bytes':sum(e['bytes'] for e in entries),'entries':entries};j(manifest,x)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(entries)+1
 for a in entries:assert hashlib.sha256(z.read(a['path'])).hexdigest()==a['sha256'],a['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n');print(out,out.stat().st_size,len(entries)+1,sha(out),len(preserved),count,flush=True)
