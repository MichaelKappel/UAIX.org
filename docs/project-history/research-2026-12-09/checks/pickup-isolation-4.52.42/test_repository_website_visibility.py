"""Public Git memory versus independent Apache access checks. Run against an isolated local server only."""
from pathlib import Path
import json,hashlib,re,subprocess,sys,tempfile,shutil,requests
from urllib.parse import urlsplit
R=Path(sys.argv[1]).resolve();O=sys.argv[2].rstrip('/');assert urlsplit(O).hostname=='127.0.0.1';n=0
s=requests.Session();s.trust_env=False
def ck(x,msg):
 global n
 assert x,msg;n+=1
c=json.loads((R/'memory-setup-contract.json').read_bytes());v=json.loads((R/'.uai/system-profile.uai').read_text().split('```json\n',1)[1].split('\n```',1)[0])['visibility']
ck(v['project']==v['memory']=='public','effective public memory');ck(c['visibilityPolicy']['surfaceSeparation']['publicRepositoryWithWebsiteDenial']=='public memory remains public','separate axes')
# Git ignore must not remove ordinary .uai or report eligibility. Do not touch the actual repo.
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp);subprocess.run(['git','init','-q',tmp],check=True);shutil.copyfile(R/'.gitignore',t/'.gitignore')
 for p in ['.uai/totem.uai','.uai/readme.human','.uai/reports/reviewed.md','docs/project-types/reports/reviewed.html','docs/project-types/report-index.json']:
  f=t/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_text('harmless public fixture');ck(subprocess.run(['git','-C',tmp,'check-ignore','-q',p]).returncode==1,p)
 for p in ['.uai/private/secret.txt','.uai/reports/private/restricted.md','.uai/reports/restricted/rights.md','.uai/deployment/operator.json','agent-file-handoff/Improvement/unclassified.md','.env']:
  ck(subprocess.run(['git','-C',tmp,'check-ignore','-q',p]).returncode==0,p)
# Real root and standalone extension; nonexistent standalone variant exercises root rule, actual harmless fixture tests static shortcut.
f=R/'assets/uaix-visibility-probe.uai';assert not f.exists();f.write_text('UAIX harmless standalone memory probe')
try:
 for p in ['/.uai','/.uai/','/.uai/totem.uai','/.uai/exports/manifest.json','/%2euai/totem%2euai','/.UAI/totem.uai','/assets/uaix-visibility-probe.uai','/assets/uaix-visibility-probe%2euai','/assets/UAIX-VISIBILITY-PROBE.UAI','/docs/project-types/reports/additive-agent-types.html','/docs/project-types/report-index.json','/docs/project-history/','/.uaix-runtime/config/app.php']:
  for m in ['GET','HEAD']:
   r=s.request(m,O+p,allow_redirects=False,timeout=15);ck(r.status_code in (403,404) and 'no-store' in r.headers.get('Cache-Control','') and 'public' not in r.headers.get('Cache-Control','') and 'noindex' in r.headers.get('X-Robots-Tag','') and (m!='HEAD' or not r.content) and b'UAIX harmless standalone memory probe' not in r.content,(m,p,r.status_code,dict(r.headers)))
finally:f.unlink()
for p in ['/memory-setup-contract.json','/assets/agent-setup-guidance/visibility.txt','/docs/project-types/private-memory-access.html','/docs/project-types/index.html']:
 r=s.get(O+p,timeout=15);ck(r.status_code==200 and r.content==(R/p[1:]).read_bytes(),p)
for p,row in c['guidanceFallback']['records'].items():
 b=(R/p).read_bytes();ck(row['text'].encode()==b and row['bytes']==len(b) and row['sha256']==hashlib.sha256(b).hexdigest() and b'Surface separation:' in b,p)
for loc in c['locales']:
 for op,p in c['guidanceFallback']['operationPaths'].items():
  q=s.get(O+'/'+loc+'/tools/ai-memory-setup-url-builder/',params={'operation':op},timeout=20);ck(q.status_code==200 and 'Surface separation:' in q.text and 'public .uai memory and reports' in q.text,(loc,op))
print('PASS',n,'repository/website separation checks; local HTTP and Git fixtures, not live origin proof')
