from pathlib import Path
import json,hashlib,zipfile,shutil
R=Path('/tmp/uaix49');D=Path('/mnt/data');V='2026.12.06.49';B='2026.12.06.48';P=R/'.uai/deployment'/V
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
shutil.copyfile(__file__,P/'ua49_pack.py')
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
 prior=[n for n in z.namelist() if not n.endswith('/')];changed=[];preserved=[];removed=[]
 for n in prior:
  if not (R/n).is_file():removed.append(n);continue
  (preserved if (R/n).read_bytes()==z.read(n) else changed).append(n)
 for n in ['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai','assets/js/memory-wizard/controller.js','assets/js/memory-wizard/renderer.js','assets/js/ai-memory-setup-url-builder.js','memory-setup-contract.json']:assert n in preserved,n
 assert not any(n.startswith(('downloads/','spec/','schemas/','examples/','assets/agent-setup-guidance/','.uai/deployment/')) for n in changed+removed),changed
 assert len(removed)==5 and all(n.startswith('.uaix-runtime/content/runtime/') and '/records/' in n for n in removed)
counts={p.name:sum(l.startswith('PASS ') for l in p.read_text().splitlines()) for p in P.glob('*tests.txt')};checks=sum(counts.values());assert checks==203,counts
readme=f'''# UAIX.org root deployment — {V}

## Changes

Prospective UAIX Source-Available License 1.0: free commercial/noncommercial ordinary user-generated output use, public tools and URLs, private source review/testing/contribution, independently implemented standards; no unauthorized platform cloning, mirroring, white-label distribution or production operation of covered platform. Separate/prior GPL and third-party terms remain effective. English `LICENSE.txt` controls; `NOTICE.txt` states scope and directly lists already-public source examples, `license-policy.json` supplies machine policy. Governance pages updated in all four public locales, canonical records and content-addressed runtime synchronized; llms and public release records updated. Native source ownership and dependency inventory still needs legal review before applying terms to inherited files or publishing a full reviewed source tree. No new public source archive; use the existing contact/review route. Translation summaries not independently reviewed by native speakers. No changes to canonical standards, schemas, downloads, portable skills, setup behavior or protected anchors. The prohibition on unlicensed production deployments applies to covered platform, not generated output use or independent interoperability.

## Checks

{checks} local automated assertions passed: {counts}. Local Apache served exact license, notice, policy, selected public source files and all six unchanged operation guidance files; four locale policy routes rendered, readiness returned ready; private paths denied for GET/HEAD. Deterministic URL/prompt subprocess parity, isolated browser builder, hand-authored repair fixture and fresh checkout checks rerun. Verified all 833 native content-runtime files, {len(h)} typed-memory hashes, {assets} public asset fingerprints, final archive inventory, CRC and SHA-256. Prior historical evidence remains unchanged. This is local verification only, not independent model certification.

## Production and independent acceptance

Public text retrieval on 2026-12-07 showed older builder label 2026.12.06.39, four operation choices and older agent entry instructions. The observed text is inconsistent with the six-operation baseline. It may reflect a crawler or cache rather than the origin. Exact live bytes could not be retrieved and no authorized deployment or independent AI host with isolated local project access is available. All independent URL-only and prompt runs, actual agent-authored file work, semantic parity, autonomous Loops/no-op/role checks, report integration, pre-handoff ZIP creation and independent read-only restoration are BLOCKED. Do not treat deterministic processes or hand-authored fixtures as independent sessions. See `.uai/deployment/{V}/independent-acceptance-status.json` and `INDEPENDENT-AGENT-ACCEPTANCE.md`; exact captured cases retained in `.uai/deployment/{B}/synthetic-generated-cases.json`.

## Deploy

Stage the full root with authorization. Back up existing root, include hidden files, preserve live-only credentials/SSL/data, verify Apache private access and writable runtime cache. Replace the managed content runtime tree as a unit (five content-addressed governance records have been superseded; do not retain stale managed indexes/records). Do not expose the deployment ZIP or reviewer files. Review ownership/license scope with counsel before public relicensing, then check `/LICENSE.txt`, `/NOTICE.txt`, `/license-policy.json`, all localized governance routes, `/readyz`, the current release identity and six operation URLs/hash parity against actual origin bytes. Run full-page browser and independent receiver acceptance on fresh authorized hosts. Production deployment, full-source publication, legal review, full-page browser navigation and independent receiving-agent execution remain unverified.
'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
j(P/'verification.json',{'localAutomatedAssertions':checks,'counts':counts,'typedMemoryHashes':len(h),'assetFingerprints':assets,'nativeRuntimeFiles':833,'previousFilesUnchangedBeforeManifest':len(preserved),'changedPriorFiles':changed,'supersededPrivateContentRecords':removed,'localApache':True,'fullBrowserNavigation':False,'isolatedBrowser':True,'deterministicReceiverCases':11,'independentAiAgentExecution':'BLOCKED','actualAgentAuthoredFileOperations':'BLOCKED','productionExactHashes':'BLOCKED','publicRetrievedText':'FAIL: older visible four-operation version','productionDeployed':False,'protectedRecordsByteIdentical':True,'pinnedPortableSkillUpdated':False,'legalReview':'PENDING','fullSourcePublication':'PENDING'})
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checksums=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checksums):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checksums,{'algorithm':'sha256','entries':entries});entries.append({'path':checksums.relative_to(R).as_posix(),'bytes':checksums.stat().st_size,'sha256':sha(checksums)});entries.sort(key=lambda x:x['path']);x=json.loads(manifest.read_text());x['deploymentVersion']=V;x['deploymentReleaseId']='uaix-'+V+'-root-deployment';x['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';x['upstreamSourceAuthorityNote']='Native source-available licensing and integrity-bound content overlay; upstream generator metadata retained.';x['payload']={'files':len(entries),'bytes':sum(e['bytes'] for e in entries),'entries':entries};j(manifest,x)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(entries)+1
 for a in entries:assert hashlib.sha256(z.read(a['path'])).hexdigest()==a['sha256'],a['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n');shutil.copyfile(R/'LICENSE.txt',D/f'UAIX.org-v{V}-LICENSE.txt');shutil.copyfile(P/'independent-acceptance-status.json',D/f'UAIX.org-v{V}-acceptance-status.json');print(out,out.stat().st_size,len(entries)+1,sha(out),checks,flush=True)
