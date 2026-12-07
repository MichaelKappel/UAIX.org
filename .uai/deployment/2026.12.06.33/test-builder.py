from pathlib import Path
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from urllib.parse import urlsplit
import urllib.request,mimetypes,json
R=Path('/mnt/data/uaix-repair-evidence-release');P=R/'.uai/deployment/2026.12.06.33';B='http://127.0.0.1:18833';count=0

def ck(ok,name):
 global count
 assert ok,name
 count+=1;print('PASS',name,flush=True)
def route(r):
 path=urlsplit(r.request.url).path;f=R/path.lstrip('/')
 if path.startswith('/assets/') and f.is_file():return r.fulfill(status=200,body=f.read_bytes(),content_type=mimetypes.guess_type(path)[0] or 'application/octet-stream')
 r.abort()
def load(page,locale='en-us',q='',fail=False):
 path='/'+locale+'/tools/ai-memory-setup-url-builder/'+q
 html=urllib.request.urlopen(B+path).read().decode();s=BeautifulSoup(html,'html.parser');scripts=[x['src'].split('?')[0] for x in s.select('script[src]') if x['src'].startswith('/assets/') and 'navigation.js' not in x['src']]
 for el in s.find_all('script'):el.decompose()
 for el in s.find_all('link',rel='stylesheet'):el.decompose()
 s.head.insert(0,s.new_tag('base',href='https://uaix.org/'+locale+'/tools/ai-memory-setup-url-builder/'))
 page.set_content(str(s));page.add_style_tag(content=(R/'assets/css/site.css').read_text());page.add_style_tag(content=(R/'assets/project-types/profile.css').read_text())
 if not fail:
  for f in scripts:
   script=(R/f.lstrip('/')).read_text()
   # Query-string fixtures only: browser navigation is blocked by environment.
   if q:script=script.replace('window.location.search',json.dumps(q)).replace('location.search',json.dumps(q))
   page.evaluate(script)
 root=page.locator('[data-memory-setup-url-builder]')
 if not fail:root.locator('[data-project-controls-state="ready"]').wait_for()
 return root
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--no-proxy-server']);page=b.new_page(viewport={'width':1354,'height':900});page.route('**/*',route);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 catalog=json.loads((R/'assets/project-types/role-options.json').read_text());types=json.loads((R/'assets/project-types/project-types.json').read_text())['types']
 for locale in ['en-us','fr-fr','es-es','zh-cn']:
  root=load(page,locale);primary=root.locator('[data-project-primary]');url=root.locator('[data-memory-setup-url]');prompt=root.locator('[data-memory-setup-prompt]');gate=root.locator('[data-project-gated-controls]');roles=root.locator('[data-setup-roles]');role=root.locator('[data-setup-role]');multi=root.locator('[data-memory-url-feature="multi-agent"]');update=root.locator('[data-memory-prompt-mode="update"]');create=root.locator('[data-memory-prompt-mode="create"]');change=root.locator('[data-update-request]')
  ck(root.locator('[data-project-additional]').count()==0 and primary.count()==1 and primary.get_attribute('multiple') is None,locale+' exactly one project selector');ck(create.is_checked() and primary.input_value()=='' and not gate.is_visible(),locale+' Create defaults');ck(root.locator('[data-memory-url-memory]:visible').count()==6 and root.locator('[data-memory-url-feature]:visible').count()==4,locale+' original Create controls');ck(not roles.is_visible() and role.is_disabled(),locale+' no roles without Multi-Agent');ck(root.locator('a[href*="book-workspace"]').count()==0,locale+' no book detour');ck(root.locator('[data-agent-setup-entry] a[href="/agent-setup.txt"]').is_visible(),locale+' direct agent entry');ck(root.locator('input[type=file]').count()==0,locale+' no upload');ck(not change.is_visible(),locale+' no Update field in Create')
  # Update must work even when no project has been selected.
  update.check();ck(gate.is_visible() and not primary.is_visible() and primary.is_disabled(),locale+' Update immediate no type');ck(change.is_visible() and change.is_enabled(),locale+' optional Update request');ck(root.locator('[data-create-only] input:visible,[data-create-only] select:visible').count()==0,locale+' no Create settings in Update');ck(root.locator('[data-create-only] input:enabled,[data-create-only] select:enabled').count()==0,locale+' no enabled hidden settings');ck(url.input_value()=='https://uaix.org/assets/agent-setup-guidance/update.txt' and not root.locator('[data-memory-open-wizard]').is_visible(),locale+' entry URL not guessed configuration');ck('No configuration change requested.' in prompt.input_value() and 'Recover the exact existing canonical setup/update URL' in prompt.input_value() and 'if Multi-Agent is enabled in actual project memory' in prompt.input_value(),locale+' preservation prompt');
  contract=json.loads((R/'memory-setup-contract.json').read_text());ck(all(step in prompt.input_value() for step in contract['workflows']['update']),locale+' full canonical repair steps');ck(all(term in prompt.input_value() for term in ['Directly enumerate','owning memory','next-recursive-prompt','Loops was explicitly disabled','section links','fresh pickup']),locale+' repair loop/report coverage')
  if locale=='en-us':root.screenshot(path=str(P/'update.png'))
  change.fill('Add a private synthetic QA role only if collaboration is enabled.');ck('Add a private synthetic QA role' in prompt.input_value() and 'synthetic' not in url.input_value(),locale+' explicit change request local only');create.check();ck(not change.is_visible() and not gate.is_visible(),locale+' switch back no Update request leakage');primary.select_option('book');ck('Book project:' in prompt.input_value() and 'project=book' in url.input_value() and 'synthetic QA role' not in prompt.input_value(),locale+' Book selected');multi.check();ck(roles.is_visible() and role.locator('option[value="book.author"]').count()==1 and role.locator('option[value="software.developer"]').count()==0,locale+' roles filtered');role.select_option('book.author');ck('Requested role guidance: book.author' in prompt.input_value() and 'Complete and verify ordinary role-neutral Create first' in prompt.input_value() and 'book.author' not in url.input_value(),locale+' subsequent role advisory');
  if locale=='en-us':root.screenshot(path=str(P/'create.png'))
  root.locator('[data-memory-url-memory="matm"]').check();root.locator('[data-memory-url-feature="advanced-persona"]').check();root.locator('[data-memory-url-feature="persona-safety-overlay"]').check();change_before=change.input_value();update.check();ck(not roles.is_visible() and role.input_value()=='' and not primary.is_visible(),locale+' stale role cleared');ck('matm' not in url.input_value().lower() and 'project=' not in url.input_value() and 'Requested role guidance:' not in prompt.input_value() and 'Book project:' not in prompt.input_value(),locale+' stale Create choices not leaked');ck(change.input_value()==change_before,locale+' local update request preserved');change.fill('');ck('No configuration change requested.' in prompt.input_value(),locale+' blank request restores general maintenance');create.check();ck(primary.is_visible() and 'project=book' in url.input_value() and 'memory=matm' in url.input_value(),locale+' Create draft restored');primary.select_option('software');ck(role.locator('option[value="software.developer"]').count()==1 and role.locator('option[value="book.author"]').count()==0,locale+' software role options');multi.uncheck();ck(not roles.is_visible(),locale+' multi disabled');
  if locale=='en-us':
   multi.check()
   for t in types:
    primary.select_option(t['id']);actual=role.locator('option[data-role-option]').evaluate_all('els=>els.map(e=>e.value)');ck(set(actual)==set(catalog['projectRoleIds'][t['id']]) and 'project='+t['id'] in url.input_value() and '%2C' not in url.input_value(), 'single project '+t['id'])
   for mid in ['none','docs-folder','project-wiki','llmwiki-llmwikis','matm-memoryendpoints','matm']:
    inp=root.locator('[data-memory-url-memory="'+mid+'"]');inp.check();v=inp.get_attribute('value');ck(('memory='+v in url.input_value()) if v else 'memory=' not in url.input_value(),'original memory '+mid)
   page.evaluate('Object.defineProperty(navigator,"clipboard",{configurable:true,value:{writeText:async t=>{window.copied=t}}})');root.locator('[data-memory-copy-setup-prompt]').click();ck(page.evaluate('window.copied')==prompt.input_value(),'copy Create prompt exact (stub)');update.check();root.locator('[data-memory-copy-setup-prompt]').click();ck(page.evaluate('window.copied')==prompt.input_value(),'copy Update prompt exact (stub)');root.locator('[data-memory-copy-setup-url]').click();ck(page.evaluate('window.copied')==url.input_value(),'copy Update link exact (stub)');create.check()
  primary.select_option('');ck(not gate.is_visible() and url.input_value()=='' and prompt.input_value()=='',locale+' reset Create outputs');primary.select_option('__discover__');ck(gate.is_visible() and 'project=' not in url.input_value(),locale+' agent discovery option')
 root=load(page,q='?project=book,software&code=no&memory=docs-folder&multi-agent=1');ck(root.locator('[data-project-primary]').input_value()=='book' and 'project=book&' in root.locator('[data-memory-setup-url]').input_value() and 'software' not in root.locator('[data-memory-setup-url]').input_value(),'legacy human Create link uses single primary');root.locator('[data-memory-prompt-mode="update"]').check();ck('project=' not in root.locator('[data-memory-setup-url]').input_value(),'legacy Update recovers original stored URL');root=load(page,fail=True);ck(not root.locator('[data-project-gated-controls]').is_visible() and root.locator('[data-project-init-warning]').is_visible(),'failure closed');
 page.set_viewport_size({'width':390,'height':844});root=load(page);root.locator('[data-memory-prompt-mode="update"]').check();ck(root.evaluate('e=>e.scrollWidth <= e.clientWidth+2'),'mobile Update no overflow');root.screenshot(path=str(P/'mobile-update.png'));ck(not errors,'no browser errors');b.close()
print('TOTAL',count)
