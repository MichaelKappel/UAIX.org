from pathlib import Path
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from urllib.parse import urlsplit
import urllib.request,mimetypes,json
R=Path('/mnt/data/uaix-unified-builder-release');P=R/'.uai/deployment/2026.12.06.31';B='http://127.0.0.1:18831';count=0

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
  root=load(page,locale);primary=root.locator('[data-project-primary]');url=root.locator('[data-memory-setup-url]');prompt=root.locator('[data-memory-setup-prompt]');gate=root.locator('[data-project-gated-controls]');roles=root.locator('[data-setup-roles]');role=root.locator('[data-setup-role]');multi=root.locator('[data-memory-url-feature="multi-agent"]');update=root.locator('[data-memory-prompt-mode="update"]');create=root.locator('[data-memory-prompt-mode="create"]')
  ck(root.evaluate('e=>e.querySelector("[data-memory-prompt-mode]").compareDocumentPosition(e.querySelector("[data-project-primary]")) & Node.DOCUMENT_POSITION_FOLLOWING'),locale+' intent first');ck(create.is_checked() and primary.input_value()=='' and not gate.is_visible(),locale+' defaults and output gate');ck(root.locator('[data-memory-url-memory]:visible').count()==6 and root.locator('[data-memory-url-feature]:visible').count()==4,locale+' shared controls always visible');ck(not roles.is_visible() and role.is_disabled(),locale+' no roles without Multi-Agent');ck(root.locator('a[href*="book-workspace"]').count()==0,locale+' no book detour');ck(root.locator('[data-agent-setup-entry] a[href="/agent-setup.txt"]').is_visible(),locale+' direct agent entry');ck(root.locator('input[type=file]').count()==0,locale+' no uploads');
  if locale=='en-us':root.screenshot(path=str(P/'initial.png'))
  primary.select_option('book');ck('Book project:' in prompt.input_value() and 'project=book' in url.input_value(),locale+' book guidance same page');ck(not roles.is_visible(),locale+' book has no roles until Multi-Agent');multi.check();ck(roles.is_visible() and role.locator('option[value="book.author"]').count()==1 and role.locator('option[value="software.developer"]').count()==0,locale+' book roles filtered');role.select_option('book.author');before=url.input_value();ck('Requested role guidance: book.author' in prompt.input_value() and 'Complete and verify ordinary role-neutral Create first' in prompt.input_value() and 'book.author' not in before,locale+' Create subsequent role advisory only');update.check();ck(url.input_value()==before and 'Verify the existing project and its approved Multi-Agent configuration first' in prompt.input_value(),locale+' Update changes guidance not URL');
  if locale=='en-us':root.screenshot(path=str(P/'book-update.png'))
  primary.select_option('software');ck(role.input_value()=='' and role.locator('option[value="software.developer"]').count()==1 and role.locator('option[value="book.author"]').count()==0 and 'Requested role guidance: book.author' not in prompt.input_value(),locale+' switch clears incompatible role');role.select_option('software.developer');multi.uncheck();ck(not roles.is_visible() and role.input_value()=='' and 'Requested role guidance:' not in prompt.input_value(),locale+' disabling multi clears role');multi.check();role.select_option('__custom__');root.locator('[data-setup-custom-role]').fill('Private synthetic role');ck('Private synthetic role' in prompt.input_value() and 'Private synthetic role' not in url.input_value(),locale+' custom stays local');multi.uncheck();ck(root.locator('[data-setup-custom-role]').input_value()=='' and 'Private synthetic role' not in prompt.input_value(),locale+' clear custom');
  if locale=='en-us':
   multi.check();
   for t in types:
    primary.select_option(t['id']);actual=role.locator('option[data-role-option]').evaluate_all('els=>els.map(e=>e.value)');ck(set(actual)==set(catalog['projectRoleIds'][t['id']]) and len(actual)>=6 and 'project='+t['id'] in url.input_value(), 'catalog type '+t['id']);
   primary.select_option('book');root.locator('[data-simple-project-more] summary').click();root.locator('[data-project-additional]').select_option(['software']);ck(role.locator('option[value="software.developer"]').count()==1 and role.locator('option[value="book.author"]').count()==1,'combined project role union');root.locator('[data-project-additional]').select_option([]);ck(role.locator('option[value="software.developer"]').count()==0,'remove secondary roles');
   for mid in ['none','docs-folder','project-wiki','llmwiki-llmwikis','matm-memoryendpoints','matm']:
    inp=root.locator('[data-memory-url-memory="'+mid+'"]');inp.check();v=inp.get_attribute('value');ck(('memory='+v in url.input_value()) if v else 'memory=' not in url.input_value(),'original memory '+mid)
   root.locator('[data-memory-url-feature="advanced-persona"]').check();ck(root.locator('[data-simple-overlay]').is_visible(),'persona overlay visible');root.locator('[data-memory-url-feature="persona-safety-overlay"]').check();ck('persona-safety-overlay=1' in url.input_value(),'overlay URL');root.locator('[data-memory-url-feature="advanced-persona"]').uncheck();ck(not root.locator('[data-simple-overlay]').is_visible() and 'persona-safety-overlay=' not in url.input_value(),'overlay cleared');
   page.evaluate('Object.defineProperty(navigator,"clipboard",{configurable:true,value:{writeText:async t=>{window.copied=t}}})');root.locator('[data-memory-copy-setup-prompt]').click();ck(page.evaluate('window.copied')==prompt.input_value(),'copy prompt exact (stub)');root.locator('[data-memory-copy-setup-url]').click();ck(page.evaluate('window.copied')==url.input_value(),'copy URL exact (stub)')
  primary.select_option('');ck(not gate.is_visible() and url.input_value()=='' and prompt.input_value()=='' and root.locator('[data-memory-url-memory]:visible').count()==6,locale+' reset outputs only');primary.select_option('__discover__');ck(gate.is_visible() and 'project=' not in url.input_value(),locale+' agent discovery option');
 root=load(page,q='?project=book&code=no&memory=docs-folder&multi-agent=1');ck(root.locator('[data-setup-roles]').is_visible() and 'memory=docs-folder' in root.locator('[data-memory-setup-url]').input_value(),'deep link');root=load(page,fail=True);ck(not root.locator('[data-project-gated-controls]').is_visible() and root.locator('[data-project-init-warning]').is_visible(),'failure closed');
 page.set_viewport_size({'width':390,'height':844});root=load(page);root.locator('[data-project-primary]').select_option('book');root.locator('[data-memory-url-feature="multi-agent"]').check();ck(root.evaluate('e=>e.scrollWidth <= e.clientWidth+2'),'mobile no overflow');root.screenshot(path=str(P/'mobile.png'));ck(not errors,'no browser errors');b.close()
print('TOTAL',count)
