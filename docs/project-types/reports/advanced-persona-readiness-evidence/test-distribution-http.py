from pathlib import Path
from urllib.request import urlopen,Request
from urllib.error import HTTPError
import os
R=Path(__file__).resolve().parents[4];base=os.environ['UAIX_TEST_BASE'].rstrip('/');n=0
def ok(label,cond):
 global n
 assert cond,label;n+=1;print('PASS',label)
def get(path,method='GET'):
 try:
  with urlopen(Request(base+path,method=method),timeout=10) as r:return r.status,r.read()
 except HTTPError as e:return e.code,e.read()
for path in ['/downloads/uaix-advanced-persona-review-scaffold-v1.zip','/downloads/uaix-advanced-persona-review-scaffold-v1.zip.sha256','/downloads/uaix-memory-setup-skill-v0.1.2.zip','/downloads/uaix-memory-setup-skill-v0.1.2.zip.sha256']:
 code,b=get(path);ok('public exact bytes '+path,code==200 and b==(R/path[1:]).read_bytes());ok('public HEAD '+path,get(path,'HEAD')[0]==200)
for path in ['/docs/project-types/reports/advanced-persona-readiness.html','/docs/project-types/reports/advanced-persona-readiness-evidence/scaffold-result.json','/docs/project-types/reports/advanced-persona-readiness-evidence/build-review-scaffold.py','/.uai/persona.uai','/.uai/constraints.uai','/UAIX.org-v2026.12.06.22-root-deployment.zip']:
 for method in ['GET','HEAD']:ok('denied '+method+' '+path,get(path,method)[0] in (403,404))
for loc in ['en-us','fr-fr','es-es','zh-cn']:
 code,b=get('/'+loc+'/tools/ai-memory-package-wizard/');ok('wizard readiness guide linked '+loc,code==200 and b'/docs/project-types/advanced-persona-readiness.html' in b)
print('TOTAL',n)
