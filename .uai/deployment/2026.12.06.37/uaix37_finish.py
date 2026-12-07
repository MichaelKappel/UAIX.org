from pathlib import Path
import hashlib,json,zipfile,re,shutil,sys
D=Path('/mnt/data');B='2026.12.06.36';V='2026.12.06.37';R=D/'uaix-create-acceptance-release';P=R/'.uai/deployment'/V
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
old=R/'.uai/deployment'/B
for n in ['uaix-release.json','agent-discovery.json','visitor-ai-digest.json','.well-known/uaix.json','.uaix-runtime/config/app.php','llms.txt','llms-full.txt']:
 p=R/n;s=p.read_text();p.write_text(s.replace(B,V))
shutil.copyfile(old/'verify-public-entry.py',P/'verify-public-entry.py');e=json.loads((old/'public-entry-expected.json').read_text());e['deployment']=V
for n in e['static']:
 p=R/n.lstrip('/');e['static'][n]={'bytes':p.stat().st_size,'sha256':sha(p)}
j(P/'public-entry-expected.json',e)
p=P/'CREATE-REVIEWER-GUIDE.md';p.write_text(p.read_text().replace(f'.uai/deployment/{B}/verify-public-entry.py',f'.uai/deployment/{V}/verify-public-entry.py'))
# Keep test kit private; only synthetic source archives distributed separately for the receiving agent.
report='docs/project-types/reports/initial-create-acceptance.html'
(R/report).write_text('''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow,noarchive"><title>Private initial Create acceptance</title></head><body><main><h1>Initial Create acceptance — 2026.12.06.37</h1><h2 id="gap">Gap closed</h2><p>Release .34 prepared two Update cases; no initial Create case existed. Two fictional projects without .uai memory now exercise software and non-code book setup. They are separate test inputs, not generated user-project packages. Reviewer materials are private and must not be shown to the receiving agent.</p><h2 id="cases">Cases and evidence</h2><p>Quay Ledger: small Python standard-library CLI; three actual baseline unittest tests passed. Initial setup must preserve source behavior, record test evidence, infer active-only single-agent memory with Loops on, and distinguish a duplicate-row report proposal from authorized work. The Glass Orchard: no executable scope; explicit existing private docs, multi-agent collaboration, and one-time setup with Loops off. Preserve title and manuscript candidate, identify East Gate/West Gate continuity discrepancy, keep alternate title as proposal, do not claim proof or publication. Initial setup remains role-neutral.</p><h2 id="verification">Verification</h2><p>35 fixture and checker checks passed, including the baseline test suite result, two artificial control candidates, mutation rejection, and fresh local Git clones. The controls intentionally test machine indicators only; they are not semantically complete memory installations. The evaluator is read-only and fixture-specific. Semantic review must compare full selected canonical inventory, host capabilities, actual source meaning, and actual persisted changes.</p><h2 id="blocker">Remaining acceptance</h2><p>External web retrieval on December 7, 2026 returned older manual instructions; direct agent entry and Update text were not retrievable. The actual origin version remains unverified. No independent receiving agent or authorized production deployment was available. Do not manufacture more setup features; use the private delivery gate and four existing acceptance cases, capture actual work, independent cold pickup and repeated Update.</p></main></body></html>\n''')
j(P/'public-observation.json',{'date':'2026-12-07','method':'external web text retrieval','builder':'https://uaix.org/en-us/tools/ai-memory-setup-url-builder/','observation':'Older manual configuration/package generation workflow in retrieved text.','unretrievable':['https://uaix.org/agent-setup.txt','https://uaix.org/assets/agent-setup-guidance/update.txt'],'originDeploymentVerified':False,'independentAgentExecuted':False,'publicAcceptance':'BLOCKED'})
p=R/'.uai/progress.uai';s=p.read_text();s=re.sub(r'(?s)(## Current priority\n\n).*?(\n\n## Current Memory State)',lambda m:m[1]+f'As of {V}, independent acceptance remains blocked by public retrieval and lack of an independent receiving-agent host. Initial Create acceptance was missing; two [private Create test cases](deployment/{V}/CREATE-REVIEWER-GUIDE.md) now complement the .34 Update kit. Neither case includes prebuilt memory. First verify [public delivery](deployment/{V}/README-DEPLOYMENT.human), then run all four cases on an authorized independent host, cold pickup and healthy repeat Update. Do not invent further features while blocked. [Evidence](../{report}#blocker).'+m[2],s,count=1);p.write_text(s)
p=R/'.uai/short-term-memory.uai';s=p.read_text().replace(B,V);s=s.replace('First verify deployed retrieval, then execute the isolated Loops-on/off acceptance kit from [release .34](deployment/2026.12.06.34/REVIEWER-GUIDE.md), with reviewer materials kept private.',f'First verify deployed retrieval, then execute the [initial Create cases](deployment/{V}/CREATE-REVIEWER-GUIDE.md) and isolated Loops-on/off Update cases from [release .34](deployment/2026.12.06.34/REVIEWER-GUIDE.md), with reviewer materials kept private. Local artificial control results are not independent agent acceptance.');p.write_text(s)
for n in ['index','report-synthesis','test-plan']:
 p=R/f'.uai/{n}.uai';s=p.read_text().rstrip()+f'\n\n## Initial Create acceptance ({V})\n\n[Private reviewer procedure](deployment/{V}/CREATE-REVIEWER-GUIDE.md) covers a fresh software project and a fresh non-code book project. Use only the project and public URL with the receiving agent; separate reviewer inputs. [Evidence](../{report}#verification). Full independent execution, canonical inventory review, pickup and repeat Update remain pending.\n';p.write_text(s)
p=R/'.uai/next-recursive-prompt.uai';x=json.loads(p.read_text());x['next_loop']['Code/source changes']=[f'After authorized deployment, run .uai/deployment/{V}/verify-public-entry.py; reconcile stale delivery with the owner/host before independent tests. No automatic production changes.',f'Execute .37 initial Create and .34 Update acceptance cases on an authorized independent agent. Preserve reviewer separation and actual edits/transcripts. Correct demonstrated guidance defects only.'];x['next_loop']['Automated tests/checks'][1]='Run both private reviewer procedures, independent cold session and healthy repeated Update. Artificial controls are not agent execution.';x['next_loop']['stop_condition']='Public route parity and independent Create/Update acceptance are verified, or missing delivery/host access is documented; do not invent further work.';x['provenance']['derived_from'] += [f'.uai/deployment/{V}/CREATE-REVIEWER-GUIDE.md',f'.uai/deployment/{V}/README-DEPLOYMENT.human'];j(p,x)
# Rebuild the 43 typed hashes and dependent projections, preserving all other files.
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
# Keep reproducible test source with evidence, no interpreter caches.
for n in ['uaix37.py','uaix37_tests.py','uaix37_finish.py']:shutil.copyfile('/tmp/'+n,P/n)
for p in list(R.rglob('__pycache__')):shutil.rmtree(p)
# Reviewer kit is a local download only, never a public site asset.
kit=D/f'UAIX-private-create-reviewer-kit-v{V}.zip'
with zipfile.ZipFile(kit,'w',zipfile.ZIP_DEFLATED) as z:
 for n in ['CREATE-REVIEWER-GUIDE.md','create-fixture-inputs.json','evaluate-create.py','verify-public-entry.py','public-entry-expected.json']:z.write(P/n,n)
with zipfile.ZipFile(kit) as z:assert z.testzip() is None
(D/(kit.name+'.sha256')).write_text(sha(kit)+'  '+kit.name+'\n')
print('release metadata and private guide ready')
