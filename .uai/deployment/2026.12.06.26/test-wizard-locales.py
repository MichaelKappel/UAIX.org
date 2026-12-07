from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlsplit
import urllib.request, mimetypes, sys, json
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[3]; BASE=__import__('os').environ.get('UAIX_TEST_BASE','http://127.0.0.1:18826'); out=R/'.uai/deployment/2026.12.06.26'; out.mkdir(exist_ok=True,parents=True)
# Offline Chromium browser fixture: every request is intercepted, populated by local Apache or checked-in asset. No external requests.
count=0
def ck(condition,label):
 global count
 assert condition,label
 count+=1; print('PASS',label,flush=True)
def route(req):
 u=urlsplit(req.request.url)
 if u.hostname not in ('wizard.test','uaix.org'):return req.abort()
 path=u.path
 if path.startswith('/assets/'):
  p=R/path.lstrip('/')
  if p.is_file():return req.fulfill(status=200,body=p.read_bytes(),content_type=mimetypes.guess_type(path)[0] or 'application/octet-stream')
 try:
  with urllib.request.urlopen(BASE+path+('?' + u.query if u.query else ''),timeout=6) as a:
   return req.fulfill(status=a.status,body=a.read(),content_type=a.headers.get('Content-Type','application/octet-stream'))
 except Exception as e:
  return req.abort()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--no-proxy-server'])
 for locale in ['en-us','fr-fr','es-es','zh-cn']:
  page=b.new_page(viewport={'width':1280,'height':800});page.route('**/*',route);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  # Navigation is blocked by environment policy; exercise exact server HTML, CSS and JS offline.
  html=urllib.request.urlopen(BASE+'/'+locale+'/tools/ai-memory-package-wizard/').read().decode()
  soup=BeautifulSoup(html,'html.parser'); root_html=soup.select_one('.uaix-memory-wizard'); data_url=root_html['data-wizard-client-payload-url']
  for el in soup.find_all('script'):el.decompose()
  for el in soup.find_all('link',rel='stylesheet'):el.decompose()
  page.set_content(str(soup));page.add_style_tag(content=(R/'assets/css/site.css').read_text());page.add_style_tag(content=(R/'assets/project-types/profile.css').read_text())
  page.evaluate('() => { history.replaceState = () => {}; history.pushState = () => {}; }')
  for f in ['advanced-persona-validator.js','../project-types/registry.js','../project-types/project-profile.js','../project-types/book-workspace.js','../project-types/book-ui.js','../project-types/native-interface.js']:
   page.evaluate((R/'assets/js'/f).read_text())
  pool=json.loads((R/'assets/js/ai-memory-wizard-strings.json').read_text()); catalog=json.loads(urllib.request.urlopen(BASE+data_url).read())
  page.evaluate('(data)=>{window.__uaixMemoryWizardStrings=Object.freeze(data.strings);const f={};window.__uaixMemoryWizardModuleRegistry={register:(id,fn)=>f[id]=fn,snapshot:()=>Object.freeze({...f})}}',pool)
  bundles={x['id']:json.loads((R/'.uaix-runtime/data/api/prebuilt'/('ai-memory-package-wizard.bundle.'+x['id']+'.json')).read_text()) for x in catalog['payload']['bundles']}
  page.evaluate('data=>{window.UAIXHttp={requestJson: async url => JSON.parse(JSON.stringify(url.includes("/bundles/")?data.bundles[url.split("/bundles/")[1].split("?")[0]]:data.catalog))}}',{'catalog':catalog,'bundles':bundles})
  for f in ['controller','model','renderer','validation','persistence','url-state','exporters','persona-exporters','package']:
   page.evaluate((R/'assets/js/memory-wizard'/f'{f}.js').read_text())
  page.evaluate((R/'assets/js/ai-memory-wizard-core.js').read_text())
  root=page.locator('.uaix-memory-wizard');root.locator('[data-wizard-step="1"]').wait_for(state='visible',timeout=15000)
  page.wait_for_function("document.querySelector('.uaix-memory-wizard').dataset.wizardCatalogState==='ready'",timeout=20000)
  def check(name):return root.locator('[data-wizard-check="'+name+'"]')
  def field(name):return root.locator('[data-wizard-field="'+name+'"]')
  def step(n):
   root.locator('.uaix-memory-wizard__progress button').nth(n-1).click();root.locator('[data-wizard-step="'+str(n)+'"]').wait_for(state='visible',timeout=10000)
  ck(root.get_attribute('data-wizard-ux-ready')=='true',locale+' actual renderer initialized')
  step(2);ck(not check('include_persona_safety_overlay').is_visible(),locale+' persona controls inapplicable by default')
  field('package_target').select_option('chatbot-personality-pack');ck(check('include_persona_safety_overlay').is_visible(),locale+' persona controls available when selected')
  ck(check('include_persona_safety_overlay').bounding_box()['width']<=24,locale+' native compact checkbox')
  ck(not field('persona_package_required_authorities_json').is_visible(),locale+' advanced authority JSON collapsed')
  field('package_target').select_option('memory-only-starter');field('target_environment').select_option('repository')
  step(3);field('memory_architecture').select_option('uai-plus-llm-wiki');step(7)
  wiki=root.locator('.uaix-memory-wizard__advanced--wiki');ck(wiki.is_visible(),locale+' selected Wiki visible');wiki.locator('summary').click();ck(check('include_llm_wiki_plan').is_checked() and check('include_llm_wiki_plan').is_disabled(),locale+' selected Wiki required choice is locked')
  # Fresh MATM selection in same fixture, preserve previously selected Wiki state rather than silently clear a choice.
  step(3);field('memory_architecture').select_option('uai-plus-matm');step(7);ck(root.locator('.uaix-memory-wizard__advanced--matm').is_visible(),locale+' selected MATM panel visible')
  step(5);ck(root.locator('.uaix-memory-wizard__fixed-rule').count()==3,locale+' required credential statements not editable checkboxes')
  ck(not errors,locale+' no uncaught browser errors');page.close()
 print('TOTAL',count,flush=True);b.close()
