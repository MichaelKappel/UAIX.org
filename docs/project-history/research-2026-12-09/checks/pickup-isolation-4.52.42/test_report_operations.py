"""Actual report task routes and native contracts; JS function scope, not agent execution."""
from pathlib import Path
import hashlib,json,subprocess,sys,tempfile,os,shutil,zipfile,urllib.parse
from lxml import html
import jsonschema
import requests
R=Path(sys.argv[1]).resolve(); O=sys.argv[2] if len(sys.argv)>2 else None; D=Path(__file__).resolve().parent.parent
H=lambda b:hashlib.sha256(b).hexdigest(); J=lambda p:json.loads(p.read_bytes()); c=J(R/'memory-setup-contract.json'); entry=c['agentEntry']; ops=['create-report-request','ingest-report-results']; tools={x['name']:x for x in J(R/'public-operations.json')['tools']}; n=0
s=requests.Session();s.trust_env=False
def ck(v,msg):
 global n
 assert v,msg;n+=1
def render(root,loc,q):
 path='/'+loc+'/tools/ai-memory-setup-url-builder/?'+q
 if O and root==R:
  r=s.get(O+path,timeout=20);ck(r.status_code==200,path);raw=r.content
 else:
  a=subprocess.check_output(['php',str(D/'localization-4.52.38/render.php'),str(root),path]);h,raw=a.split(b'\n',1);ck(json.loads(h)['status']==200,path)
 return html.fromstring(raw.decode())
def values(t):return json.loads(t.xpath('//*[@data-agent-url-only-entry]/text()')[0]),t.xpath('//*[@data-memory-setup-prompt]')[0].text_content()
php='require $argv[1]."/.uaix-runtime/bootstrap/autoload.php"; $x=new \\Uaix\\Http\\PublicSetup($argv[1]); foreach(json_decode(stream_get_contents(STDIN),true) as $a){try {echo json_encode($x->call($a[0],(object)$a[1])),"\\n";}catch(Throwable $e){echo json_encode(["blocked"=>true]),"\\n";}}'
def native(root,args):return [json.loads(x) for x in subprocess.check_output(['php','-r',php,str(root)],input=json.dumps(args).encode()).splitlines()]
fixtures=[]
for loc in c['locales']:
 for op in ops:
  q='operation='+op;t=render(R,loc,q);x,p=values(t);raw=(R/'assets/agent-setup-guidance'/(op+'.txt')).read_bytes();url='https://uaix.org/'+loc+'/tools/ai-memory-setup-url-builder/?'+q
  ck(x['selectionValid'] and x['guidanceStatus']=='verified' and x['url']==url and x['guidanceSha256']==H(raw) and x['contractVersion']==entry['version'],(loc,op,'identity'))
  ck(not set(x)&{'memory','features','projectTypes','requestedChanges','visibility'},'no configuration defaults')
  ck(len(t.xpath('//*[@data-memory-prompt-mode]'))==8 and t.xpath('//*[@data-memory-prompt-mode and @checked]/@data-memory-prompt-mode')==[op],'eight radios and selected')
  ck(p.count(raw.decode().strip())==1 and json.JSONDecoder().raw_decode(p[p.index('{'):])[0]==x,'exact prompt and selection')
  box=t.xpath('//*[@data-report-only="'+op+'"]')[0];ck(box.get('hidden') is None and len(box.xpath('.//textarea'))==(10 if op==ops[0] else 7) and not box.xpath('.//textarea[@name]'),'local fields')
  other=t.xpath('//*[@data-report-only and @data-report-only!="'+op+'"]')[0];ck(other.get('hidden') is not None and len(other.xpath('.//textarea[@disabled]'))==(7 if op==ops[0] else 10),'inactive fields')
  a={'mode':op,'locale':loc};names=['uaix_get_setup_guidance','uaix_resolve_memory_setup'];out=native(R,[[m,a] for m in names]);
  for m,r in zip(names,out):
   jsonschema.validate(a,tools[m]['inputSchema']);jsonschema.validate(r,tools[m]['outputSchema']);ck(r['selection']==x and r['steps']==[raw.decode().strip()] and r['executionPerformedByUAIX'] is False and r['acceptsPrivateFiles'] is False,(loc,m,'native parity'))
  fixtures.append({'op':op,'selection':x,'options':json.loads(t.xpath('//*[@data-memory-setup-options]/@data-memory-setup-options')[0])})
  for extra in ['&operation='+op,'&loops=1','&private-note=synthetic']:
   y,pr=values(render(R,loc,q+extra));ck(not y['selectionValid'] and y['url'] is None and pr.startswith('STOP:'),(loc,extra))
  ck(native(R,[[m,{**a,'private-note':'synthetic'}] for m in names])==[{'blocked':True}]*2,'private native field rejected')
  if O:ck(s.get(O+'/assets/agent-setup-guidance/'+op+'.txt',timeout=15).content==raw,'actual guide HTTP bytes')
# Actual generated JS report prompt: selected notes only, identical public object and exact verified guidance.
source=(R/'assets/js/ai-memory-setup-url-builder.js').read_text();f=source[source.index('    function reportPrompt(url)'):source.index('    function currentUrl()',source.index('    function reportPrompt(url)'))]
js='''const vm=require('vm'),fs=require('fs'),assert=require('assert');let n=0;let a=JSON.parse(fs.readFileSync(0,'utf8'));for(const v of a.fixtures){const ctx={URL,options:v.options,mode:()=>v.op,operation:()=>v.options.agent_operations.entries.find(e=>e.id===v.op),root:{querySelector:(s)=>{assert(s.includes(v.op));return {querySelectorAll:()=>[{value:'SYNTHETIC_LOCAL_ONLY',dataset:{reportNote:'Local notes'}},{value:'',dataset:{reportNote:'Empty'}}]}}}};vm.createContext(ctx);vm.runInContext(a.f+'\\nresult=reportPrompt('+JSON.stringify(v.selection.url)+')',ctx);const p=ctx.result;assert(p.includes('SYNTHETIC_LOCAL_ONLY'));const j=JSON.parse(p.slice(p.indexOf('{'),p.indexOf('\\n}\\n')+2));assert.deepStrictEqual(j,v.selection);assert(p.includes(v.options.agent_operations.workflows[v.op][0]));assert(!j.url.includes('SYNTHETIC_LOCAL_ONLY'));n+=4;}console.log(n);'''
count=int(subprocess.check_output(['node','-e',js],input=json.dumps({'fixtures':fixtures,'f':f}).encode()));ck(count==32,'32 JS scope assertions')
# Tampered/missing report and shared ingestion dependency. No changes to actual root.
with tempfile.TemporaryDirectory() as td:
 t=Path(td)/'root';shutil.copytree(R,t,copy_function=os.link)
 for op in ops:
  name='assets/agent-setup-guidance/'+op+'.txt';p=t/name;p.unlink()
  for case in ('missing','changed'):
   if case=='changed':p.write_bytes((R/name).read_bytes()+b' ')
   affected=[op]+(['update','reinforce-and-clean-for-pre-handoff'] if op==ops[1] else [])
   for a in affected:
    x,pr=values(render(t,'en-us','operation='+a));ck(x['guidanceStatus']=='blocked' and x['url'] is None and pr.startswith('STOP:'),(a,case));ck(native(t,[['uaix_get_setup_guidance',{'mode':a}]])==[{'blocked':True}],(a,case,'native'))
  p.unlink();os.link(R/name,p)
# exact current skill snapshot and validator task-only URLs
j=J(R/'memory-setup-distribution.json');zpath=R/urllib.parse.urlsplit(j['skill']['url']).path.lstrip('/');ck(H(zpath.read_bytes())==j['skill']['sha256'],'skill archive')
with tempfile.TemporaryDirectory() as td,zipfile.ZipFile(zpath) as z:
 pre='uaix-memory-setup/';snap=json.loads(z.read(pre+'references/public-guidance/snapshot.json'));ck(len(snap['files'])==27 and z.testzip() is None,'skill snapshot inventory');
 for row in snap['files']:ck(z.read(pre+'references/public-guidance/'+row['path'])==(R/row['path']).read_bytes() and H(z.read(pre+'references/public-guidance/'+row['path']))==row['sha256'],row['path'])
 z.extractall(td);v=Path(td)/pre/'scripts/validate_local.py'
 for loc in c['locales']:
  for op in ops:
   url='https://uaix.org/'+loc+'/tools/ai-memory-setup-url-builder/?operation='+op
   a=json.loads(subprocess.check_output([sys.executable,'-B',str(v),'report-operation',url]));ck(a['operation']==op and not a['configurationChanged'] and a['canonicalSemanticValidation']=='not_run','skill task URL');ck(subprocess.run([sys.executable,'-B',str(v),'report-operation',url+'&loops=1'],capture_output=True).returncode!=0,'skill rejects extra')
print('PASS',n,'report-operation checks plus',count,'JS function assertions; no independent agent or browser claim')
