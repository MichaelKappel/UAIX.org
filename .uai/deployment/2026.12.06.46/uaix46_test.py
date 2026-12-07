from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import json
R=Path('/tmp/uaix46')
def ok(n,c):assert c,n;print('PASS '+n,flush=True)
for loc in ['en-us','fr-fr','es-es','zh-cn']:
 s=BeautifulSoup(Path('/tmp/uaix46-'+loc+'.html').read_text(),'html.parser');root=s.select_one('[data-memory-setup-url-builder]');ok(loc+' one generated prompt action',len(root.select('[data-memory-copy-setup-prompt]'))==1 and not root.select('[data-memory-copy-setup-url],[data-agent-setup-entry],[data-session-handoff-links]'));ok(loc+' default discovery and loops checked',root.select_one('[data-project-primary] option[selected]')['value']=='__discover__' and root.select_one('[data-memory-url-feature="loops"]').has_attr('checked'));ok(loc+' references collapsed and no direct guidance links',not root.select_one('[data-setup-url-reference]').has_attr('open') and not any('agent-setup' in a.get('href','') or 'session-handoff' in a.get('href','') for a in root.select('a')))
root=BeautifulSoup(Path('/tmp/uaix46-en-us.html').read_text(),'html.parser').select_one('[data-memory-setup-url-builder]')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page();err=[];page.on('pageerror',lambda e:err.append(str(e)))
 page.set_content('<base href="https://uaix.org/en-us/tools/ai-memory-setup-url-builder/">'+str(root));
 for s in ['assets/project-types/registry.js','assets/project-types/project-profile.js','assets/project-types/native-interface.js','assets/js/ai-memory-setup-url-builder.js']:page.add_script_tag(content=(R/s).read_text())
 page.wait_for_selector('[data-project-controls-state="ready"]',timeout=4000)
 prompt=lambda:page.locator('[data-memory-setup-prompt]').input_value()
 url=lambda:page.locator('[data-memory-setup-url]').input_value()
 ok('default prompt copy enabled',page.locator('[data-memory-copy-setup-prompt]').is_enabled() and len(prompt())>1000)
 ok('default URL loops on',url().endswith('?loops=1') and url() in prompt())
 ok('explicit feature states and reference guidance',all(t in prompt() for t in ['loops=1','file-handoff=0','multi-agent=0','https://uaix.org/agent-setup.txt','https://uaix.org/memory-setup-contract.json']))
 page.locator('[data-memory-url-feature="loops"]').uncheck();ok('one-shot prompt changes',url().endswith('?loops=0') and 'loops=0' in prompt())
 page.locator('[data-project-primary]').select_option('book');ok('project selection included', 'project=book' in url() and 'Book project:' in prompt())
 page.locator('[data-memory-url-feature="multi-agent"]').check();ok('multi-agent option included', 'multi-agent=1' in url() and 'multi-agent=1' in prompt())
 page.locator('[data-memory-prompt-mode="update"]').check();page.locator('[data-update-request]').fill('Repair stale records');ok('update prompt includes selected scope and hides reference URL','Repair stale records' in prompt() and 'https://uaix.org/assets/agent-setup-guidance/update.txt' in prompt() and not page.locator('[data-setup-url-reference]').is_visible())
 page.locator('[data-memory-prompt-mode="add-agent-type"]').check();page.locator('[data-add-agent-target]').fill('Agent A');ok('add-agent prompt includes target and correct link','Agent A' in prompt() and 'add-agent-type.txt' in prompt())
 page.locator('[data-memory-prompt-mode="add-project-type"]').check();page.locator('[data-add-project-type]').select_option('book');ok('add-project prompt includes type and correct link','Requested additional project type: book' in prompt() and 'add-project-type.txt' in prompt())
 page.locator('[data-memory-prompt-mode="create"]').check();ok('return to create preserves changes','project=book' in url() and 'loops=0' in url() and 'multi-agent=1' in url())
 page.evaluate('''Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async t=>{window.__copied=t;}}})''');page.locator('[data-memory-copy-setup-prompt]').click();ok('copy action copies complete current prompt',page.evaluate('window.__copied')==prompt())
 ok('no script errors',not err);b.close()
