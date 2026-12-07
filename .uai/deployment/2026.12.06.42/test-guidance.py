from pathlib import Path
from urllib.request import urlopen,Request
from urllib.error import HTTPError
from html.parser import HTMLParser
import json,hashlib,os,re,zipfile
R=Path(__file__).resolve().parents[3];B=os.environ['UAIX_TEST_BASE'];c=json.loads((R/'memory-setup-contract.json').read_text());n=0
def ok(name,v):
 global n
 assert v,name;n+=1;print('PASS',name)
class Form(HTMLParser):
 def handle_starttag(self,t,a):
  d=dict(a)
  if 'data-memory-setup-options' in d:self.options=json.loads(d['data-memory-setup-options'])
for l in c['locales']:
 f=Form();f.feed(urlopen(B+f'/{l}/tools/ai-memory-setup-url-builder/?operation=add-project-type').read().decode());ok(l+' prompt exact shared workflow',f.options['agent_operations']['workflows']==c['workflows']);ok(l+' Create completion uses shared work boundary',c['workflows']['create'][-1] in f.options['prompt_builder']['completion']);ok(l+' Update projection exact',f.options['agent_update']['steps']==c['workflows']['update'])
for op,url in c['agentEntry']['operationGuidanceUrls'].items():
 p=R/url.removeprefix('https://uaix.org/');ok(op+' guidance hash',hashlib.sha256(p.read_bytes()).hexdigest()==c['agentEntry']['operationGuidanceSha256'][op])
steps=c['workflows']['add-project-type'];txt=(R/'assets/agent-setup-guidance/add-project-type.txt').read_text();ok('all steps exact direct text',all(f'{i}. {s}' in txt for i,s in enumerate(steps,1)))
ok('role policy exact entry paragraph',c['agentEntry']['policy'][8]==re.search(r'^8\. (.+)$',(R/'agent-setup.txt').read_text(),re.M).group(1))
for term in ['ALL recovered fields','stateless, not a delta','exact URL bytes','custom ID once','no approved primary','one authoritative owner','never bind or activate','repeated healthy Add','protected hashes match']:
 ok('guide '+term,term in txt)
with zipfile.ZipFile(R/'downloads/uaix-memory-setup-skill-v0.1.11.zip') as z:
 pref='uaix-memory-setup/references/public-guidance/';snap=json.loads(z.read(pref+'snapshot.json'))
 ok('snapshot deployment and release agree',snap['deployment']==snap['release']=='2026.12.06.42')
 for f in snap['files']:ok('snapshot '+f['path'],z.read(pref+f['path'])==(R/f['path']).read_bytes() and hashlib.sha256(z.read(pref+f['path'])).hexdigest()==f['sha256'])
for method in ['GET','HEAD']:
 try:
  with urlopen(Request(B+'/.uai/deployment/2026.12.06.42/test-guidance.py',method=method)) as r:code=r.status
 except HTTPError as e:code=e.code
 ok(method+' private tests denied',code==403)
for key,name in [('individualWorkGuidanceSha256','individual-work.txt'),('repairVerificationSha256','repair-verification.txt'),('updateGuidanceSha256','update.txt')]:
 ok(key,hashlib.sha256((R/'assets/agent-setup-guidance'/name).read_bytes()).hexdigest()==c['agentEntry'][key])
print('TOTAL',n)
