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
form=J(R/'.uaix-runtime/config/report-prompt-form.json')
fixtures=[]
for loc in c['locales']:
 for op in ops:
  q='operation='+op;t=render(R,loc,q);x,p=values(t);raw=(R/'assets/agent-setup-guidance'/(op+'.txt')).read_bytes();url='https://uaix.org/'+loc+'/tools/ai-memory-setup-url-builder/?'+q
  ck(x['selectionValid'] and x['guidanceStatus']=='verified' and x['url']==url and x['guidanceSha256']==H(raw) and x['contractVersion']==entry['version'],(loc,op,'identity'))
  ck(not set(x)&{'memory','features','projectTypes','requestedChanges','visibility'},'no configuration defaults')
  ck(len(t.xpath('//*[@data-memory-prompt-mode]'))==8 and t.xpath('//*[@data-memory-prompt-mode and @checked]/@data-memory-prompt-mode')==[op],'eight radios and selected')
  ck(p.count(raw.decode().strip())==1 and json.JSONDecoder().raw_decode(p[p.index('{'):])[0]==x,'exact prompt and selection')
  box=t.xpath('//*[@data-report-only="'+op+'"]')[0];fields=[f for g in form['forms'][op] for f in g['fields']];actual=box.xpath('.//*[@data-report-field]');ck(box.get('hidden') is None and len(actual)==len(fields) and not box.xpath('.//details|.//*[@name]'),'visible local fields')
  for f,el in zip(fields,actual):
   ck(el.get('data-report-field')==f['id'] and el.tag==f['kind'] and ('required' in el.attrib)==f['required'],'typed required controls')
   if f['kind']=='select':ck(el.xpath('./option/@value')==([] if 'default' in f else [''])+[v['id'] for v in f['options']] and len(el.xpath('./option[@data-report-instruction]'))==len(f['options']),'closed choices')
  if op==ops[0]:
   ck(all(el.get('required') is None for el in actual),'creation has no required blanks')
   ck(all(el.xpath('./option[@selected]/@value')==[f['default']] for f,el in zip(fields,actual) if f['kind']=='select'),'server-selected defaults')
   ck(all(el.text_content()==f['defaultText'][loc] for f,el in zip(fields,actual) if f['kind']=='textarea'),'localized default objective')
  if op==ops[1]:
   ck(len(actual)==2 and all(el.get('required') is None for el in actual),'ingestion has two optional/default-ready controls')
   ck(actual[0].xpath('./option[@selected]/@value')==['integrate-accepted'] and actual[1].text_content()=='','ingestion execution-ready local default')
  if op==ops[0]:
   ck(all(term in p for term in ['Export-safe report formatting (default)','every standalone assignment','fenced text/code blocks','finding-level integration map','explicitly overrides this default','do not rewrite received original reports']),'export-safe report default in actual prompt')
  other=t.xpath('//*[@data-report-only and @data-report-only!="'+op+'"]')[0];ck(other.get('hidden') is not None and not other.xpath('.//*[@data-report-field and not(@disabled)]'),'inactive local fields')
  a={'mode':op,'locale':loc};names=['uaix_get_setup_guidance','uaix_resolve_memory_setup'];out=native(R,[[m,a] for m in names]);
  for m,r in zip(names,out):
   jsonschema.validate(a,tools[m]['inputSchema']);jsonschema.validate(r,tools[m]['outputSchema']);ck(r['selection']==x and r['steps']==[raw.decode().strip()] and r['executionPerformedByUAIX'] is False and r['acceptsPrivateFiles'] is False,(loc,m,'native parity'))
  fixtures.append({'op':op,'selection':x,'options':json.loads(t.xpath('//*[@data-memory-setup-options]/@data-memory-setup-options')[0])})
  for extra in ['&operation='+op,'&loops=1','&private-note=synthetic']:
   y,pr=values(render(R,loc,q+extra));ck(not y['selectionValid'] and y['url'] is None and pr.startswith('STOP:'),(loc,extra))
  ck(native(R,[[m,{**a,'private-note':'synthetic'}] for m in names])==[{'blocked':True}]*2,'private native field rejected')
  if O:ck(s.get(O+'/assets/agent-setup-guidance/'+op+'.txt',timeout=15).content==raw,'actual guide HTTP bytes')
# Hydrated form and generated prompt behavior is exercised separately in test_report_form_browser.py.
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
print('PASS',n,'report-operation SSR/native/skill checks; no independent agent claim')
