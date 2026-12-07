from playwright.sync_api import sync_playwright
from urllib.request import urlopen,Request
from urllib.error import HTTPError
from pathlib import Path
import json,zipfile
R=Path('/mnt/data/uaix-draft-preview-release');P=R/'.uai/deployment/2026.12.06.45';BASE='http://127.0.0.1:18845';HOST='https://uaix.test';count=0

def ok(n,c):
 global count
 assert c,n;count+=1;print('PASS',n,flush=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--no-proxy-server']);page=b.new_page(viewport={'width':1354,'height':900},accept_downloads=True);errors=[];page.on('pageerror',lambda e:(errors.append(str(e)),print('PAGE ERROR',str(e),flush=True)));page.on('console',lambda m:print('CONSOLE',m.type,m.text,flush=True) if m.type=='error' else None)
 def route(rt):
  u=rt.request.url
  if not u.startswith(HOST+'/'):rt.abort();return
  try:
   with urlopen(Request(BASE+u[len(HOST):],method=rt.request.method),timeout=10) as resp:
    headers={k:v for k,v in resp.headers.items() if k.lower() not in ('content-encoding','content-length','transfer-encoding','connection','content-security-policy','location')};rt.fulfill(status=resp.status,headers=headers,body=resp.read())
  except HTTPError as e:rt.fulfill(status=e.code,body=e.read())
  except Exception as e:print('ROUTE ERROR',u,str(e),flush=True);rt.abort()
 page.route('**/*',route)
 page.goto(HOST+'/en-us/tools/ai-memory-package-wizard/?project=book&code=no&loops=1',wait_until='domcontentloaded',timeout=20000)
 root=page.locator('.uaix-memory-wizard');panel=root.locator('[data-wizard-draft-preview]')
 try:page.wait_for_function("document.querySelector('.uaix-memory-wizard').dataset.wizardCatalogState==='ready'",timeout=15000)
 except Exception:
  print('STATE',root.evaluate('(e)=>({...e.dataset})'),flush=True);print('STATUS',root.locator('[data-wizard-status]').inner_text(),flush=True);raise
 ok('initial draft panel visible',panel.is_visible() and not panel.evaluate('(e)=>e.open'));panel.locator('summary').click();page.wait_for_function("document.querySelector('[data-draft-status]').textContent.includes('draft file preview(s)')",timeout=15000)
 ok('templates loaded in step 1',root.get_attribute('data-wizard-active-step')=='1' and panel.locator('[data-draft-file] option').count()>2)
 first=json.loads(panel.locator('[data-draft-content]').inner_text());ok('unreviewed draft marked',first['status']=='unreviewed_draft' and first['installable'] is False)
 with page.expect_download(timeout=10000) as d:panel.locator('[data-draft-download-config]').click()
 cfg=json.loads(Path(d.value.path()).read_text());ok('configuration downloaded at step 1',cfg['step']==1 and cfg['status']=='unreviewed_draft')
 root.locator('[data-wizard-goto="2"]').click();ok('panel still open in step 2',panel.evaluate('(e)=>e.open') and root.get_attribute('data-wizard-active-step')=='2')
 name=root.locator('[data-wizard-field="project_name"]');print('NAME COUNT',name.count(),flush=True)
 if not name.count():name=root.locator('[data-wizard-field="package_name"]')
 if name.count():
  name.fill('Draft example 45');page.wait_for_function("document.querySelector('[data-draft-content]').textContent.includes('Draft example 45')",timeout=10000);ok('live edits reflected',True)
 with page.expect_download(timeout=20000) as d:panel.locator('[data-draft-download-zip]').click()
 with zipfile.ZipFile(d.value.path()) as z:
  ok('draft ZIP CRC',z.testzip() is None);n=z.namelist();ok('draft not installable root',all(x.startswith('draft-templates/') or x in ['DRAFT-README.txt','draft-configuration.json'] for x in n));cfg=json.loads(z.read('draft-configuration.json'));ok('ZIP carries current step and templates',cfg['step']==2 and len(cfg['templates'])==len(n)-2 and cfg['installable'] is False);ok('indexed preview contents exist',all(x['draft_file'] in n for x in cfg['templates']))
 select=panel.locator('[data-draft-file]');select.select_option('0');ok('selected file visible',panel.locator('[data-draft-content]').inner_text().strip()!='' and panel.locator('[data-draft-download-file]').is_enabled())
 with page.expect_download(timeout=10000) as d:panel.locator('[data-draft-download-file]').click()
 ok('selected download exact',Path(d.value.path()).read_text()==panel.locator('[data-draft-content]').inner_text())
 panel.scroll_into_view_if_needed();page.screenshot(path=str(P/'draft-desktop.png'));page.set_viewport_size({'width':390,'height':844});panel.scroll_into_view_if_needed();page.screenshot(path=str(P/'draft-mobile.png'));ok('mobile panel fits',panel.bounding_box()['width']<=390)
 ok('no page errors',not errors);b.close()
print('TOTAL',count)
