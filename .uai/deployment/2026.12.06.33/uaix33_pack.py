from pathlib import Path
import json,hashlib,zipfile,shutil
D=Path('/mnt/data');R=D/'uaix-repair-evidence-release';B='2026.12.06.32';V='2026.12.06.33';P=R/'.uai/deployment'/V
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
counts={'browser':177,'agentEntry':123,'setupMcp':88,'repairEvidence':32,'privateReportHttp':2};total=sum(counts.values())
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:
 preserved=[];changed=[]
 for n in z.namelist():
  if n.endswith('/'):continue
  p=R/n
  if not p.is_file() or p.read_bytes()!=z.read(n):changed.append(n)
  if n.startswith(('downloads/','docs/project-types/reports/','.uaix-runtime/data/wizard/','.uaix-runtime/data/api/prebuilt/ai-memory-package-wizard.','.uai/deployment/')) or n.lower() in ('.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai','assets/js/advanced-persona-validator.js','.uaix-runtime/data/api/uai-1/advanced-persona-contract.json','assets/css/site.css','assets/project-types/profile.css','assets/project-types/project-types.json','assets/project-types/member-role-seeds.json','assets/project-types/role-guidance-seeds.json','assets/js/ai-memory-setup-url-builder.js','.uaix-runtime/resources/views/tools/setup-builder.php'):
   assert p.read_bytes()==z.read(n),n;preserved.append(n)
assert not any(x.startswith('assets/js/') for x in changed)
# Protected source anchor manifests must remain unchanged, not recalculated to legitimize new bytes.
m=R/'.uai/exports/manifest.json';x=json.loads(m.read_text());hashes={}
for a in x['protected_anchors']:assert sha(R/a['path'])==a['sha256'],a['path']
for a in x['files']:
 p=R/a['path'];a['bytes']=p.stat().st_size;a['sha256']=sha(p);hashes[a['path']]=a['sha256']
assert len(hashes)==43;j(m,x)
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
for n,h in hashes.items():assert sha(R/n)==h
c=json.loads((R/'memory-setup-contract.json').read_text());assert c['agentEntry']['instructionSha256']==sha(R/'agent-setup.txt');assert c['agentEntry']['updateGuidanceSha256']==sha(R/'assets/agent-setup-guidance/update.txt');assert c['agentEntry']['repairVerificationSha256']==sha(R/'assets/agent-setup-guidance/repair-verification.txt')
readme=f'''# UAIX.org complete root deployment — {V}

## Purpose
Strengthen agent-first repair, not redesign the human form or build user packages. The existing browser prompt and setup MCP consume the same Update workflow. The new public GET-only completion guide is /assets/agent-setup-guidance/repair-verification.txt. It requires actual evidence for baseline, current startup/truth, report coverage, Loops/pickup, readback/persistence and completion. Required failure/blocker prevents full repair claims. No mandatory new receipt or hosted private validation. Distinguish same-agent cold read from independent-agent acceptance. Check report revision/content identity rather than name; verify accepted findings in actual owning memory and deep link to source. Respect disabled Loops and no useful next action.

## Actual UAIX memory repair
Refreshed stale short-term handoff, continuation activation rule and current progress priority; compacted 24 superseded/repeated UI sections across six typed owners, net reduction 18,337 bytes before later focused evidence links. Retained earlier release evidence and approved interface requirements. Publication archive is not a full editable source workspace: AGENTS.md, external workspace.uai and historical external source targets are unverified here. Do not invent their contents or infer absence from source. No changes to protected anchors, prior reports, existing canonical Wizard data, browser JS/CSS or form markup.

## Deploy
Back up live root, private data and hosting configuration. Extract complete root ZIP including dot directories in a clean staging root; preserve live-only data and configuration. Keep .htaccess and minimum required PHP write access to .uaix-runtime/var/cache/. Do not serve the ZIP. Clear CDN/page/OPcache/browser caches. Verify actual Create and Update browser controls, copied Update prompt and direct repair guide, GET/HEAD private memory and report denial and no unexpected request-body logging. No production deployment performed.

## Verification
{total} local checks: 177 offline Chromium checks using actual Apache-rendered HTML/assets, 123 direct agent entry HTTP checks (including URL parity cases), 88 setup MCP checks, 32 synthetic fixture-specific acceptance and discovery checks, 2 private report GET/HEAD checks. The oracle uses hand-authored expected and negative candidates, not a receiving AI agent; actual Git commit and fresh clone checked fixture bytes/behavior. 43 typed memory hashes and {len(preserved)} earlier protected/reference/evidence files verified. Full independent-agent repair, actual project-specific semantics, real external source workspace, official protocol certification, production deployment/networking and upstream generator integration remain outstanding. Evidence in .uai/deployment/{V}/ and docs/project-types/reports/memory-repair-evidence.html. Portable skill archives unchanged; can retrieve current public guidance.

## Reproduce
Use local Apache with native PHP and root .htaccess, set UAIX_TEST_BASE to its HTTP address, then run test-agent-entry.py, test-setup-http.py and test-repair-evidence.py from the private deployment evidence. test-builder.py uses offline Chromium with local assets and its recorded local server port (adjust for your local test host). Reset only local test quota between suites if needed. The synthetic-degraded-book.json contains only synthetic inputs for a future isolated independent-agent test. Do not provide the oracle or expected outputs to the receiving agent. Do not apply the synthetic fixture to a real project.
'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
j(P/'verification.json',{**counts,'total':total,'typedMemoryHashes':43,'preservedFiles':len(preserved),'independentAgentExecuted':False,'productionDeployed':False,'sourceGeneratorAvailable':False,'priorModifiedPathsBeforeManifestRefresh':changed})
(P/'private-report-http.txt').write_text('PASS GET /docs/project-types/reports/memory-repair-evidence.html 403\nPASS HEAD /docs/project-types/reports/memory-repair-evidence.html 403\n')
for n in ['uaix33.py','uaix33_finish.py','uaix33_pack.py']:shutil.copyfile('/tmp/'+n,P/n)
for p in R.rglob('__pycache__'):
 if p.is_dir():shutil.rmtree(p)
cache=R/'.uaix-runtime/var/cache'
for p in cache.iterdir():
 if p.name!='.keep' and p.is_file():p.unlink()
(cache/'.keep').touch(exist_ok=True);cache.chmod(0o755)
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checks=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checks):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checks,{'algorithm':'sha256','entries':entries});entries.append({'path':checks.relative_to(R).as_posix(),'bytes':checks.stat().st_size,'sha256':sha(checks)});entries.sort(key=lambda x:x['path']);d=json.loads(manifest.read_text());d['deploymentVersion']=V;d['deploymentReleaseId']='uaix-'+V+'-root-deployment';d['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';d['upstreamSourceAuthorityNote']='Native overlay adds agent repair evidence and refreshes current memory; upstream source metadata retained.';d['payload']={'files':len(entries),'bytes':sum(x['bytes'] for x in entries),'entries':entries};j(manifest,d)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None
 assert len(z.namelist())==len(entries)+1
 for x in entries:assert hashlib.sha256(z.read(x['path'])).hexdigest()==x['sha256'],x['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n');shutil.copyfile(R/'assets/agent-setup-guidance/repair-verification.txt',D/f'UAIX-memory-repair-verification-v{V}.txt')
print('ZIP',out.stat().st_size,len(entries)+1,sha(out),'preserved',len(preserved),'checks',total)
