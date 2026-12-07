from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import json, urllib.request, urllib.parse
R=Path('/tmp/ua48');base='http://127.0.0.1:8881'; builder='/tools/ai-memory-setup-url-builder/'
ops={'create':'ai-memory-package-wizard/','add-agent-type':'add-agent-type.txt','add-project-type':'add-project-type.txt','update':'update.txt','restore-from-handoff':'open-project.txt','reinforce-and-clean-for-pre-handoff':'finish-project.txt'}
def ok(n,c):assert c,n;print('PASS '+n,flush=True)
def get(path):return urllib.request.urlopen(base+path).read().decode()
for loc in ['en-us','fr-fr','es-es','zh-cn']:
 s=BeautifulSoup(get('/'+loc+builder),'html.parser');root=s.select_one('[data-memory-setup-url-builder]');ok(loc+' six operations',set(x['data-memory-prompt-mode'] for x in root.select('[data-memory-prompt-mode]'))==set(ops));ok(loc+' one URL and one prompt action',len(root.select('[data-memory-copy-setup-url]'))==len(root.select('[data-memory-copy-setup-prompt]'))==1 and root.select_one('[data-memory-setup-url]').find_parent('details') is None);ok(loc+' discovery and loops defaults',root.select_one('[data-project-primary] option[selected]')['value']=='__discover__' and root.select_one('[data-memory-url-feature="loops"]').has_attr('checked'))
for path,qs in [('/en-us/tools/ai-memory-package-wizard/','?loops=1'),('/en-us/tools/ai-memory-package-wizard/','?memory=docs-folder&multi-agent=1&loops=0&project=book&code=no'),('/zh-cn/tools/ai-memory-package-wizard/','?project=book&code=no&loops=0'),('/en-us/tools/ai-memory-package-wizard/','?loops=bad&project=bad&private=SECRET')]:
 s=BeautifulSoup(get(path+qs),'html.parser');x=json.loads(s.select_one('[data-agent-url-only-entry]').string);ok('server rendered URL selection '+qs,x['urlOnlySupported'] and x['fullPromptOptional'] and ('SECRET' not in json.dumps(x)) and (bool(x['invalidParameters'])==('bad' in qs)) and x['features']['loops']==('loops=1' in qs) and (x['projectTypes']==['book'] if 'project=book' in qs else not x['projectTypes']))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page();err=[];page.on('pageerror',lambda e:err.append(str(e)))
 def load(q=''):
  root=BeautifulSoup(get('/en-us'+builder+q),'html.parser').select_one('[data-memory-setup-url-builder]')
  page.set_content('<base href="https://uaix.org/en-us/tools/ai-memory-setup-url-builder/">'+str(root))
  for script in ['assets/project-types/registry.js','assets/project-types/project-profile.js','assets/project-types/native-interface.js','assets/js/ai-memory-setup-url-builder.js']:page.add_script_tag(content=(R/script).read_text())
  page.wait_for_selector('[data-project-controls-state="ready"]',timeout=8000,state='attached')
 load()
 prompt=lambda:page.locator('[data-memory-setup-prompt]').input_value();url=lambda:page.locator('[data-memory-setup-url]').input_value();
 page.evaluate('''Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async t=>{window.__copied=t;}}})''')
 cases=[]
 def capture(name,op):cases.append({"case":name,"operation":op,"url":url(),"prompt":prompt()})
 for op,suffix in ops.items():
  page.locator('[data-memory-prompt-mode="'+op+'"]').check()
  ok(op+' visible URL and full prompt',page.locator('[data-memory-setup-url]').is_visible() and page.locator('[data-memory-setup-prompt]').is_visible() and page.locator('[data-memory-copy-setup-url]').is_enabled() and page.locator('[data-memory-copy-setup-prompt]').is_enabled() and suffix in url() and url() in prompt() and len(prompt())>500)
  page.locator('[data-memory-copy-setup-url]').click();ok(op+' copy URL only',page.evaluate('window.__copied')==url())
  page.locator('[data-memory-copy-setup-prompt]').click();ok(op+' copy full prompt',page.evaluate('window.__copied')==prompt())
  if op.startswith('restore') or op.startswith('reinforce'):ok(op+' handoff-only controls and guidance',page.locator('[data-handoff-only]').is_visible() and not page.locator('[data-create-only]').is_visible() and not page.locator('[data-update-only]').is_visible() and ('read-only' in prompt().lower() if op.startswith('restore') else 'CLEAN AND RECONCILE' in prompt()))
  capture(op,op)
  if op!='create':
   target=urllib.parse.urlsplit(url());txt=get(target.path+('?' +target.query if target.query else ''));ok(op+' direct guidance available',len(txt)>500 and ('<html' not in txt[:200].lower()))
 page.locator('[data-memory-prompt-mode="create"]').check();ok('default URL loops on','loops=1' in url());page.locator('[data-memory-url-feature="loops"]').uncheck();page.locator('[data-project-primary]').select_option('book');page.locator('[data-memory-url-feature="multi-agent"]').check();ok('changed create options encoded',all(v in url() for v in ['loops=0','project=book','multi-agent=1']) and url() in prompt())
 capture('create-configured','create')
 page.locator('[data-memory-prompt-mode="add-agent-type"]').check();page.locator('[data-add-agent-target]').fill('PRIVATE_AGENT');role=page.locator('[data-add-agent-role] option').nth(1).get_attribute('value');page.locator('[data-add-agent-role]').select_option(role);ok('catalog role encoded; target stays private','role='+role in url() and 'PRIVATE_AGENT' in prompt() and 'PRIVATE_AGENT' not in url())
 capture('add-agent-catalog','add-agent-type')
 page.locator('[data-add-agent-role]').select_option('__custom__');page.locator('[data-add-agent-custom]').fill('PRIVATE_ROLE');ok('custom role private text omitted and explicit sentinel retained','PRIVATE_ROLE' in prompt() and 'PRIVATE_ROLE' not in url() and 'role=__custom__' in url())
 capture('add-agent-custom','add-agent-type')
 page.locator('[data-memory-prompt-mode="add-project-type"]').check();page.locator('[data-add-project-type]').select_option('book');ok('add project public type encoded','project=book' in url() and url() in prompt());page.locator('[data-add-project-type]').select_option('custom');page.locator('[data-add-project-custom]').fill('PRIVATE_PROJECT');ok('custom description remains private','PRIVATE_PROJECT' in prompt() and 'PRIVATE_PROJECT' not in url())
 capture('add-project-custom','add-project-type')
 page.locator('[data-memory-prompt-mode="update"]').check();page.locator('[data-update-request]').fill('PRIVATE_REPAIR');ok('update notes remain private','PRIVATE_REPAIR' in prompt() and 'PRIVATE_REPAIR' not in url());ok('no page script errors',not err)
 capture('update-specific','update')
 Path(__file__).with_name('synthetic-generated-cases.json').write_text(json.dumps(cases,ensure_ascii=False,indent=2)+'\n')
 for op in ['restore-from-handoff','reinforce-and-clean-for-pre-handoff']:
  load('?operation='+op);ok('direct builder operation '+op,page.locator('[data-memory-prompt-mode="'+op+'"]').is_checked() and ops[op] in url())
 b.close()
