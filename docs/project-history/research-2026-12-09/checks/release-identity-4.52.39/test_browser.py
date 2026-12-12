"""Scoped local Chromium checks; not native-speaker, full AT or origin acceptance."""
import sys,json,urllib.parse,os
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]);origin=sys.argv[2];out=Path(sys.argv[3]);assert urllib.parse.urlparse(origin).hostname=='127.0.0.1'
v=json.loads((root/'uaix-release.json').read_text())['privateHandoffPackage']['version'];L=['en-us','fr-fr','es-es','zh-cn'];results=[]
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for viewport in [{'width':1440,'height':900},{'width':390,'height':844}]:
  for loc in L:
   ctx=browser.new_context(viewport=viewport,device_scale_factor=1,locale=loc)
   # Only the local test server, no external calls or third-party embeds.
   ctx.route('**/*',lambda route:route.continue_() if route.request.url.startswith(origin+'/') or route.request.url.startswith(('data:','blob:')) else route.abort())
   page=ctx.new_page();errors=[];bad=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('response',lambda r:bad.append((r.status,r.url)) if r.status>=400 and r.url.startswith(origin+'/') else None)
   resp=page.goto(origin+'/'+loc+'/',wait_until='networkidle');assert resp.status==200;footer=page.locator('[data-uaix-package-version]');footer.scroll_into_view_if_needed();assert footer.is_visible() and footer.get_attribute('data-uaix-package-version')==v and v in footer.inner_text()
   dims=page.evaluate('''() => { const e=document.querySelector('.site-footer__meta'); const r=e.getBoundingClientRect(); return {inner:innerWidth,footerLeft:r.left,footerRight:r.right,footerClient:e.clientWidth,footerScroll:e.scrollWidth,bodyScroll:document.documentElement.scrollWidth} }''');assert dims['footerLeft']>=-1 and dims['footerRight']<=dims['inner']+1 and dims['footerScroll']<=dims['footerClient']+1,(loc,viewport,dims)
   assert not errors and not bad,(loc,viewport,errors,bad)
   results.append({'locale':loc,'viewport':viewport,'page':'home','footer':footer.inner_text(),'dimensions':dims,'page_errors':errors,'local_failed_responses':bad})
   if loc=='en-us' and viewport['width']==1440:page.locator('.site-footer__meta').screenshot(path=str(out.parent/'footer-desktop.png'))
   if loc=='zh-cn' and viewport['width']==390:page.locator('.site-footer__meta').screenshot(path=str(out.parent/'footer-mobile-zh.png'))
   # Builder actual hydration and public selection output (no remote operations).
   page.goto(origin+'/'+loc+'/tools/ai-memory-setup-url-builder/?operation=create',wait_until='networkidle');page.wait_for_selector('[data-project-controls-state=ready]',timeout=15000)
   field=page.locator('[data-project-primary]');field.select_option('software');url=page.locator('[data-memory-setup-url]');assert 'project=software' in url.input_value(),(loc,url.input_value());assert page.locator('[data-memory-copy-setup-url]').is_enabled()
   assert not errors and not bad,(loc,viewport,errors,bad);results.append({'locale':loc,'viewport':viewport,'page':'builder','hydrated':True,'project_selection':'software','generated_url':url.input_value()})
   # Wizard and validator native client hydration smoke, not export or conformance acceptance.
   if viewport['width']==1440:
    page.goto(origin+'/'+loc+'/tools/ai-memory-package-wizard/',wait_until='networkidle');page.wait_for_selector('[data-project-controls-state=ready]',timeout=15000);assert page.locator('[data-draft-download-zip]').count()==1;assert not page.locator('[data-wizard-download-package-zip],[data-wizard-download-zip]').count()
    assert not errors and not bad,(loc,viewport,errors,bad);results.append({'locale':loc,'viewport':viewport,'page':'wizard','hydrated':True,'draft_only_control':True})
    page.goto(origin+'/'+loc+'/tools/validator/',wait_until='networkidle');assert page.locator('[data-validator-submit]').is_visible();assert not errors and not bad,(loc,viewport,errors,bad);results.append({'locale':loc,'viewport':viewport,'page':'validator','visible_submit':True})
   ctx.close()
 browser.close()
out.write_text(json.dumps({'scope':'local Chromium selected paths only; external requests blocked; not full browser/AT acceptance','results':results},ensure_ascii=False,indent=2)+'\n');print('PASS',len(results),'browser scenarios')
