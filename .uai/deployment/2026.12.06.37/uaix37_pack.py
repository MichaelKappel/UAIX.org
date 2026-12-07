from pathlib import Path
import json,hashlib,zipfile,shutil
D=Path('/mnt/data'); B='2026.12.06.36'; V='2026.12.06.37'; R=D/'uaix-create-acceptance-release'; P=R/'.uai/deployment'/V
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
cache=R/'.uaix-runtime/var/cache'
for p in cache.iterdir():
 if p.name!='.keep':
  if p.is_dir():shutil.rmtree(p)
  else:p.unlink()
cache.chmod(0o755)
for p in list(R.rglob('__pycache__')):shutil.rmtree(p)
allowed={'.uai/'+n+'.uai' for n in ['progress','short-term-memory','test-plan','index','report-synthesis','next-recursive-prompt']}|{'.uai/exports/'+n for n in ['manifest.json','knowledge-graph.json','manifest-overlay.json','package-model.json']}|{'uaix-release.json','agent-discovery.json','visitor-ai-digest.json','.well-known/uaix.json','.uaix-runtime/config/app.php','llms.txt','llms-full.txt','.uaix-runtime/DEPLOYMENT-MANIFEST.json'}
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:
 changed=[];preserved=[]
 for n in z.namelist():
  if n.endswith('/'):continue
  assert (R/n).is_file(),n
  if (R/n).read_bytes()!=z.read(n):
   assert n in allowed,n;changed.append(n)
  else:preserved.append(n)
assert (P/'create-checker-tests.txt').read_text().strip().endswith('TOTAL 35')
x=json.loads((P/'staged-public-entry.json').read_text());assert x['readyForHostAcceptance'] and len(x['results'])==27
assert len((P/'private-denial.txt').read_text().splitlines())==8 and all(s.endswith(' 403') for s in (P/'private-denial.txt').read_text().splitlines())
assert all(sha(R/a['path'])==a['sha256'] and (R/a['path']).stat().st_size==a['bytes'] for a in json.loads((R/'.uai/exports/manifest.json').read_text())['files'])
readme=f'''# UAIX.org root deployment — {V}

Acceptance-only release. Adds two fictional clean-start Create cases and a private reviewer procedure to complement the existing .34 Update cases. Neither synthetic input includes prebuilt project memory. The receiving agent authors its own project memory. Public setup instructions, canonical profiles, human UI and portable skill v0.1.6 are unchanged. Only release metadata, current internal memory and new private evidence changed. 35 new fixture/evaluator checks (includes one check of the three real software unit test results), 27 staged HTTP delivery checks and 8 GET/HEAD private denials passed (70 checks, no double count of unit tests). 43 typed hashes verified. {len(preserved)} previous files byte-identical before the deployment manifest rebuild. No independent agent execution, production deployment or upstream source change.

Deploy only with authorization. Back up the current root/configuration, stage and extract all hidden files, preserve live-only data, credentials, SSL and minimally writable protected cache. Never serve this root ZIP, private reviewer files, reports or review kit. Verify actual denial and live version. Run from extracted root with authorized network access:

    python .uai/deployment/{V}/verify-public-entry.py

The fixed GET-only gate compares current release resources and both canonical profile JSON objects. Nonzero means not ready. Loopback staging results are not production. External web retrieval on Dec 7 returned older manual setup guidance; direct agent entry and repair text were unavailable to the client. Origin deployment remains unverified.

After public delivery is verified, run the four existing independent cases. New Create reviewer: `.uai/deployment/{V}/CREATE-REVIEWER-GUIDE.md`. Separate input archives `UAIX-synthetic-create-software-v{V}.zip` and `UAIX-synthetic-create-book-v{V}.zip`; reviewer-only manifest has their SHA-256 values. Existing Update reviewer: `.uai/deployment/2026.12.06.34/REVIEWER-GUIDE.md`. Give receiving agents only the applicable isolated project and public URL. Review real source and memory, actual edits, independent cold pickup and healthy repeat Update. No artificial control or local checker establishes host acceptance. Stop on actual delivery/host blockers; do not add speculative features.
'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
shutil.copyfile('/tmp/uaix37_pack.py',P/'uaix37_pack.py')
j(P/'verification.json',{'fixtureAndCheckerChecks':35,'softwareBaselineUnitTests':3,'softwareTestSuiteCountedOnceInFixtureChecks':True,'stagedPublicDelivery':27,'privateDenial':8,'totalChecks':70,'typedMemoryHashes':43,'previousFilesUnchangedBeforeManifest':len(preserved),'previousChangedFilesBeforeManifest':changed,'publicGuidanceChanged':False,'humanUiChanged':False,'canonicalProfileChanged':False,'skillChanged':False,'independentAgentExecuted':False,'productionDeployed':False,'externalRetrieval':'BLOCKED'})
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checks=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checks):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checks,{'algorithm':'sha256','entries':entries});entries.append({'path':checks.relative_to(R).as_posix(),'bytes':checks.stat().st_size,'sha256':sha(checks)});entries.sort(key=lambda x:x['path']);d=json.loads(manifest.read_text());d['deploymentVersion']=V;d['deploymentReleaseId']='uaix-'+V+'-root-deployment';d['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';d['upstreamSourceAuthorityNote']='Native overlay adds private clean-start acceptance procedure and evidence; upstream metadata retained.';d['payload']={'files':len(entries),'bytes':sum(x['bytes'] for x in entries),'entries':entries};j(manifest,d)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(entries)+1
 for x in entries:assert hashlib.sha256(z.read(x['path'])).hexdigest()==x['sha256'],x['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n')
for case in ['create-software','create-book']:
 p=D/f'UAIX-synthetic-{case}-v{V}.zip';assert sha(p)==json.loads((P/'create-fixture-inputs.json').read_text())[case]['archiveSha256'];(D/(p.name+'.sha256')).write_text(sha(p)+'  '+p.name+'\n')
print(out,out.stat().st_size,len(entries)+1,'preserved before manifest',len(preserved),sha(out));print('all links:')
for p in [out,D/(out.name+'.sha256'),D/f'UAIX.org-v{V}-deployment-instructions.md',D/f'UAIX-private-create-reviewer-kit-v{V}.zip',D/f'UAIX-synthetic-create-software-v{V}.zip',D/f'UAIX-synthetic-create-book-v{V}.zip']:assert p.is_file();print(p.name,p.stat().st_size)
