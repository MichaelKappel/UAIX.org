"""Offline Chromium DOM/JS/CSS test using actual PHP SSR bodies and packaged assets.
No live network, clipboard/AT, origin or receiving-agent acceptance claim.
Usage: python -B test_report_form_browser.py ROOT [SCREENSHOT_DIR]
"""
from playwright.sync_api import sync_playwright
import json, subprocess, pathlib, sys
from lxml import html
R=pathlib.Path(sys.argv[1]).resolve()
shots=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else None
render=R/"docs/project-history/research-2026-12-09/checks/localization-4.52.38/render.php"
def load(page,loc,op):
 raw=subprocess.check_output(["php",str(render),str(R),"/"+loc+"/tools/ai-memory-setup-url-builder/?operation="+op]).split(b"\n",1)[1]
 dom=html.fromstring(raw.decode()); scripts=dom.xpath("//script[@src]"); styles=dom.xpath('//link[@rel="stylesheet"]')
 js=[R/x.get("src").split("?")[0].lstrip("/") for x in scripts]; css=[R/x.get("href").split("?")[0].lstrip("/") for x in styles]
 for x in scripts+styles:x.drop_tree()
 page.set_content(html.tostring(dom,encoding="unicode"),wait_until="domcontentloaded")
 for x in css: page.add_style_tag(content=x.read_text())
 for x in js: page.add_script_tag(content=x.read_text())
ops=['create-report-request','ingest-report-results'];count=0
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for width in [1440,390]:
  for loc in ['en-us','es-es','fr-fr','zh-cn']:
   c=b.new_context(viewport={'width':width,'height':950},); c.route('**/*',lambda r:r.abort());page=c.new_page();errors=[];requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url+' '+str(r.post_data)))
   for op in ops:
    load(page,loc,op);page.wait_for_selector('[data-builder-initialized=true]');box=page.locator('[data-report-only="'+op+'"]');other=page.locator('[data-report-only]:not([data-report-only="'+op+'"])');button=page.locator('[data-memory-copy-setup-prompt]');url=page.locator('[data-memory-setup-url]');preview=page.locator('[data-memory-setup-prompt]');assert box.is_visible() and not other.is_visible();assert box.locator('details').count()==0;assert button.is_enabled() and page.locator('[data-memory-copy-setup-url]').is_enabled(),(loc,op,errors);assert 'Tailored task contract' in preview.input_value();assert other.locator('select:enabled,textarea:enabled').count()==0
    if op==ops[0]:
     config=json.loads((R/'.uaix-runtime/config/report-prompt-form.json').read_text()); fields={f['id']:f for g in config['forms'][op] for f in g['fields']}; obj=box.locator('[data-report-field=objective]'); assert box.locator('[data-report-field]').count()==9
     assert all(box.locator('[data-report-field="'+k+'"]').input_value()==f['default'] for k,f in fields.items() if f['kind']=='select'); assert obj.input_value()==fields['objective']['defaultText'][loc]; assert 'Never require the research recipient to open a ZIP' in preview.input_value()
     level=box.locator('[data-report-field=output-level]'); assert level.input_value()=='except-rendered-math' and 'allow all useful content except rendered mathematical equations' in preview.input_value()
     for choice,phrase in [('text-first','Explicitly select text-first portable output'),('unrestricted','Explicitly override the default'),('except-rendered-math','allow all useful content except rendered mathematical equations')]:
      level.select_option(choice); assert button.is_enabled() and phrase in preview.input_value() and 'output-level' not in url.input_value()
     for v in ['', '   ']:
      obj.fill(v);assert button.is_enabled() and fields['objective']['defaultText'][loc] in preview.input_value()
     obj.fill('SYNTHETIC_PRIVATE_OBJECTIVE');box.locator('[data-report-field=count]').select_option('2');assert button.is_enabled();assert 'Prepare exactly 2 individually usable' in preview.input_value() and 'SYNTHETIC_PRIVATE_OBJECTIVE' in preview.input_value();box.locator('[data-report-field=access]').select_option('public-read');assert button.is_enabled();box.locator('[data-report-field=decomposition]').select_option('independent');assert button.is_enabled()
    else:
     assert box.locator('[data-report-field]').count()==2 and box.locator('[data-report-field][required]').count()==0
     action=box.locator('[data-report-field=action]'); notes=box.locator('[data-report-field=notes]'); assert action.input_value()=='integrate-accepted' and notes.input_value()==''
     assert 'Automatically discover the reports actually supplied' in preview.input_value() and 'Infer assignment and batch IDs' in preview.input_value() and '"choice":"integrate-accepted"' in preview.input_value() and 'A bare URL does not select this action.' in preview.input_value()
     for choice,phrase in [('review-only','do not modify files, memory or settings.'),('integrate-accepted','complete ordinary in-scope integration into existing owners'),('prepare-patch','do not write active memory')]:
      action.select_option(choice); assert button.is_enabled() and phrase in preview.input_value()
     notes.fill('SYNTHETIC_PRIVATE_PATH');assert button.is_enabled() and 'SYNTHETIC_PRIVATE_PATH' in preview.input_value();notes.fill('   ');assert button.is_enabled() and 'SYNTHETIC_PRIVATE_PATH' not in preview.input_value();notes.fill('SYNTHETIC_PRIVATE_PATH')
    assert button.is_enabled() and 'Tailored task contract' in preview.input_value();assert 'SYNTHETIC' not in url.input_value();assert 'SYNTHETIC' not in '\n'.join(requests);assert url.input_value().endswith('?operation='+op);assert not errors,errors; assert not page.locator('[data-report-incomplete]:visible').count()
    dims=box.evaluate('''e=>({width:innerWidth,right:e.getBoundingClientRect().right,scroll:e.scrollWidth,client:e.clientWidth})''');assert dims['right']<=width+1 and dims['scroll']<=dims['client']+1,(loc,width,op,dims)
    if shots and loc=='en-us':box.screenshot(path=str(shots/f'uaix-report-{op}-{width}.png'))
    count+=1
   # switching keeps values isolated and no inactive fields get serialized
   page.locator('[data-memory-prompt-mode="create-report-request"]').check();assert page.locator('[data-memory-copy-setup-prompt]').is_enabled();assert 'SYNTHETIC_PRIVATE_PATH' not in preview.input_value();
   page.locator('[data-memory-prompt-mode="restore-from-handoff"]').check();page.locator('[data-memory-prompt-mode="create-report-request"]').check();assert page.locator('[data-memory-copy-setup-prompt]').is_enabled() and '?operation=create-report-request' in url.input_value()
   c.close();print('PASS',loc,width,flush=True)
 b.close()
print('PASS',count,'browser scenarios')
