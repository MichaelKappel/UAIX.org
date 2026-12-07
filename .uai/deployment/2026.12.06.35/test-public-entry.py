import importlib.util, json, zipfile, hashlib, pathlib, mimetypes
P=pathlib.Path(__file__).parent;R=P.parents[2];D=R.parent
spec=importlib.util.spec_from_file_location('gate',P/'verify-public-entry.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
e=json.loads((P/'public-entry-expected.json').read_text());n=0
def ck(ok,label):
 global n
 assert ok,label;n+=1;print('PASS',label)
html=b'<html><p data-agent-setup-entry><a href="/agent-setup.txt">Agent</a><a href="/memory-setup-contract.json">JSON</a></p></html>'
def good(base,path,limit):
 if path in e['builderPaths']:return html,'text/html'
 return (R/path.lstrip('/')).read_bytes(),mimetypes.guess_type(path)[0]
def run(f):return m.check(e,'http://127.0.0.1:1',f)
ck(run(good)['readyForHostAcceptance'],'current exact staged bytes and discoverable entry')
def mutate(path,new):
 return lambda b,p,l:new if p==path else good(b,p,l)
for path in ['/agent-setup.txt','/assets/agent-setup-guidance/update.txt','/assets/agent-setup-guidance/repair-verification.txt','/memory-setup-contract.json','/uaix-release.json','/downloads/uaix-memory-setup-skill-v0.1.6.zip']:
 ck(not run(mutate(path,(b'stale',good('',path,0)[1])))['readyForHostAcceptance'],'reject stale '+path)
ck(not run(mutate('/agent-setup.txt',((R/'agent-setup.txt').read_bytes(),'text/html')))['readyForHostAcceptance'],'reject wrong content type')
ck(not run(mutate(e['builderPaths'][0],(b'<html>old builder</html>','text/html')))['readyForHostAcceptance'],'reject old form-only builder')
ck(not run(mutate(e['builderPaths'][0],(b'<p data-agent-setup-entry><a href="/agent-setup.txt">Agent</a></p>','text/html')))['readyForHostAcceptance'],'reject missing contract link')
def missing(b,p,l):
 if p=='/agent-setup.txt':raise TimeoutError()
 return good(b,p,l)
ck(not run(missing)['readyForHostAcceptance'] and run(missing)['results'][0]['status']=='BLOCKED','blocked retrieval not success')
ck(not run(good)['independentAgentExecuted'],'retrieval never claims execution')
with zipfile.ZipFile(D/'UAIX-Memory-Setup-skill-v0.1.6.zip') as a, zipfile.ZipFile(D/'UAIX-Memory-Setup-plugin-v0.1.6.zip') as b:
 pre='uaix-memory-setup/references/public-guidance/';s=json.loads(a.read(pre+'snapshot.json'))
 for row in s['files']:
  p=pre+row['path'];d=a.read(p);ck(d==(R/row['path']).read_bytes()==b.read('skills/'+p) and hashlib.sha256(d).hexdigest()==row['sha256'] and len(d)==row['bytes'],'exact public snapshot '+row['path'])
 for path in a.namelist():ck(a.read(path)==b.read('skills/'+path),'portable/plugin equality '+path)
 text=a.read('uaix-memory-setup/SKILL.md').decode();ck(all(x in text for x in ['Ordinary Update recovers the stored exact URL locally','repair completion checks','preserve Loops off','leave healthy files unchanged','same-agent cold read']),'repair-first skill instructions')
 ck(not any('local_review' in x or 'package_intake' in x for x in a.namelist()),'no package generator or installer reintroduced')
 c=json.loads((R/'memory-setup-distribution.json').read_text());ck(c['skill']['sha256']==hashlib.sha256((D/'UAIX-Memory-Setup-skill-v0.1.6.zip').read_bytes()).hexdigest(),'published archive hash')
 ck(json.loads(b.read('plugin.json'))['version']=='0.1.6','plugin version')
print('TOTAL',n)
