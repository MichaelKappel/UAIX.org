from pathlib import Path
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from urllib.parse import urlsplit
import urllib.request,mimetypes,json
R=Path('/mnt/data/uaix-autonomous-setup-release');P=R/'.uai/deployment/2026.12.06.30';B='http://127.0.0.1:18830';count=0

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
 for locale in ['en-us','fr-fr','es-es','zh-cn']:
  root=load(page,locale);primary=root.locator('[data-project-primary]');url=root.locator('[data-memory-setup-url]');prompt=root.locator('[data-memory-setup-prompt]');gate=root.locator('[data-project-gated-controls]')
  ck(primary.input_value()=='' and not gate.is_visible(),locale+' initial selection required');ck(not root.locator('[data-simple-project-more]').is_visible(),locale+' more options hidden');ck(url.input_value()=='' and prompt.input_value()=='',locale+' no stale outputs');ck(root.locator('[data-memory-copy-setup-prompt]').is_disabled() and root.locator('[data-memory-copy-setup-url]').is_disabled(),locale+' copy disabled');ck(root.locator('[data-memory-open-wizard]').get_attribute('href') is None,locale+' no inactive wizard link');ck(not root.locator('[data-simple-book-link]').is_visible() and not root.locator('[data-simple-custom]').is_visible(),locale+' no irrelevant options');ck(page.locator('.section-sidebar').count()>0,locale+' original sidebar');ck(root.locator('input[type=file]').count()==0,locale+' no uploads')
  if locale=='en-us':root.screenshot(path=str(P/'builder-initial.png'))
  primary.select_option('software');ck(gate.is_visible() and root.locator('input[type=radio][data-memory-url-memory]:visible').count()==6,locale+' original memory grid');ck(root.locator('input[type=checkbox][data-memory-url-feature]:visible').count()==4,locale+' relevant behavior grid');ck(root.locator('[data-memory-prompt-mode]:visible').count()==2 and url.is_visible() and prompt.is_visible(),locale+' original intent and outputs');ck('project=software' in url.input_value() and 'Book project:' not in prompt.input_value(),locale+' software prompt');ck(not root.locator('[data-simple-book-link]').is_visible(),locale+' book link hidden');ck('loops=1' in url.input_value() and root.locator('[data-memory-copy-setup-prompt]').is_enabled(),locale+' default loop and copy');
  if locale=='en-us':root.screenshot(path=str(P/'builder-selected.png'))
  primary.select_option('book');ck('project=book' in url.input_value() and 'Book project:' in prompt.input_value() and root.locator('[data-simple-book-link]').is_visible(),locale+' book guidance and link');root.locator('[data-memory-url-feature="advanced-persona"]').check();ck(root.locator('[data-simple-overlay]').is_visible(),locale+' persona overlay revealed');root.locator('[data-memory-url-feature="persona-safety-overlay"]').check();ck('persona-safety-overlay=1' in url.input_value(),locale+' overlay selected');root.locator('[data-memory-url-feature="advanced-persona"]').uncheck();ck(not root.locator('[data-simple-overlay]').is_visible() and 'persona-safety-overlay=' not in url.input_value(),locale+' overlay cleared with parent');primary.select_option('');ck(not gate.is_visible() and url.input_value()=='' and prompt.input_value()=='',locale+' reset hides and clears');primary.select_option('__discover__');ck(gate.is_visible() and 'project=' not in url.input_value() and 'Book project:' not in prompt.input_value() and not root.locator('[data-simple-project-more]').is_visible(),locale+' explicit agent discovery option');
  if locale=='en-us':
   primary.select_option('custom');root.locator('[data-project-custom]').fill('Private synthetic project');ck('Private synthetic project' in prompt.input_value() and 'Private synthetic project' not in url.input_value(),'custom local only');primary.select_option('software');ck('Private synthetic project' not in prompt.input_value(),'custom removed when deselected');
   for mid in ['none','docs-folder','project-wiki','llmwiki-llmwikis','matm-memoryendpoints','matm']:
    inp=root.locator('[data-memory-url-memory="'+mid+'"]');inp.check();v=inp.get_attribute('value');ck(('memory='+v in url.input_value()) if v else 'memory=' not in url.input_value(),'original memory '+mid)
   root.locator('[data-memory-url-memory="none"]').check();before=url.input_value();root.locator('[data-memory-prompt-mode="update"]').check();ck(url.input_value()==before,'intent does not change URL');root.locator('[data-memory-url-feature="multi-agent"]').check();ck(root.locator('[data-simple-existing-tools]').is_visible(),'Update and Multi-Agent links');root.locator('[data-memory-prompt-mode="create"]').check();ck(not root.locator('[data-simple-existing-tools]').is_visible(),'Create role-neutral');
   page.evaluate('Object.defineProperty(navigator,"clipboard",{configurable:true,value:{writeText:async t=>{window.copied=t}}})');root.locator('[data-memory-copy-setup-prompt]').click();ck(page.evaluate('window.copied')==prompt.input_value(),'copy prompt exact (stub)');root.locator('[data-memory-copy-setup-url]').click();ck(page.evaluate('window.copied')==url.input_value(),'copy URL exact (stub)');
   for t in json.loads((R/'assets/project-types/project-types.json').read_text())['types']:
    primary.select_option(t['id']);ck(gate.is_visible() and 'project='+t['id'] in url.input_value() and t['label'] in prompt.input_value(),'catalog type '+t['id'])
 root=load(page,q='?project=book&code=no&memory=docs-folder&multi-agent=1');ck(root.locator('[data-project-gated-controls]').is_visible() and 'project=book' in root.locator('[data-memory-setup-url]').input_value() and 'memory=docs-folder' in root.locator('[data-memory-setup-url]').input_value(),'valid deep link reveals selected options');root=load(page,q='?project=invalid');ck(not root.locator('[data-project-gated-controls]').is_visible(),'invalid project deep link remains gated');root=load(page,fail=True);ck(not root.locator('[data-project-gated-controls]').is_visible() and root.locator('[data-project-init-warning]').is_visible(),'script failure closed with visible warning');
 page.set_viewport_size({'width':390,'height':844});root=load(page);root.screenshot(path=str(P/'builder-mobile-initial.png'));root.locator('[data-project-primary]').select_option('book');ck(root.evaluate('e=>e.scrollWidth <= e.clientWidth+2'),'mobile form no horizontal overflow');root.screenshot(path=str(P/'builder-mobile-selected.png'));ck(not errors,'no browser script errors');b.close()
print('TOTAL',count)
