from pathlib import Path
import json,hashlib,zipfile,shutil
R=Path('/tmp/ua48');D=Path('/mnt/data');V='2026.12.06.48';B='2026.12.06.47';P=R/'.uai/deployment'/V
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
shutil.copyfile(__file__,P/'ua48_pack.py')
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
x=json.loads((R/'assets/asset-manifest.json').read_text());assets=0
for en in x['entries']:
 for o in en.get('outputs',[]):
  u=o.get('public_url');q=R/u.lstrip('/') if u else None
  if q and q.is_file() and o.get('sha256'):assert sha(q)==o['sha256'],u;assets+=1
c=json.loads((R/'memory-setup-contract.json').read_text());e=c['agentEntry'];assert len(c['operations'])==6
for op in c['operations']:assert sha(R/op['guidanceUrl'].removeprefix('https://uaix.org/'))==e['operationGuidanceSha256'][op['id']]
for p in json.loads((R/'session-handoff-prompts.json').read_text())['prompts']:assert sha(R/p['guidanceUrl'].removeprefix('https://uaix.org/'))==p['sha256']
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:
 prior=[n for n in z.namelist() if not n.endswith('/')];changed=[];preserved=[]
 for n in prior:
  assert (R/n).is_file(),n
  (preserved if (R/n).read_bytes()==z.read(n) else changed).append(n)
 for n in ['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai','assets/js/memory-wizard/controller.js','assets/js/memory-wizard/renderer.js']:assert n in preserved,n
 assert not any(n.startswith(('downloads/','.uaix-runtime/data/wizard/','.uaix-runtime/data/api/prebuilt/','.uai/deployment/')) for n in changed),changed
counts={p.name:sum(l.startswith('PASS ') for l in p.read_text().splitlines()) for p in P.glob('*tests.txt')};checks=sum(counts.values());assert checks==174,counts
readme=f'''# UAIX.org root deployment — {V}

## Scope

URL-only entry audit of the six operations. Keep the visible independently copyable URL and optional full prompt. Create now has a server-rendered visible selection digest and identical machine-readable JSON; invalid or ambiguous public query values are flagged. The explicit custom-agent-type sentinel `role=__custom__` preserves the user's public choice without revealing its private definition. Existing operations retain their direct guidance URLs, recover existing configuration and preserve protected records. All six guidance documents explicitly support URL-only use. Public integration documentation, llms discovery and mirrored entry hashes are synchronized. Totem, Taboo and Talisman are byte-identical to {B}. No change to pinned canonical bundles, portable skill archives or upstream Wizard generator.

## Verification

{checks} passed local automated assertions: {counts}. They cover actual rendered builder markup and scripts in isolated Chromium; separate deterministic receiving subprocesses comparing URL-only with the optional full prompt (11 captured cases); no-JavaScript selection and public guidance retrieval through local Apache; direct PHP setup facade; actual `.htaccess` access denial for private paths via GET/HEAD; fixture-specific repair checks, real local candidate-file writes, Git cold checkout, protected bytes, report-owner/source links, Loops on/off and negative cases. These fixture states were hand-authored/test-generated, not actual independent AI-agent work. Verified {len(h)} memory-export hashes, {assets} asset fingerprints, guidance hashes and the final archive inventory/CRC/SHA-256. Full Chromium page navigation remains blocked by browser environment policy (ERR_BLOCKED_BY_ADMINISTRATOR). No production deployment or independent AI-model receiving session occurred. Actual autonomous file creation/extension/maintenance, semantic parity, independent handoff ZIP creation/restoration, external providers, production TLS/cache/privacy and native-speaker review remain unverified. Local Apache was configured with the deployment's real `.htaccess`; not a production server result.

## Deployment and independent acceptance

Stage the full root only with authorization. Back up existing root; include hidden files; preserve live-only credentials/SSL/data and private access controls. Do not publish the deployment ZIP. Verify actual served release, all six configured URLs and optional prompts, privacy, public content hashes and browser copy actions. Use `.uai/deployment/{V}/INDEPENDENT-AGENT-ACCEPTANCE.md` and the captured synthetic URL/prompt inputs for fresh independent agent runs. Do not expose reviewer-only files. This release is locally verified, not independently agent-certified.
'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
j(P/'verification.json',{'localAutomatedAssertions':checks,'counts':counts,'typedMemoryHashes':len(h),'assetFingerprints':assets,'previousFilesUnchangedBeforeManifest':len(preserved),'changedPriorFiles':changed,'localApache':True,'fullBrowserNavigation':False,'isolatedBrowser':True,'deterministicReceiverCases':11,'independentAiAgentExecution':'BLOCKED','actualAgentAuthoredFileOperations':'NOT VERIFIED','productionDeployed':False,'protectedRecordsByteIdentical':True,'pinnedPortableSkillUpdated':False})
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checksums=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checksums):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checksums,{'algorithm':'sha256','entries':entries});entries.append({'path':checksums.relative_to(R).as_posix(),'bytes':checksums.stat().st_size,'sha256':sha(checksums)});entries.sort(key=lambda x:x['path']);x=json.loads(manifest.read_text());x['deploymentVersion']=V;x['deploymentReleaseId']='uaix-'+V+'-root-deployment';x['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';x['upstreamSourceAuthorityNote']='Native URL-only parity overlay; upstream generator metadata retained.';x['payload']={'files':len(entries),'bytes':sum(e['bytes'] for e in entries),'entries':entries};j(manifest,x)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(entries)+1
 for a in entries:assert hashlib.sha256(z.read(a['path'])).hexdigest()==a['sha256'],a['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n');print(out,out.stat().st_size,len(entries)+1,sha(out),checks,flush=True)
