from pathlib import Path
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from urllib.parse import urlsplit
import urllib.request,mimetypes,json
R=Path('/mnt/data/uaix-four-operation-release');P=R/'.uai/deployment/2026.12.06.38';B='http://127.0.0.1:18838';count=0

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
 page.set_content(str(s),wait_until="domcontentloaded",timeout=10000);page.add_style_tag(content=(R/'assets/css/site.css').read_text());page.add_style_tag(content=(R/'assets/project-types/profile.css').read_text())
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
 root=load(page);a=root.locator('[data-memory-prompt-mode="add-agent-type"]');a.check();target=root.locator('[data-add-agent-target]');target.fill('Example agent');ck(target.evaluate('e=>getComputedStyle(e).backgroundColor')=='rgb(255, 255, 255)','light text field');ck(target.evaluate('e=>getComputedStyle(e).color')=='rgb(23, 51, 74)','readable text');root.locator('[data-add-agent-role]').select_option('book.author');root.screenshot(path=str(P/'add-agent-type-final.png'),timeout=8000);ck(root.locator('[data-memory-setup-url]').input_value().endswith('add-agent-type.txt'),'role URL');root.locator('[data-memory-prompt-mode="add-project-type"]').check();root.locator('[data-add-project-type]').select_option('software');root.screenshot(path=str(P/'add-project-type-final.png'),timeout=8000);ck(root.locator('[data-memory-setup-url]').input_value().endswith('add-project-type.txt'),'type URL');page.set_viewport_size({'width':390,'height':844});ck(root.evaluate('e=>e.scrollWidth <= e.clientWidth+2'),'mobile no overflow');root.screenshot(path=str(P/'mobile-add-project-final.png'),timeout=8000);ck(not errors,'no browser errors');b.close()
print('TOTAL',count)
