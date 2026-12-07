#!/usr/bin/env python3
"""No-JS deterministic receiver tests. NOT an independent AI agent or installer."""
import json,hashlib,os,re,sys,subprocess,tempfile,urllib.request,urllib.parse,urllib.error,zipfile
from pathlib import Path
from bs4 import BeautifulSoup
D=Path(__file__).parent;B=os.getenv('UAIX_TEST_BASE','http://127.0.0.1:8881');U='https://uaix.org';sha=lambda b:hashlib.sha256(b).hexdigest()
def fetch(url,method='GET'):
 p=urllib.parse.urlsplit(url);assert p.scheme=='https' and p.netloc=='uaix.org'
 req=urllib.request.Request(B+p.path+('?' +p.query if p.query else ''),method=method)
 with urllib.request.urlopen(req,timeout=8) as r:return r.read(),r.headers.get_content_type()
def read_input(value):
 # A receiver is given only its own message; extract a supported exact URL from it.
 urls=re.findall(r'https://uaix\.org/(?:[a-z]{2}-[a-z]{2}/tools/ai-memory-package-wizard/|assets/agent-setup-guidance/(?:add-agent-type|add-project-type|update|open-project|finish-project)\.txt)(?:\?[^\s<>"\]]+)?',value)
 assert urls,'no supported operation URL';url=urls[0].rstrip('.,;')
 # URL query parameters are read from the original input, not reconstructed from HTML.
 c=json.loads(fetch(U+'/memory-setup-contract.json')[0]);e=c['agentEntry'];p=urllib.parse.urlsplit(url);q=urllib.parse.parse_qs(p.query,keep_blank_values=True);assert all(len(v)==1 for v in q.values())
 if '/ai-memory-package-wizard/' in p.path:
  op='create';body,ct=fetch(url);assert ct=='text/html';s=BeautifulSoup(body,'html.parser');j=json.loads(s.select_one('[data-agent-url-only-entry]').string);visible=json.loads(s.select_one('[data-agent-url-only-readable] pre').get_text());assert j==visible and j['selectionValid'] and j['urlOnlySupported'] and j['fullPromptOptional'];assert j['operation']==op
  assert j['memory']==q.get('memory',['none'])[0] and j['projectTypes']==(q['project'][0].split(',') if 'project' in q else [])
  assert j['features']=={f['id']:q.get(f['queryParameter'],['1' if f['default'] else '0'])[0]=='1' for f in c['features']};assert j['codeScope']==(q.get('code',['auto'])[0] if j['projectTypes'] else None)
  assert j['guidanceUrl']==e['operationGuidanceUrls'][op];selection=j
 else:
  op=next(k for k,v in e['operationGuidanceUrls'].items() if urllib.parse.urlsplit(v).path==p.path);selection={'operation':op,'preserveExisting':True,'publicSelections':{k:v[0] for k,v in q.items()}}
  allowed={'add-agent-type':'role','add-project-type':'project'}.get(op);assert not set(q)-({allowed} if allowed else set())
  if 'role' in q:assert q['role'][0]=='__custom__' or q['role'][0] in json.loads(fetch(U+'/assets/project-types/role-options.json')[0])['roles']
  if 'project' in q:assert q['project'][0] in c['projectTypeIds']
 guide,ct=fetch(url if op!='create' else e['operationGuidanceUrls'][op]);assert ct=='text/plain' and sha(guide)==e['operationGuidanceSha256'][op];assert 'full prompt is optional' in guide.decode().lower();return {'url':url,'operation':op,'selection':selection,'guidanceSha256':sha(guide)}
if len(sys.argv)>1 and sys.argv[1]=='--receive':
 print(json.dumps(read_input(sys.stdin.read()),sort_keys=True));sys.exit()
n=0
def ck(ok,msg):
 global n
 assert ok,msg;n+=1;print('PASS',msg,flush=True)
def run_receiver(s):return json.loads(subprocess.check_output([sys.executable,__file__,'--receive'],input=s,text=True,timeout=15))
for x in json.loads((D/'synthetic-generated-cases.json').read_text()):
 a=run_receiver(x['url']);b=run_receiver(x['prompt']);ck(a==b and a['operation']==x['operation'],x['case']+' independent process URL/full-prompt retrieval and public selection parity');ck(a['url']==x['url'] and 'PRIVATE' not in x['url'],x['case']+' original URL preserved and private input absent')
 if x['operation']=='create':
  f=a['selection']['features'];ck(all(k+'='+('1' if v else '0') in x['prompt'] for k,v in f.items()),x['case']+' explicit feature states in optional prompt')
# Negative tests for malformed or conflicting Create selections. No private input echoed into digest.
for qs in ['loops=1&loops=0','loops%5B%5D=1','project=book,book','project=missing','code=no','persona-safety-overlay=1','memory=PRIVATE_SENTINEL','loops=bad','project=book&code=bad']:
 raw,_=fetch(U+'/en-us/tools/ai-memory-package-wizard/?'+qs);s=BeautifulSoup(raw,'html.parser');x=json.loads(s.select_one('[data-agent-url-only-entry]').string);ck(not x['selectionValid'] and x['invalidParameters'] and 'PRIVATE_SENTINEL' not in json.dumps(x),qs+' rejected, no private data reflected in digest')
for loc in ['en-us','fr-fr','es-es','zh-cn']:
 raw,_=fetch(U+'/'+loc+'/tools/ai-memory-package-wizard/?memory=docs-folder&multi-agent=1&loops=0&project=book&code=no');s=BeautifulSoup(raw,'html.parser');x=json.loads(s.select_one('[data-agent-url-only-entry]').string);ck(x==json.loads(s.select_one('[data-agent-url-only-readable] pre').get_text()) and x['locale']==loc and x['selectionValid'] and not x['features']['loops'],loc+' visible no-JS configuration parity')
raw,_=fetch(U+'/en-us/');s=BeautifulSoup(raw,'html.parser');links=[a['href'] for a in s.select('.front-agent-path[href]')];ck(any('/en-us/tools/ai-memory-setup-url-builder/' in h for h in links) and any('/en-us/tools/ai-memory-package-wizard/?loops=1' in h for h in links),'homepage image destination promise preserved')
for path in ['/.uai/totem.uai','/.uai/exports/manifest.json','/.uaix-runtime/DEPLOYMENT-MANIFEST.json','/docs/project-types/reports/agent-memory-setup-research.md','/.uai/deployment/2026.12.06.48/synthetic-generated-cases.json','/%2euai/totem.uai']:
 for method in ['GET','HEAD']:
  try:fetch(U+path,method);status=200
  except urllib.error.HTTPError as err:status=err.code
  ck(status in (403,404),method+' denied by actual local Apache '+path)
# Contract and all discovery copies must have the same guidance hashes.
c=json.loads(fetch(U+'/memory-setup-contract.json')[0]);e=c['agentEntry']
for path in ['/agent-discovery.json','/visitor-ai-digest.json','/uaix-release.json','/.well-known/uaix.json','/.well-known/ai-agent.json','/.well-known/uai.json','/.well-known/uaix-agent-access.json']:
 x=json.loads(fetch(U+path)[0])['agent_setup_entry'];ck(x==e,path+' exact agent-entry mirror')
print('TOTAL',n)
