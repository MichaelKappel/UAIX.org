"""Current Update entry and read-only portable validator checks; no retained fixtures or receipts."""
from pathlib import Path
import hashlib,json,subprocess,sys,tempfile,os,shutil,zipfile,urllib.parse
from lxml import html
import requests
R=Path(sys.argv[1]).resolve(); O=sys.argv[2] if len(sys.argv)>2 else None; D=Path(__file__).resolve().parent.parent; H=lambda b:hashlib.sha256(b).hexdigest(); J=lambda p:json.loads(p.read_bytes()); c=J(R/'memory-setup-contract.json'); entry=c['agentEntry']; raw=(R/'assets/agent-setup-guidance/update.txt').read_bytes(); count=0
s=requests.Session();s.trust_env=False

def ck(v,label):
 global count
 assert v,label;count+=1

def render(root,path):
 if root==R and O:
  r=s.get(O+path,timeout=30);assert r.status_code==200,(path,r.status_code);return html.fromstring(r.content.decode())
 b=subprocess.check_output(['php',str(D/'localization-4.52.38/render.php'),str(root),path]);h,b=b.split(b'\n',1);assert json.loads(h)['status']==200;return html.fromstring(b.decode())
def values(t):return json.loads(t.xpath('//*[@data-agent-url-only-entry]/text()')[0]),t.xpath('//*[@data-memory-setup-prompt]')[0].text_content()
for l in c['locales']:
 for op in c['workflows']:
  q='operation='+op+('&role=software.qa' if op=='add-agent-type' else '&project=documentation' if op=='add-project-type' else '')
  t=render(R,'/'+l+'/tools/ai-memory-setup-url-builder/?'+q);x,p=values(t);ck(x['selectionValid'] and x['operation']==op and x['url'] and t.xpath('//*[@data-memory-setup-prompt]/@lang')==['en'] and len(t.xpath('//*[@data-execution-language]'))==1,(l,op))
  if op=='update':ck(x['guidanceStatus']=='verified' and x['contractVersion']==entry['version'] and x['guidanceLanguage']=='en' and x['guidanceSha256']==H(raw) and p.count(raw.decode().strip())==1 and x['requestedChanges']=={},(l,'verified sparse Update'))
  if op in ('restore-from-handoff','reinforce-and-clean-for-pre-handoff'):
   opraw=(R/urllib.parse.urlsplit(entry['operationGuidanceUrls'][op]).path.lstrip('/')).read_bytes();ck(x['guidanceStatus']=='verified' and x['guidanceSha256']==H(opraw) and x['contractVersion']==entry['version'] and x['guidanceLanguage']=='en' and p.count(opraw.decode().strip())==1 and 'features' not in x and 'requestedChanges' not in x,(l,'verified handoff '+op))
 for q in ['operation=update&memory=none&loops=0&visibility=mixed','operation=update&project-add=software,documentation&primary=software','operation=update&loops=1&loops=0','operation=update&project=software&project-add=documentation','operation=update&private-note=local','operation=create&project%5B%5D=software']:
  x,p=values(render(R,'/'+l+'/tools/ai-memory-setup-url-builder/?'+q));good=q.startswith(('operation=update&memory','operation=update&project-add'));ck(x['selectionValid']==good and bool(x['url'])==good and p.startswith('STOP:')!=good,(l,q))
for op,u in entry['operationGuidanceUrls'].items():
 p=urllib.parse.urlsplit(u).path; b=(R/p.lstrip('/')).read_bytes();ck(H(b)==entry['operationGuidanceSha256'][op],op)
 if O:
  resp=s.get(O+p,timeout=20);ck(resp.status_code==200 and resp.content==b,('HTTP exact',op))
for n in ['agent-discovery.json','visitor-ai-digest.json','uaix-release.json','.well-known/uaix.json']:ck(J(R/n)['agent_setup_entry']==entry,n)
php='require $argv[1]."/.uaix-runtime/bootstrap/autoload.php"; $x=new \\Uaix\\Http\\PublicSetup($argv[1]); foreach(json_decode(stream_get_contents(STDIN),true) as $a){try {echo json_encode($x->call($a[0],(object)$a[1])),"\\n";}catch(Throwable $e){echo json_encode(["blocked"=>true]),"\\n";}}'
def native(root,args):return [json.loads(x) for x in subprocess.check_output(['php','-r',php,str(root)],input=json.dumps(args).encode()).splitlines()]
args=[['uaix_get_setup_guidance',{'mode':op}] for op in c['workflows']]+[['uaix_get_memory_bundle',{'bundleId':b['id']}] for b in c['bundles']]
res=native(R,args)
for op,x in zip(c['workflows'],res):ck(x['steps']==c['workflows'][op],op)
for b,x in zip(c['bundles'],res[len(c['workflows']):]):ck(x['bundle']['id']==b['id'],b['id'])
with tempfile.TemporaryDirectory() as td:
 t=Path(td)/'root';shutil.copytree(R,t,copy_function=os.link);p=t/'assets/agent-setup-guidance/update.txt';p.unlink()
 for case in ['missing','changed','workflow mismatch']:
  if case=='changed':p.write_bytes(raw+b' ')
  if case=='workflow mismatch':
   p.write_bytes(raw);q=t/'memory-setup-contract.json';q.unlink();j=json.loads(json.dumps(c));j['workflows']['update']=['stale'];q.write_text(json.dumps(j))
  x,pr=values(render(t,'/en-us/tools/ai-memory-setup-url-builder/?operation=update'));ck(x['guidanceStatus']=='blocked' and x['url'] is None and not x['urlOnlySupported'] and pr.startswith('STOP:') and 'Never substitute Create defaults' in pr,case)
  ck(native(t,[['uaix_get_setup_guidance',{'mode':'update'}],['uaix_resolve_memory_setup',{'mode':'update'}]])==[{'blocked':True}]*2,case+' native')
# Verify actual no-JS SSR and native handoff behavior with changed or missing dependencies.
handoffs=['restore-from-handoff','reinforce-and-clean-for-pre-handoff']
with tempfile.TemporaryDirectory() as td:
 t=Path(td)/'root';shutil.copytree(R,t,copy_function=os.link)
 def bad_file(path,data,modes):
  p=t/path;p.unlink()
  if data is not None:p.write_bytes(data)
  for op in modes:
   for l in c['locales']:
    doc=render(t,'/'+l+'/tools/ai-memory-setup-url-builder/?operation='+op);x,pr=values(doc);opts=json.loads(doc.xpath('//*[@data-memory-setup-options]/@data-memory-setup-options')[0]);ck(x['guidanceStatus']=='blocked' and x['url'] is None and not x['urlOnlySupported'] and pr.startswith('STOP:') and opts['agent_operations']['workflows'][op]==[] and doc.xpath('//*[@data-memory-setup-url]/@value')==[''],(path,l,op))
   ck(native(t,[['uaix_get_setup_guidance',{'mode':op}]])==[{'blocked':True}],(path,op,'native'))
  if p.exists():p.unlink()
  os.link(R/path,p)
 for op in handoffs:
  path=urllib.parse.urlsplit(entry['operationGuidanceUrls'][op]).path.lstrip('/')
  bad_file(path,None,[op]);bad_file(path,(R/path).read_bytes()+b' ',[op])
 for name in ['loops','repair-verification','update','visibility']:
  path='assets/agent-setup-guidance/'+name+'.txt';bad_file(path,None,handoffs);bad_file(path,(R/path).read_bytes()+b' ',handoffs)
 for op in handoffs:
  for kind in ['workflow','session checksum','operation URL']:
   j=json.loads(json.dumps(c))
   if kind=='workflow':j['workflows'][op]=['synthetic stale workflow']
   elif kind=='session checksum':next(x for x in j['agentEntry']['sessionHandoff']['prompts'] if x['builderOperation']==op)['sha256']='0'*64
   else:next(x for x in j['operations'] if x['id']==op)['guidanceUrl']='https://uaix.org/agent-setup.txt'
   bad_file('memory-setup-contract.json',json.dumps(j).encode(),[op])
 for op in handoffs:
  for suffix in ['&loops=1','&operation='+op,'&private-note=synthetic']:
   x,pr=values(render(R,'/en-us/tools/ai-memory-setup-url-builder/?operation='+op+suffix));ck(not x['selectionValid'] and x['url'] is None and pr.startswith('STOP:'),(op,suffix))
# Execute the actual changed JS functions with server-rendered options and minimal closure doubles.
# This is a module-level check, not browser hydration or independent agent execution.
source=(R/'assets/js/ai-memory-setup-url-builder.js').read_text()
functions=source[source.index('    function currentPrompt(url)'):source.index('    const primary =',source.index('    function currentPrompt(url)'))]+source[source.index('    function canRender()'):source.index('    function render()',source.index('    function canRender()'))]
node="""const fs=require('fs'),vm=require('vm'),assert=require('assert');const x=JSON.parse(fs.readFileSync(0,'utf8'));let n=0;
for(const op of x.ops){for(const kind of ['verified','missing','blocked','empty','invalid']){
 const options=JSON.parse(JSON.stringify(x.options));const v=options.agent_operations.verification;
 if(kind==='missing')delete v[op];if(kind==='blocked')v[op].available=false;if(kind==='empty')options.agent_operations.workflows[op]=[];
 const ctx={options,mode:()=>op,existing:()=>true,isUpdate:()=>false,isHandoff:()=>true,isReport:()=>false,operation:()=>options.agent_operations.entries.find(e=>e.id===op),gated:true,invalidUrl:kind==='invalid'};
 vm.createContext(ctx);vm.runInContext(x.functions+'\\nresult=[canRender(),currentPrompt("https://uaix.org/example")]',ctx);
 assert.strictEqual(ctx.result[0],kind==='verified');n++;if(kind==='verified'){assert(ctx.result[1].includes(v[op].sha256)&&ctx.result[1].includes(v[op].contractVersion));n++;}else if(kind!=='invalid'){assert(ctx.result[1].startsWith('STOP:'));n++;}
}}console.log(n);"""
opts=json.loads(render(R,'/en-us/tools/ai-memory-setup-url-builder/?operation='+handoffs[0]).xpath('//*[@data-memory-setup-options]/@data-memory-setup-options')[0]);js_count=int(subprocess.check_output(['node','-e',node],input=json.dumps({'ops':handoffs,'options':opts,'functions':functions}).encode()));ck(js_count==18,'actual JS function checks');print('PASS',js_count,'JS handoff function assertions (scope doubles, not browser)')
# Actual current downloaded skill, exact 25 snapshot bytes and executable validator.
d=J(R/'memory-setup-distribution.json');f=R/urllib.parse.urlsplit(d['skill']['url']).path.lstrip('/');ck(H(f.read_bytes())==d['skill']['sha256'],'skill digest');
if O:ck(s.get(O+urllib.parse.urlsplit(d['skill']['url']).path,timeout=20).content==f.read_bytes(),'HTTP skill bytes')
with tempfile.TemporaryDirectory() as td,zipfile.ZipFile(f) as z:
 pre='uaix-memory-setup/'; snap=json.loads(z.read(pre+'references/public-guidance/snapshot.json'));ck(z.testzip() is None,'skill CRC')
 ck(H(z.read(pre+'references/public-guidance/snapshot.json'))==d['publicGuidanceSnapshot']['snapshotSha256'],'exact current guidance snapshot identity')
 lp=next(x for x in snap['files'] if x['path']=='assets/agent-setup-guidance/loops.txt');ck(lp['sha256'] in (R/'.uaix-runtime/app/Http/PublicSetup.php').read_text(),'native handoff Loops pin matches distributed snapshot')
 for row in snap['files']:
  b=z.read(pre+'references/public-guidance/'+row['path']);ck(b==(R/row['path']).read_bytes() and H(b)==row['sha256'] and len(b)==row['bytes'],row['path'])
 z.extractall(td); base=Path(td)/'project';base.mkdir();(base/'.uai').mkdir();script=Path(td)/pre/'scripts/validate_local.py';subprocess.check_call([sys.executable,'-B',str(script),'--help'],stdout=subprocess.DEVNULL)
 url='https://uaix.org/en-us/tools/ai-memory-setup-url-builder/?operation=create&loops=1'; names=['.uai/'+n+'.uai' for n in ['startup-packet','memory-maintenance','identity','world-context','totem','taboo','talisman','progress','agent-pickup']]+['.uai/readme.human','AGENTS.md'];
 for n in names:(base/n).write_text('Synthetic fixture\n'+url+'\n')
 plan={'mode':'update','expectedSetupUrl':url,'requiredFiles':[],'protectedBase':{'.uai/'+n+'.uai':H((base/('.uai/'+n+'.uai')).read_bytes()) for n in ['totem','taboo','talisman']},'references':[]};p=Path(td)/'plan.json';p.write_text(json.dumps(plan));snapshot=lambda:{n:H((base/n).read_bytes()) for n in names};before=snapshot()
 for _ in range(2):
  out=json.loads(subprocess.check_output([sys.executable,'-B',str(script),'project',str(base),str(p)]));ck(out['status']=='local_checks_passed' and out['canonicalSemanticValidation']=='not_run' and snapshot()==before,'read-only healthy repeated validator')
 for bad in [url+'&loops=0',url+'&private-note=synthetic']:
  p.write_text(json.dumps({**plan,'expectedSetupUrl':bad}));ck(subprocess.run([sys.executable,'-B',str(script),'project',str(base),str(p)],capture_output=True).returncode!=0,'invalid URL blocked')
 (base/'.uai/totem.uai').write_text('changed');p.write_text(json.dumps(plan));ck(subprocess.run([sys.executable,'-B',str(script),'project',str(base),str(p)],capture_output=True).returncode!=0,'protected change blocked')
print('PASS',count,'Update/handoff entry, guidance, native, skill and read-only repeat checks; not semantic operation execution or browser acceptance')
