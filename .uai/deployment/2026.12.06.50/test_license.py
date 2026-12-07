from pathlib import Path
import urllib.request,urllib.error,json,zipfile,hashlib
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[3];B='http://127.0.0.1:8883';P=R/'.uai/deployment/2026.12.06.50'
sha=lambda b:hashlib.sha256(b).hexdigest()
def ck(x,s):assert x,s;print('PASS '+s)
def get(path,method='GET'):
 with urllib.request.urlopen(urllib.request.Request(B+path,method=method),timeout=10) as r:return r.read(),r.headers.get_content_type()
for path in ['/LICENSE.txt','/NOTICE.txt','/license-policy.json']:
 body,ct=get(path);ck(body==(R/path[1:]).read_bytes() and ct==('application/json' if path.endswith('.json') else 'text/plain'),path+' exact served file and content type')
x=json.loads(get('/license-policy.json')[0]);ck(x['outputs']['commercialUse'] and x['outputs']['redistribute'] and x['outputs']['sell'] and not x['outputs']['attributionRequiredByUaix'],'output permission');ck(x['platform']['sourceReview'] and x['platform']['contributions'] and not x['platform']['unauthorizedCloneMirrorWhiteLabel'] and not x['platform']['unauthorizedProductionDeployment'],'source contribution and platform restrictions');ck(x['legacyAndThirdPartyRightsPreserved'] and x['independentStandardsImplementation'] and not x['osiApproved'],'legacy rights and interoperability');ck(x['outputs']['urlOnlySupported'] and not x['outputs']['fullPromptRequired'],'URL-only unchanged')
for url in x['publicSourceExamples']:
 path=url.removeprefix('https://uaix.org');ck(get(path)[0]==(R/path[1:]).read_bytes(),'already-public source '+path)
for loc in ['en-us','fr-fr','es-es','zh-cn']:
 body,_=get('/'+loc+'/governance/policy-and-security/');s=BeautifulSoup(body,'html.parser');ck(all(s.select_one('a[href="'+link+'"]') for link in ['/LICENSE.txt','/NOTICE.txt','/license-policy.json','/'+loc+'/about/contact-and-review/']) and 'Source-Available' in s.get_text() and 'GPL v2' in s.get_text(),loc+' localized governance and rights links')
ck(json.loads(get('/readyz')[0])['status']=='ready','native readiness after content regeneration')
for path in ['/.uai/deployment/2026.12.06.50/ua49_edit.py','/.uaix-runtime/content/runtime/manifest.json','/UAIX.org-v2026.12.06.50-root-deployment.zip']:
 for method in ('GET','HEAD'):
  try:get(path,method);status=200
  except urllib.error.HTTPError as e:status=e.code
  ck(status in (403,404),method+' private path denied '+path)
c=json.loads((R/'memory-setup-contract.json').read_text());
for o in c['operations']:
 path=o['guidanceUrl'].removeprefix('https://uaix.org');ck(sha(get(path)[0])==c['agentEntry']['operationGuidanceSha256'][o['id']],o['id']+' actual served guidance hash')
with zipfile.ZipFile('/mnt/data/UAIX.org-v2026.12.06.49-root-deployment.zip') as z:
 for n in ['totem','taboo','talisman']:
  path='.uai/'+n+'.uai';ck((R/path).read_bytes()==z.read(path),n+' protected bytes unchanged')
 for prefix in ['downloads/','spec/','schemas/','examples/','assets/agent-setup-guidance/']:
  ns=[n for n in z.namelist() if n.startswith(prefix) and not n.endswith('/')];ck(bool(ns) and all((R/n).read_bytes()==z.read(n) for n in ns),prefix+' unchanged '+str(len(ns))+' files')
T=R/'.uaix-runtime/content/runtime';m=json.loads((T/'manifest.json').read_text());ck(all(sha((T/n).read_bytes())==v['sha256'] and (T/n).stat().st_size==v['bytes'] for n,v in m['files'].items()),'all runtime record/index fingerprints '+str(len(m['files'])))
