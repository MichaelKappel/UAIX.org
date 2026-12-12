"""Local source/SSR/browser regression; run against an isolated Apache test root."""
import json,subprocess,os,urllib.request,urllib.error,urllib.parse
from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[4]; B=os.environ.get('UAIX_TEST_BASE','http://127.0.0.1:8885'); C=json.loads((R/'memory-setup-contract.json').read_text())
def get(path,method='GET'):
 try:
  with urllib.request.urlopen(urllib.request.Request(B+path,method=method),timeout=10) as r:return r.status,r.read(),r.headers
 except urllib.error.HTTPError as e:return e.code,e.read(),e.headers
count=0
def ck(v,n):
 global count
 assert v,n; count+=1;print('PASS',n,flush=True)
source=(R/'docs/project-types/agent-memory-setup.html').read_text(); ck('Update requires explicit reviewed memory and all feature switches' not in source and 'Update may be bare or sparse' in source,'technical reference source')
code,body,_=get('/docs/project-types/agent-memory-setup.html'); ck(code==200 and body.decode()==source,'served technical reference matches source')
args=[]; expected=[]
for loc in ['en-us','zh-cn','fr-fr','es-es']:
 for changes,request in [({},{}),({'memory':'none'},{'memory':'none'}),({'features':{'loops':False}},{'features':{'loops':False}}),({'visibility':'mixed'},{'visibility':'mixed'}),({'visibility':'private','memory':'docs-folder','features':{'file-handoff':True}},{'visibility':'private','memory':'docs-folder','features':{'file-handoff':True}})]:
  args.append({'mode':'update','locale':loc,**changes});expected.append(request)
 args.append({'mode':'create','locale':loc});expected.append(None)
php='require $argv[1]."/.uaix-runtime/bootstrap/autoload.php"; $x=new \\Uaix\\Http\\PublicOperations($argv[1]); foreach(json_decode(stream_get_contents(STDIN)) as $a) echo json_encode($x->call("uaix_resolve_memory_setup",$a)),"\\n";'
results=[json.loads(x)['result'] for x in subprocess.check_output(['php','-r',php,str(R)],input=json.dumps(args).encode()).splitlines()]
for a,e,v in zip(args,expected,results):
 if e is None: ck(v['memory']=='none' and v['features']['loops'] is True and v['executionPerformedByUAIX'] is False,str(a)+' Create defaults');continue
 ck(v['requestedChanges']==e and 'canonicalSetupUrl' not in v and v['executionPerformedByUAIX'] is False,str(a)+' resolver')
 u=urllib.parse.urlsplit(v['operationUrl']); status,body,_=get(u.path+'?'+u.query); s=BeautifulSoup(body,'html.parser'); entry=json.loads(s.select_one('[data-agent-url-only-entry]').string)
 ck(status==200 and entry['selectionValid'] and entry['url']==v['operationUrl'],str(a)+' SSR URL parity')
for rel in ['/.uai/system-profile.uai','/agent-file-handoff/Improvement/','/docs/project-history/research-2026-12-09/report-index.json']:
 for method in ['GET','HEAD']: ck(get(rel,method)[0]==403,method+' restricted '+rel)
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']); page=browser.new_page();
 for loc in ['en-us','zh-cn','fr-fr','es-es']:
  path='/'+loc+'/tools/ai-memory-setup-url-builder/?operation=update&memory=none&loops=0&visibility=mixed'; _,body,_=get(path); root=BeautifulSoup(body,'html.parser').select_one('[data-memory-setup-url-builder]');page.set_content('<base href="https://uaix.org'+path+'">'+str(root));
  for script in ['assets/project-types/registry.js','assets/project-types/project-profile.js','assets/project-types/native-interface.js','assets/js/ai-memory-setup-url-builder.js']:page.add_script_tag(content=(R/script).read_text())
  page.wait_for_selector('[data-project-controls-state="ready"]',state='attached',timeout=12000); url=page.locator('[data-memory-setup-url]').input_value(); q=urllib.parse.parse_qs(urllib.parse.urlsplit(url).query); ck(q=={'operation':['update'],'memory':['none'],'loops':['0'],'visibility':['mixed']},loc+' hydrated sparse Update no added defaults')
 browser.close()
print('TOTAL',count)
