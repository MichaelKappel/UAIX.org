from pathlib import Path
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from urllib.parse import urlsplit
import urllib.request, mimetypes, json
R=Path('/mnt/data/uaix-builder-restored-release');P=R/'.uai/deployment/2026.12.06.28';B='http://127.0.0.1:18828';count=0

def ck(ok,name):
 global count
 assert ok,name
 count+=1;print('PASS',name,flush=True)
def route(r):
 path=urlsplit(r.request.url).path;f=R/path.lstrip('/')
 if path.startswith('/assets/') and f.is_file():return r.fulfill(status=200,body=f.read_bytes(),content_type=mimetypes.guess_type(path)[0] or 'application/octet-stream')
 r.abort()
def load(page,locale='en-us'):
 html=urllib.request.urlopen(B+'/'+locale+'/tools/ai-memory-setup-url-builder/').read().decode();s=BeautifulSoup(html,'html.parser');scripts=[x['src'].split('?')[0] for x in s.select('script[src]') if x['src'].startswith('/assets/') and 'navigation.js' not in x['src']]
 for el in s.find_all('script'):el.decompose()
 for el in s.find_all('link',rel='stylesheet'):el.decompose()
 s.head.insert(0,s.new_tag('base',href='https://uaix.org/'+locale+'/tools/ai-memory-setup-url-builder/'))
 page.set_content(str(s));page.add_style_tag(content=(R/'assets/css/site.css').read_text());page.add_style_tag(content=(R/'assets/project-types/profile.css').read_text())
 for f in scripts:page.evaluate((R/f.lstrip('/')).read_text())
 root=page.locator('[data-memory-setup-url-builder]');root.locator('[data-project-controls-state="ready"]').wait_for();return root
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--no-proxy-server']);page=b.new_page(viewport={'width':1354,'height':900});page.route('**/*',route);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 for locale in ['en-us','fr-fr','es-es','zh-cn']:
  root=load(page,locale);primary=root.locator('[data-project-primary]');url=root.locator('[data-memory-setup-url]');prompt=root.locator('[data-memory-setup-prompt]');
  ck(root.locator('input[type=radio][data-memory-url-memory]:visible').count()==6,locale+' six original visible radios');ck(root.locator('input[type=checkbox][data-memory-url-feature]:visible').count()==5,locale+' five original visible checkboxes');ck(root.locator('[data-memory-prompt-mode]:visible').count()==2,locale+' two original intent radios');ck(url.is_visible() and prompt.is_visible(),locale+' visible URL and prompt');ck(root.locator('[data-memory-copy-setup-prompt]').is_enabled(),locale+' copy enabled');ck(page.locator('.section-sidebar').count()>0,locale+' existing sidebar restored');ck(root.locator('input[type=file]').count()==0 and root.locator('.uaix-book-workspace').count()==0,locale+' no uploads or embedded workspace');ck(not root.locator('[data-simple-book-link]').is_visible() and not root.locator('[data-simple-custom]').is_visible() and not root.locator('[data-project-additional]').is_visible(),locale+' default compact options');ck('loops=1' in url.input_value(),locale+' loops default');ck('Maintain compact current memory' in prompt.input_value(),locale+' selective retention prompt');
  if locale=='en-us':
   root.screenshot(path=str(P/'builder-desktop.png'));primary.select_option('software');ck('project=software' in url.input_value() and 'Book project:' not in prompt.input_value() and not root.locator('[data-simple-book-link]').is_visible(),'software prompt no book guidance');primary.select_option('book');ck('project=book' in url.input_value() and 'Book project:' in prompt.input_value() and root.locator('[data-simple-book-link]').is_visible(),'book prompt and conditional link');primary.select_option('custom');root.locator('[data-project-custom]').fill('Private synthetic project');ck('Private synthetic project' in prompt.input_value() and 'Private synthetic project' not in url.input_value(),'custom local only');primary.select_option('');ck('Private synthetic project' not in prompt.input_value(),'custom removed when deselected');
   for mid in ['none','docs-folder','project-wiki','llmwiki-llmwikis','matm-memoryendpoints','matm']:
    inp=root.locator('[data-memory-url-memory="'+mid+'"]');inp.check();v=inp.get_attribute('value');ck(('memory='+v in url.input_value()) if v else 'memory=' not in url.input_value(),'original memory '+mid)
   root.locator('[data-memory-url-memory="none"]').check();before=url.input_value();root.locator('[data-memory-prompt-mode="update"]').check();ck(url.input_value()==before,'intent does not change URL');root.locator('[data-memory-url-feature="multi-agent"]').check();ck(root.locator('[data-simple-existing-tools]').is_visible(),'Update and Multi-Agent links');root.locator('[data-memory-prompt-mode="create"]').check();ck(not root.locator('[data-simple-existing-tools]').is_visible(),'Create role-neutral');
   page.evaluate('Object.defineProperty(navigator,"clipboard",{configurable:true,value:{writeText:async t=>{window.copied=t}}})');root.locator('[data-memory-copy-setup-prompt]').click();ck(page.evaluate('window.copied')==prompt.input_value(),'copy prompt exact (stub)');root.locator('[data-memory-copy-setup-url]').click();ck(page.evaluate('window.copied')==url.input_value(),'copy URL exact (stub)')
 page.set_viewport_size({'width':390,'height':844});root=load(page);ck(root.evaluate('e=>e.scrollWidth <= e.clientWidth+2'),'mobile form no horizontal overflow');root.screenshot(path=str(P/'builder-mobile.png'));ck(not errors,'no browser script errors');b.close()
print('TOTAL',count)
