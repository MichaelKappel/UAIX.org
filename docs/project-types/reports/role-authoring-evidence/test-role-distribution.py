import os, urllib.request, urllib.error, hashlib, json, io, zipfile
from bs4 import BeautifulSoup
B=os.environ['UAIX_TEST_BASE'];n=0
def get(path,method='GET'):
 try:
  with urllib.request.urlopen(urllib.request.Request(B+path,method=method),timeout=10) as r:return r.status,r.read()
 except urllib.error.HTTPError as e:return e.code,e.read()
def ok(name,condition):
 global n
 assert condition,name
 n+=1;print('PASS',name)
for name in ['project-member-setup','existing-project-work-prompt']:
 c,b=get('/docs/project-types/'+name+'.html');s=BeautifulSoup(b,'html.parser');ok(name+' page and visible controls',c==200 and s.find(id='role-generate') and s.find(id='role-copy') and s.find(id='role-warning'));ok(name+' no generic proposal action',s.find(id='role-download') is None and not any('role-proposal.js' in (x.get('src') or '') for x in s.find_all('script')));ok(name+' public role list',len(s.find(id='role').find_all('option'))==38);ok(name+' current JS',any('role-work.js?v=2026.12.06.25' in (x.get('src') or '') for x in s.find_all('script')))
c,b=get('/assets/project-types/role-work.js?v=2026.12.06.25');ok('current JS actual body',c==200 and b'actual role record from inspected project evidence' in b and b'one active assignment' in b)
c,b=get('/assets/project-types/role-guidance-seeds.json');seeds=json.loads(b)['roles'];ok('36 public seeds accessible',c==200 and len(seeds)==36)
c,b=get('/docs/project-types/role-authoring.html');s=BeautifulSoup(b,'html.parser');ok('all eleven book role anchors',c==200 and all(s.find(id=k) for k in seeds if k.startswith('book.')))
c,b=get('/memory-setup-distribution.json');x=json.loads(b);ok('distribution version and new role authoring status',c==200 and x['skill']['version']=='0.1.5' and x['roleAuthoring']['bookRoleCount']==11 and x['roleAuthoring']['privateInputsToUaix'] is False)
c,b=get(x['skill']['url'].removeprefix('https://uaix.org'));ok('download digest',c==200 and hashlib.sha256(b).hexdigest()==x['skill']['sha256'])
with zipfile.ZipFile(io.BytesIO(b)) as z:
 names=z.namelist();p='uaix-memory-setup/references/project-member-work.md';ok('portable skill includes authoring guidance',p in names and all(k.encode() in z.read(p) for k in seeds if k.startswith('book.')));ok('no installer or ZIP intake helper',not any('local_review.py' in a or 'deck' in a or 'role_memory.py' in a for a in names));ok('skill routes role work',b'references/project-member-work.md' in z.read('uaix-memory-setup/SKILL.md'))
for p in ['/docs/project-types/reports/agent-authored-roles.html','/docs/project-types/reports/role-authoring-evidence/test-role-distribution.py','/.uai/architecture.uai']:
 for m in ['GET','HEAD']:ok('private '+m+' '+p,get(p,m)[0] in (403,404))
print('TOTAL',n)
