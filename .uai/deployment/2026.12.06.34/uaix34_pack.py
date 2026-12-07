from pathlib import Path
import json,hashlib,zipfile,shutil,re
D=Path('/mnt/data');B='2026.12.06.33';V='2026.12.06.34';R=D/'uaix-receiving-agent-acceptance-release';P=R/'.uai/deployment'/V
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
# No change to public workflow, form, contracts or agent guides; release metadata only.
for rel in ['uaix-release.json','agent-discovery.json','visitor-ai-digest.json','.uaix-runtime/config/app.php','.uaix-runtime/resources/views/tools/wizard.php','llms.txt','llms-full.txt']:
 p=R/rel;p.write_text(p.read_text().replace(B,V))
report=R/'docs/project-types/reports/receiving-agent-acceptance.html';report.write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><title>Receiving agent acceptance</title><h1>Receiving-agent acceptance — 2026.12.06.34</h1><h2 id="fixture">Synthetic test inputs</h2><p>Two isolated fictional book-project variants, with Loops explicitly on and off. Actual manuscript text, proof register, owner decisions, retained report HTML, stale memory, wrong report identity and startup references. No evaluator or answer key is distributed to the agent. These are degraded test inputs, not installation packages.</p><h2 id="review">Acceptance protocol</h2><p>Private reviewer guide, baseline file deck and offline fixture-specific evidence checker. Automated signals do not establish semantic correctness, canonical completeness or actual host execution. Independent semantic review, cold session and repeat Update required. No private project data, external transfer or automatic project writes.</p><h2 id="results">Actual results</h2><p>27 local checker tests passed, including negative mutations and fresh Git clones of hand-authored reference candidates. No independent receiving agent was run. Public workflow and approved interface unchanged. Production deployment and independent host acceptance remain outstanding.</p></html>\n''')
for n,frag,msg in [('test-plan','review','Use the isolated Loops-on/off acceptance kit, keep reviewer-only evidence separate, and require actual host execution, fresh session and healthy repeat Update.'),('progress','results','The receiving-agent acceptance kit is ready; 27 local checker tests passed, not agent execution. Next run it on an authorized independent host, then a fresh session and healthy repeat Update.'),('index','fixture','Private receiving-agent acceptance kit: separate fictional test inputs and evaluator.'),('report-synthesis','review','No new product claims from synthetic checker results; adjudicate real receiving-agent execution with actual evidence.')]:
 p=R/f'.uai/{n}.uai';s=p.read_text();p.write_text(s.rstrip()+f'\n\n## Receiving-agent acceptance kit ({V})\n\n{msg} [Private evidence](../docs/project-types/reports/receiving-agent-acceptance.html#{frag}).\n')
p=R/'.uai/short-term-memory.uai';s=p.read_text().replace(B,V);s=s.replace('Independent host execution, production and source-generator integration remain unverified.','Independent host execution, production and source-generator integration remain unverified. The isolated Loops-on/off fictional acceptance kit is ready; 27 local checker tests passed. Provide only test input and the public setup URL to the receiving agent; keep the evaluator private.');p.write_text(s)
p=R/'.uai/next-recursive-prompt.uai';x=json.loads(p.read_text());x['next_loop']['objective']='Run the prepared synthetic Loops-on/off acceptance cases with an authorized independent receiving agent, then verify cold pickup and a repeated healthy Update.';x['next_loop']['Code/source changes']=['Use the private reviewer guide and separate input archives for independent host testing. Provide only the selected degraded project and public Setup URL Builder link to the test agent.','Capture actual edits and transcript; adjudicate fixture-specific machine checks and semantic review; correct demonstrated guidance defects only.'];x['next_loop']['Automated tests/checks']=['Actual report content identity, typed-owner distribution, protected bytes, stored URL, startup and Loops on/off.','Verify a separate cold session and repeated healthy Update. If no independent host is available, record blocked rather than claiming acceptance.'];x['provenance']['derived_from'].append('.uai/deployment/'+V+'/REVIEWER-GUIDE.md');j(p,x)
# 43 typed hashes and derived maps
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
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:
 preserved=[]
 for n in z.namelist():
  if n.endswith('/'):continue
  if n.startswith(('downloads/','docs/project-types/reports/','.uaix-runtime/data/wizard/','.uaix-runtime/data/api/prebuilt/ai-memory-package-wizard.','assets/agent-setup-guidance/','assets/js/','assets/css/')) or n in ('.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai','agent-setup.txt','memory-setup-contract.json','.uaix-runtime/resources/views/tools/setup-builder.php'):
   assert (R/n).read_bytes()==z.read(n),n;preserved.append(n)
assert (P/'acceptance-kit-tests.txt').read_text().strip().endswith('TOTAL 27')
readme=f'''# UAIX.org root deployment — {V}\n\nPrivate independent-agent acceptance kit and synthetic Loops-on/off fixtures. 27 local checker tests passed, including fresh Git clones of hand-authored candidates. No independent receiving agent executed. No public setup UI, workflow, configuration contract, or guidance changes; version metadata refreshed. Test artifacts are private and never a user-project installer. Separate agent inputs and reviewer materials are available outside the deployment. 43 typed memory hashes and {len(preserved)} prior protected/reference/interface files verified.\n\nDeploy: backup live root and hosting configuration; stage/extract all hidden paths; preserve .htaccess, live-only data and credentials, and only required cache write permissions. Do not serve deployment or test ZIPs. Verify actual private-path denial, live URL version and agent entry. Production and external source-generator integration remain unverified.\n\nAcceptance: use .uai/deployment/{V}/REVIEWER-GUIDE.md privately; provide only one synthetic project input and public Setup URL Builder link to an independent receiving agent. Record actual host execution, semantic review, separate cold pickup and healthy repeated Update. Do not supply the evaluator to the agent.\n'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
j(P/'verification.json',{'checkerTests':27,'typedMemoryHashes':43,'preservedFiles':len(preserved),'independentAgentExecuted':False,'productionDeployed':False,'publicWorkflowChanged':False,'semanticReviewRequired':True})
for p in R.rglob('__pycache__'):
 if p.is_dir():shutil.rmtree(p)
cache=R/'.uaix-runtime/var/cache'
for p in cache.iterdir():
 if p.name!='.keep' and p.is_file():p.unlink()
(cache/'.keep').touch(exist_ok=True);cache.chmod(0o755)
for n in ['uaix34.py','uaix34_pack.py']:shutil.copyfile('/tmp/'+n,P/n)
review=D/f'UAIX-private-reviewer-kit-v{V}.zip'
with zipfile.ZipFile(review,'w',zipfile.ZIP_DEFLATED) as z:
 for n in ['REVIEWER-GUIDE.md','evaluate-receiving-agent.py','fixture-inputs.json','test-acceptance-kit.py','acceptance-kit-tests.txt']:z.write(P/n,n)
with zipfile.ZipFile(review) as z:assert z.testzip() is None
(D/(review.name+'.sha256')).write_text(sha(review)+'  '+review.name+'\n')
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checks=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checks):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checks,{'algorithm':'sha256','entries':entries});entries.append({'path':checks.relative_to(R).as_posix(),'bytes':checks.stat().st_size,'sha256':sha(checks)});entries.sort(key=lambda x:x['path']);d=json.loads(manifest.read_text());d['deploymentVersion']=V;d['deploymentReleaseId']='uaix-'+V+'-root-deployment';d['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';d['upstreamSourceAuthorityNote']='Native overlay includes private synthetic receiving-agent acceptance kit, not actual agent execution; upstream metadata retained.';d['payload']={'files':len(entries),'bytes':sum(x['bytes'] for x in entries),'entries':entries};j(manifest,d)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(entries)+1
 for x in entries:assert hashlib.sha256(z.read(x['path'])).hexdigest()==x['sha256'],x['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n');print(out,out.stat().st_size,len(entries)+1,len(preserved),sha(out))
