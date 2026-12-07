from pathlib import Path
import json,hashlib,zipfile,shutil,re
D=Path('/mnt/data');R=D/'uaix-profile-delivery-release';B='2026.12.06.35';V='2026.12.06.36';P=R/'.uai/deployment'/V
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
report='docs/project-types/reports/canonical-profile-delivery.html';(R/report).write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><title>Canonical profile delivery acceptance</title><h1>Canonical profile delivery — 2026.12.06.36</h1><h2 id="gap">Demonstrated verification gap</h2><p>The .35 private retrieval gate checked the static public instructions, option vocabulary, skill and builder entry links, but did not check the two Wizard APIs that those instructions require to determine current file requirements. A stale or inaccessible required profile could therefore escape that gate. The .36 gate checks both entire decoded JSON objects against the release source, whose exact raw SHA-256 digests match the existing public setup contract. JSON whitespace and member ordering do not change the decoded-object fingerprint. Duplicate decoded keys, malformed/nonfinite JSON, missing rules, wrong content types and unavailable routes cannot pass. Fixed GET-only URLs, bounded responses, no project data or new public services.</p><h2 id="verification">Actual local verification</h2><p>Both canonical endpoints returned HTTP 200 and JSON equal to their prebuilt native payloads. 26 private checker tests, 27 staged public delivery checks, 123 agent-entry checks, 88 setup MCP checks and 6 private GET/HEAD denial checks passed. This verifies route delivery, not independent model comprehension, full canonical project installation or origin deployment.</p><h2 id="blocker">Current blocker and next action</h2><p>December 7, 2026 external web text retrieval again returned the older manual workflow; direct agent entry, Update and repair-verification text resources were not retrievable with that client. Origin version is not established. No independent receiving-agent host or authorized deployment capability was available. Do not add speculative features or substitute further synthetic reference-candidate checks for independent execution. Deploy only with authorization, run the new pinned retrieval gate, then execute the .34 isolated cases with an independent agent, separate fresh-session pickup and repeat Update.</p>''')
j(P/'public-observation.json',{'date':'2026-12-07','method':'external web text retrieval','builder':'https://uaix.org/en-us/tools/ai-memory-setup-url-builder/','observation':'Older manual workflow; direct agent entry not present in retrieved text.','unretrievable':['https://uaix.org/agent-setup.txt','https://uaix.org/assets/agent-setup-guidance/update.txt','https://uaix.org/assets/agent-setup-guidance/repair-verification.txt'],'originDeploymentVerified':False,'independentAgentExecuted':False,'publicAcceptance':'BLOCKED'})
p=R/'.uai/progress.uai';s=p.read_text();s=re.sub(r'(?s)(## Current priority\n\n).*?(\n\n## Current Memory State)',r'\g<1>'+f'As of {V}, independent acceptance remains blocked by current public retrieval and lack of an independent receiving-agent host. The .36 [delivery gate](deployment/{V}/README-DEPLOYMENT.human) now checks both live canonical profile JSON responses as well as entry links and static resources. Actual staged delivery passed, not production. First verify authorized public deployment, then the [existing independent acceptance kit](deployment/2026.12.06.34/REVIEWER-GUIDE.md). Skill v0.1.6 and approved UI unchanged. Do not invent additional work when the next gate is blocked. [Evidence](../{report}#blocker).'+r'\g<2>',s,count=1);p.write_text(s)
p=R/'.uai/short-term-memory.uai';s=p.read_text().replace(B,V).replace('Skill v0.1.6 brings the exact repair guidance into the portable workflow.','Skill v0.1.6 retains the exact repair guidance. The current retrieval gate also checks both canonical Wizard profile APIs against their release JSON content.');p.write_text(s)
for n in ['test-plan','index','report-synthesis']:
 p=R/f'.uai/{n}.uai';s=p.read_text();s=s.rstrip()+f'\n\n## Canonical profile delivery ({V})\n\nThe current private retrieval gate also verifies the entire decoded client and full Wizard JSON objects against release-pinned canonical sources. It rejects stale, missing, malformed or ambiguous profile data; local delivery does not prove live retrieval or agent execution. [Evidence](../{report}#gap).\n';p.write_text(s)
p=R/'.uai/next-recursive-prompt.uai';x=json.loads(p.read_text());x['next_loop']['Code/source changes'][0]=f'After authorized deployment, run .uai/deployment/{V}/verify-public-entry.py against public origin; reconcile stale delivery with owner/host before independent testing. No automatic production changes.';x['next_loop']['Automated tests/checks'][0]='Require exact static resource hashes, four HTML entry links and both canonical decoded Wizard JSON fingerprints; record actual origin and release. Treat inaccessible or stale content as blocked or failed.';x['provenance']['derived_from']=[n if B not in n else n.replace(B,V) for n in x['provenance']['derived_from']];j(p,x)
# Update typed inventory and derived hashes without rewriting protected anchors.
p=R/'.uai/exports/manifest.json';x=json.loads(p.read_text());hashes={}
for a in x['files']:
 q=R/a['path'];a['bytes']=q.stat().st_size;a['sha256']=sha(q);hashes[a['path']]=a['sha256']
assert len(hashes)==43;j(p,x)
for n in ['knowledge-graph.json','manifest-overlay.json','package-model.json']:
 p=R/'.uai/exports'/n;x=json.loads(p.read_text())
 def sync(o):
  if isinstance(o,dict):
   if o.get('path') in hashes:
    if 'sha256' in o:o['sha256']=hashes[o['path']]
    if 'bytes' in o:o['bytes']=(R/o['path']).stat().st_size
   for a in o.values():sync(a)
  elif isinstance(o,list):
   for a in o:sync(a)
 sync(x);j(p,x)
assert all(sha(R/n)==h for n,h in hashes.items())
for p in list(R.rglob('__pycache__')):shutil.rmtree(p)
cache=R/'.uaix-runtime/var/cache'
for p in cache.iterdir():
 if p.name!='.keep' and p.is_file():p.unlink()
cache.chmod(0o755)
# Record precisely what changed from the verified .35 archive, including tool export files if any drifted.
allowed={'.uai/'+n+'.uai' for n in ['progress','short-term-memory','test-plan','index','report-synthesis','next-recursive-prompt']}|{'.uai/exports/'+n for n in ['manifest.json','knowledge-graph.json','manifest-overlay.json','package-model.json']}|{'uaix-release.json','agent-discovery.json','visitor-ai-digest.json','.well-known/uaix.json','.uaix-runtime/config/app.php','llms.txt','llms-full.txt','.uaix-runtime/DEPLOYMENT-MANIFEST.json'}
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:
 changed=[];preserved=[]
 for n in z.namelist():
  if n.endswith('/'):continue
  if (R/n).read_bytes()!=z.read(n):
   assert n in allowed,n;changed.append(n)
  else:preserved.append(n)
for n,c in [('profile-checker-tests.txt',26),('agent-entry-tests.txt',123),('setup-http-tests.txt',88)]:assert (P/n).read_text().strip().endswith('TOTAL '+str(c))
staged=json.loads((P/'staged-public-entry.json').read_text());assert staged['readyForHostAcceptance'] and len(staged['results'])==27 and not staged['independentAgentExecuted']
assert len((P/'private-denial.txt').read_text().splitlines())==6 and all(s.endswith(' 403') for s in (P/'private-denial.txt').read_text().splitlines())
e=json.loads((P/'public-entry-expected.json').read_text());assert all(sha(R/n.lstrip('/'))==a['sha256'] for n,a in e['static'].items());assert all(sha(R/a['sourceFile'])==a['sourceFileSha256'] for a in e['canonicalJson'].values())
readme=f'''# UAIX.org root deployment — {V}\n\nTargeted acceptance correction: verify the required live Wizard client and full profile JSON objects as well as existing public entry/static resources. Both profile payloads matched their canonical release source over actual staged HTTP. Public guidance, human interface, skill v0.1.6 and existing canonical contracts unchanged. 26 checker tests, 27 staged HTTP checks, 123 agent-entry checks, 88 setup MCP checks and 6 private denial checks (270 total). 43 typed hashes; {len(preserved)} previous files unchanged before rebuilding the deployment manifest. No independent receiving-agent execution or production deployment. External web text retrieval on Dec 7 again returned older instructions and could not fetch the three direct guidance resources; origin deployment remains unverified.\n\nDeploy only with authorization. Backup the current live root/configuration, stage and extract hidden paths, preserve live-only data/credentials, SSL and minimal writable protected cache. Never serve this root ZIP, private reports or review kit. Verify actual private denial and live version.\n\nFrom the extracted root, run with network access:\n\n    python .uai/deployment/{V}/verify-public-entry.py\n\nThis uses fixed GET-only public URLs, no project data, no redirects and normal TLS. Verifies static exact bytes, four HTML entry links and both complete decoded JSON objects (not raw formatting); rejects duplicate keys and missing or stale profiles. Nonzero means not ready. Local staging uses --local-port PORT and cannot establish production.\n\nWhen the public gate passes, execute the existing private reviewer procedure .uai/deployment/2026.12.06.34/REVIEWER-GUIDE.md on an authorized independent receiving-agent host. Supply only the public entry URL and isolated synthetic project, not the evaluator. Record actual edits, semantic review, independent cold pickup, and repeated Update. No speculative feature work or new fixture release is required while host/deployment access is blocked.\n'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
for n in ['uaix36.py','uaix36_pack.py']:shutil.copyfile('/tmp/'+n,P/n)
j(P/'verification.json',{'newCheckerTests':26,'stagedPublicDelivery':27,'agentEntry':123,'setupMcp':88,'privateDenial':6,'total':270,'typedMemoryHashes':43,'previousFilesUnchangedBeforeManifest':len(preserved),'previousChangedFiles':changed,'approvedHumanUiChanged':False,'publicGuidanceChanged':False,'skillChanged':False,'independentAgentExecuted':False,'productionDeployed':False,'externalRetrieval':'BLOCKED'})
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checks=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checks):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checks,{'algorithm':'sha256','entries':entries});entries.append({'path':checks.relative_to(R).as_posix(),'bytes':checks.stat().st_size,'sha256':sha(checks)});entries.sort(key=lambda x:x['path']);d=json.loads(manifest.read_text());d['deploymentVersion']=V;d['deploymentReleaseId']='uaix-'+V+'-root-deployment';d['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';d['upstreamSourceAuthorityNote']='Native overlay extends private retrieval acceptance to canonical profile JSON delivery; upstream metadata retained.';d['payload']={'files':len(entries),'bytes':sum(x['bytes'] for x in entries),'entries':entries};j(manifest,d)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(entries)+1
 for x in entries:assert hashlib.sha256(z.read(x['path'])).hexdigest()==x['sha256'],x['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n');print(out,out.stat().st_size,len(entries)+1,len(preserved),sha(out))
