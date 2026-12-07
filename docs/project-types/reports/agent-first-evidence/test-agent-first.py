from pathlib import Path
import json,html,re,urllib.request as u,urllib.error as e,zipfile,hashlib
from bs4 import BeautifulSoup
import os
R=Path(__file__).resolve().parents[4];D=R.parent;base=os.environ['UAIX_TEST_BASE'].rstrip('/')
count=0
def ok(label,cond):
 global count
 assert cond,label;count+=1;print('PASS',label)
def get(path,method='GET'):
 try:
  with u.urlopen(u.Request(base+path,method=method),timeout=10) as r:return r.status,r.read()
 except e.HTTPError as r:return r.code,r.read()
for loc in ('en-us','es-es','fr-fr','zh-cn'):
 for route in ('ai-memory-package-wizard','ai-memory-setup-url-builder'):
  code,raw=get('/'+loc+'/tools/'+route+'/');s=BeautifulSoup(raw,'html.parser');ok(loc+' '+route+' agent guidance',code==200 and 'Your agent creates your memory' in s.get_text() and ('setup prompt' in s.get_text().lower()))
  if route=='ai-memory-package-wizard':ok(loc+' no project or canonical ZIP action',not s.select('[data-wizard-download-package-zip], [data-wizard-download-zip]'))
  else:ok(loc+' still has prompt copy',bool(s.select('[data-memory-copy-setup-prompt]')))
for path in ('/.uai/decisions.uai','/docs/project-types/reports/agent-owned-setup.html','/docs/project-types/reports/agent-first-evidence/test-setup-http.py'):
 for method in ('GET','HEAD'):ok(method+' denied '+path,get(path,method)[0]==403)
code,b=get('/memory-setup-distribution.json');x=json.loads(b);ok('distribution points to v0.1.4',code==200 and x['skill']['version']=='0.1.4' and 'reviewedPackageIntake' not in x);c,b=get(x['skill']['url'].removeprefix('https://uaix.org'));ok('download hash',c==200 and hashlib.sha256(b).hexdigest()==x['skill']['sha256'])
with zipfile.ZipFile(R/'downloads/uaix-memory-setup-skill-v0.1.4.zip') as z:
 names=z.namelist();ok('skill contains no package apply/intake tools',not any(n.endswith(('local_review.py','reviewed_deck.py','reviewed-deck.md')) for n in names));ok('offline validators retained',any(n.endswith('validate_local.py') for n in names) and any(n.endswith('persona_check.cjs') for n in names));ok('skill mandates agent-authored project files',b'receiving agent authors' in z.read('uaix-memory-setup/SKILL.md'))
# Actual legacy-compatible MCP responses, with the same public guidance as modern calls.
for mode in ('create','update'):
 q={'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':'uaix_get_setup_guidance','arguments':{'mode':mode}}}
 req=u.Request(base+'/api/mcp/setup',data=json.dumps(q).encode(),headers={'Content-Type':'application/json','Accept':'application/json, text/event-stream','MCP-Protocol-Version':'2025-11-25'})
 with u.urlopen(req,timeout=10) as resp: result=json.load(resp)['result']['structuredContent']
 text=' '.join(result['steps']+result['validation'])
 ok('actual MCP '+mode+' guidance agent ownership',result['executionPerformedByUAIX'] is False and 'receiving agent' in text and 'ZIP' in text and 'locally' in text and 'No UAIX-generated project ZIP' in text or result['executionPerformedByUAIX'] is False and 'no UAIX-generated ZIP' in text and 'receiving agent' in text)
print('TOTAL',count)
