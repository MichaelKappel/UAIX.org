from pathlib import Path
import urllib.request as u, urllib.error as e, urllib.parse as q, json, hashlib, subprocess, os
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[3];B=os.environ.get('UAIX_TEST_BASE','http://127.0.0.1:18830');O='https://uaix.org';n=0
def ck(v,label):
 global n
 assert v,label;n+=1;print('PASS',label,flush=True)
def get(path,method='GET'):
 with u.urlopen(u.Request(B+path,method=method,headers={'User-Agent':'UAIX-Text-Only-Acceptance-Fixture/1'}),timeout=10) as r:return r.read(),r.headers
for locale in ['en-us','fr-fr','es-es','zh-cn']:
 body,h=get('/'+locale+'/tools/ai-memory-setup-url-builder/');s=BeautifulSoup(body,'html.parser');entry=s.select_one('[data-agent-setup-entry]');gate=s.select_one('[data-project-gated-controls]')
 ck(entry and entry.find('a',href='/agent-setup.txt') and entry.find('a',href='/memory-setup-contract.json'),locale+' plain HTML entry links')
 ck(entry.find_parent(attrs={'data-project-gated-controls':True}) is None and not entry.has_attr('hidden') and gate.has_attr('hidden'),locale+' independent of hidden form')
 ck(not s.select('[data-memory-setup-url-builder] input[type=file]'),locale+' no upload')
 b,h=get(entry.find('a')['href']);ck(h.get_content_type()=='text/plain' and b.startswith(b'UAIX AI MEMORY SETUP'),locale+' direct text reachable')
raw,h=get('/memory-setup-contract.json');c=json.loads(raw);a=c['agentEntry'];text,h=get('/agent-setup.txt');t=text.decode();ck(raw==(R/'memory-setup-contract.json').read_bytes(),'actual contract bytes');ck(hashlib.sha256(text).hexdigest()==a['instructionSha256'],'direct text digest');ck(not any(a[x] for x in ['requiresJavascript','requiresHumanFormSelection','requiresMcp']),'no human/JS/MCP requirement')
for phrase in ['Do not ask the user to operate the form','Infer Create only after authorized inspection','use Update and preserve','Do not infer absence from failure to read','No default archives/','Initial Create is role-neutral','only if a material unresolved choice','Do not send project names','Complete the actual local work','no remote POST is necessary']:
 ck(phrase in t,'decision policy '+phrase)
for url in [a['projectCatalogUrl'],a['wizardClientUrl'],a['fileGuidanceUrl'],*a['selectedGuidanceUrls'].values()]:
 b,h=get(url.removeprefix(O));ck(bool(b) and url in t,'linked public resource '+url.removeprefix(O))
ck(set(a['selectedGuidanceUrls'])=={x['id'] for x in c['memoryOptions']+c['features']},'all selected option guidance resources')
for p in ['/.well-known/uaix.json','/.well-known/ai-agent.json','/.well-known/uai.json','/.well-known/uaix-agent-access.json','/agent-discovery.json','/visitor-ai-digest.json','/uaix-release.json']:
 d=json.loads(get(p)[0]);ck(d['agent_setup_entry']['instructionsUrl']==a['instructionsUrl'],p+' agent entry')
for path in ['/llms.txt','/llms-full.txt','/docs/project-types/agent-memory-setup.html']:
 b,_=get(path);ck(b'agent-setup.txt' in b,path+' entry link')
# Independent GET-only URL composition from published contract. Test explicit resolved selections, not actual language-model inference.
def compose(args):
 fs={f['id']:f['default'] for f in c['features']};fs.update(args.get('features',{}));m=next(m for m in c['memoryOptions'] if m['id']==args.get('memory','none'));params=[]
 if m['queryValue']:params.append((c['memoryParameter'],m['queryValue']))
 for f in c['features']:
  if fs[f['id']]:params.append((f['queryParameter'],'1'))
  elif f['default']:params.append((f['queryParameter'],'0'))
 types=args.get('projectTypes',[])
 if types:
  types=[types[0]]+[i for i in c['projectTypeIds'] if i in types[1:]];params.extend([('project',','.join(types)),('code',args.get('codeScope','auto'))])
 return O+'/'+args.get('locale','en-us')+'/tools/ai-memory-package-wizard/'+('?' + q.urlencode(params) if params else '')
flags={f['id']:f['default'] for f in c['features']}
cases=[{'mode':'create'},{'mode':'create','projectTypes':['book'],'codeScope':'no','memory':'docs-folder','features':{'multi-agent':True}},{'mode':'create','projectTypes':['software','website'],'codeScope':'yes','features':{'loops':False}},{'mode':'update','memory':'project-wiki','features':{**flags,'file-handoff':True},'projectTypes':['book'],'codeScope':'no'},{'mode':'create','memory':'matm','features':{'multi-agent':True}},{'mode':'create','features':{'advanced-persona':True,'persona-safety-overlay':True}}, {'mode':'create','projectTypes':['custom'],'codeScope':'auto','locale':'fr-fr'}]+[{'mode':'create','projectTypes':[i],'codeScope':'auto'} for i in c['projectTypeIds']]
php='require $argv[1]."/.uaix-runtime/bootstrap/autoload.php"; $x=new \\Uaix\\Http\\PublicSetup($argv[1]); foreach(json_decode(stream_get_contents(STDIN)) as $v){echo json_encode($x->call("uaix_resolve_memory_setup",$v)),"\\n";}'
actual=[json.loads(l) for l in subprocess.check_output(['php','-r',php,str(R)],input=json.dumps(cases).encode()).splitlines()]
for i,(arg,r) in enumerate(zip(cases,actual)):
 ck(compose(arg)==r['canonicalSetupUrl'] and not r['executionPerformedByUAIX'] and 'agent-setup.txt' in r['boundary'],'GET-only URL parity case '+str(i+1))
for p in ['/.uai/constraints.uai','/.uaix-runtime/app/Http/PublicSetup.php','/docs/project-types/reports/agent-first-setup-entry.html']:
 for method in ['GET','HEAD']:
  try:get(p,method);status=200
  except e.HTTPError as err:status=err.code
  ck(status in [403,404],method+' private denied '+p)
uurl=a['updateGuidanceUrl']; repair,_=get(uurl.removeprefix(O));rt=repair.decode();ck(hashlib.sha256(repair).hexdigest()==a['updateGuidanceSha256'],'repair guidance digest');ck(uurl in t,'agent entry links repair guidance');ck(all(step in rt for step in c['workflows']['update']),'repair text canonical steps');ck(all(term in rt for term in ['Directly enumerate','owning memory','next-recursive-prompt','Loops was explicitly disabled','section links','fresh pickup','do not create a new setup by implication']),'repair acceptance instructions');ck('For Create, infer one primary project type' in t and 'do not ask the user to select a type' in t,'single Create type and recover Update type');ck(all(x in t for x in a['policy']),'JSON agent policy matches text');
for p in ['/.well-known/uaix.json','/.well-known/ai-agent.json','/.well-known/uai.json','/.well-known/uaix-agent-access.json','/agent-discovery.json','/visitor-ai-digest.json','/uaix-release.json']:
 d=json.loads(get(p)[0]);ck(d['agent_setup_entry']['updateGuidanceUrl']==uurl and d['agent_setup_entry']['updateGuidanceSha256']==a['updateGuidanceSha256'],p+' repair route parity')
print('TOTAL',n)
