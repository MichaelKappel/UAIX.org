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
 page=b.new_page(viewport={'width':1354,'height':900}); page.route('**/*',route); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)));page.on('console',lambda m: print('CONSOLE',m.text[:250],flush=True) if m.type=='error' else None)
 # Navigation is blocked by environment policy; exercise exact server HTML, CSS and JS offline.
 html=urllib.request.urlopen(BASE+'/en-us/tools/ai-memory-package-wizard/?project=book&code=no&loops=1').read().decode()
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
 print('STATE',root.get_attribute('data-wizard-module-state'),root.get_attribute('data-wizard-payload-state'),errors,flush=True)
 ck(root.get_attribute('data-wizard-ux-ready')=='true','renderer UX applied')
 root.locator('[data-project-primary]').select_option('book');root.locator('[data-project-code]').select_option('no')
 def check(name):return root.locator('[data-wizard-check="'+name+'"]')
 def field(name):return root.locator('[data-wizard-field="'+name+'"]')
 def step(n):
  q=root.locator('[data-wizard-step="'+str(n)+'"]')
  # use visible progress button, not DOM mutation
  button=root.locator('.uaix-memory-wizard__progress button').nth(n-1)
  button.click();q.wait_for(state='visible',timeout=10000);return q
 step(2)
 print('target',field('package_target').input_value(), 'persona visible',check('include_persona_safety_overlay').is_visible(),flush=True)
 ck(not check('include_persona_safety_overlay').is_visible(),'ordinary project hides persona checkbox')
 ck(not field('persona_safety_overlay_text').is_visible(),'ordinary project hides persona text')
 ck(not field('persona_package_required_authorities_json').is_visible(),'ordinary project hides persona authorities')
 field('package_target').select_option('chatbot-personality-pack')
 ck(check('include_persona_safety_overlay').is_visible(),'explicit persona target shows overlay')
 ck(not field('persona_safety_overlay_text').is_visible(),'unchecked persona hides overlay textarea')
 row=check('include_persona_safety_overlay').locator('..');row.click()
 ck(check('include_persona_safety_overlay').is_checked(),'click row toggles native checkbox')
 ck(field('persona_safety_overlay_text').is_visible(),'selected overlay reveals text')
 box=check('include_persona_safety_overlay').bounding_box(); ck(box['width']<=24 and box['height']<=24,'checkbox is compact, not full width')
 check('include_persona_safety_overlay').focus();page.keyboard.press('Space');ck(not check('include_persona_safety_overlay').is_checked(),'keyboard Space toggles checkbox')
 ck(not field('persona_safety_overlay_text').is_visible(),'unchecked hides overlay textarea')
 # Screenshot actual rendered step, compact control and label. No user data.
 row.scroll_into_view_if_needed();page.screenshot(path=str(out/'wizard-persona-desktop.png'))
 field('platform_validation_evidence').fill('Synthetic receiver review only; no actual installation claimed.')
 step(3);ck(not check('coding_standard_profile_python').is_visible(),'explicit no-code hides stack profiles')
 root.locator('[data-project-code]').select_option('yes');ck(check('coding_standard_profile_python').is_visible(),'code scope reveals stack profiles')
 check('coding_standard_profile_python').check();ck(check('coding_standard_profile_python').is_checked(),'stack checkbox toggles')
 step(4);ck(root.locator('[data-wizard-step="4"]').is_visible(),'operations step reachable')
 step(5);ck(root.locator('.uaix-memory-wizard__fixed-rule').count()==3,'three mandatory credential statements rendered as rules')
 step(6);field('sensitivity').evaluate("el=>{el.value='restricted';el.dispatchEvent(new Event('change',{bubbles:true}));}")
 ck(check('require_human_review').is_disabled() and check('require_human_review').is_checked(),'restricted configuration locks human review')
 ck(check('require_redaction').is_disabled() and check('require_redaction').is_checked(),'restricted configuration locks redaction review')
 step(7);ck(not root.locator('.uaix-memory-wizard__advanced--matm').is_visible(),'unselected MATM hidden')
 ck(not root.locator('.uaix-memory-wizard__advanced--wiki').is_visible(),'unselected Wiki hidden')
 check('safe_structured_output_mode').uncheck();ck(not field('structured_output_boundary').is_visible(),'disabled structured output hides boundary text')
 check('safe_structured_output_mode').check();ck(field('structured_output_boundary').is_visible(),'enabled structured output reveals boundary text')
 step(8);follow=check('include_follow_goals');follow.locator('xpath=ancestor::details[1]/summary').click();ck(not field('follow_goal_text').is_visible(),'disabled Follow Goals hides details')
 follow.check();ck(field('follow_goal_text').is_visible(),'enabled Follow Goals reveals details')
 ck(not field('follow_goal_pause_reason').is_visible(),'unpaused hides pause reason')
 field('follow_goal_status').select_option('paused');ck(field('follow_goal_pause_reason').is_visible(),'paused reveals reason')
 follow.uncheck();ck(not field('follow_goal_text').is_visible(),'disabling Follow Goals hides details again')
 h=check('include_hierarchical_goal_memory');h.locator('xpath=ancestor::details[1]/summary').click();ck(not field('hierarchical_goal_source_files').is_visible(),'disabled hierarchical goal memory hides details');h.check();ck(field('hierarchical_goal_source_files').is_visible(),'selected hierarchical goal memory reveals details')
 h.uncheck();
 # back/forward step navigation leaves the original checked state intact
 step(3);ck(check('coding_standard_profile_python').is_checked(),'step navigation preserves selection')
 page.set_viewport_size({'width':390,'height':844});step(2);row.scroll_into_view_if_needed();page.screenshot(path=str(out/'wizard-persona-mobile.png'));ck(check('include_persona_safety_overlay').bounding_box()['width']<=24,'mobile checkbox compact')
 ck(not errors,'no uncaught browser errors')
 # Return to ordinary setup for Review: original persona controls are untouched after selected target.
 field('package_target').select_option('memory-only-starter'); field('target_environment').select_option('repository');
 step(8);root.locator('[data-wizard-next]').click();
 page.wait_for_function("document.querySelector('.uaix-memory-wizard').getAttribute('data-wizard-review-state')==='ready'",timeout=10000)
 ck(root.locator('[data-wizard-step="9"]').is_visible(),'step 9 review reached with exact local bundle fixture')
 ck(root.locator('[data-wizard-download-package-zip]').count()==0,'no generated project ZIP action')
 ck(not errors,'no uncaught browser errors through review')
 print('TOTAL',count,flush=True);b.close()
