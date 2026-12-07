from pathlib import Path
import json,hashlib,urllib.request as u,urllib.error as err,zipfile
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
R=Path('/mnt/data/uaix-handoff-prompts-release');P=R/'.uai/deployment/2026.12.06.43'; B='http://127.0.0.1:18843';page='/docs/project-types/session-handoff-prompts.html';count=0
def ok(n,v):
 global count
 assert v,n;count+=1;print('PASS '+n,flush=True)
def get(path):
 with u.urlopen(B+path,timeout=15) as r:return r.read()
def soup(path):return BeautifulSoup(get(path),'html.parser')
meta=json.loads(get('/session-handoff-prompts.json'));c=json.loads(get('/memory-setup-contract.json'));ok('four operations unchanged', [x['id'] for x in c['operations']]==['create','add-agent-type','add-project-type','update']);ok('contract index parity',c['agentEntry']['sessionHandoff']==meta)
s=soup(page);ok('two copy actions',len(s.select('button[data-copy-prompt]'))==2);ok('no upload or submit form',not s.select('form,input[type=file]'))
for e in meta['prompts']:
 path=e['guidanceUrl'].removeprefix('https://uaix.org');data=get(path);ok(e['id']+' text digest',hashlib.sha256(data).hexdigest()==e['sha256']);ok(e['id']+' HTML full prompt equality',s.select_one('#'+e['id']+'-text').text==data.decode());ok(e['id']+' direct agent dispatch',e['guidanceUrl'] in get('/agent-setup.txt').decode())
for loc in ['en-us','fr-fr','es-es','zh-cn']:
 for n in ['','tools/ai-memory-setup-url-builder/','tools/ai-memory-package-wizard/']:
  path='/'+loc+'/'+n;a=soup(path);links={x.get('href') for x in a.select('a[href]')};ok(path+' discoverable both', {page+'#finish-project',page+'#open-project'}<=links)
for path in ['/docs/project-types/existing-project-work-prompt.html','/docs/project-types/agent-memory-setup.html','/docs/project-types/agent-discovery.html','/uaix-project-types.html','/docs/project-types/index.html']:
 ok(path+' link',soup(path).select_one('a[href="'+page+'"]') is not None)
for path in ['/.uai/taboo.uai','/docs/project-types/reports/session-continuity.html']:
 for method in ['GET','HEAD']:
  try:u.urlopen(u.Request(B+path,method=method));status=200
  except err.HTTPError as x:status=x.code
  ok(method+' '+path,status in (403,404))
with zipfile.ZipFile('/mnt/data/UAIX-Memory-Setup-plugin-v0.1.12.zip') as z:
 f='skills/uaix-memory-setup/references/public-guidance/';snap=json.loads(z.read(f+'snapshot.json'))
 for e in snap['files']:
  ok('snapshot '+e['path'],z.read(f+e['path'])==(R/e['path']).read_bytes() and hashlib.sha256(z.read(f+e['path'])).hexdigest()==e['sha256'])
# Actual browser against staged HTTP; browser route fulfillment uses actual HTTP bytes from Python if loopback navigation restricted.
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);context=browser.new_context(viewport={'width':1000,'height':850},permissions=['clipboard-read','clipboard-write']);pg=context.new_page()
 try:pg.goto(B+page,wait_until='domcontentloaded',timeout=5000);assert pg.locator('h1').inner_text()=='Project handoff prompts';mode='loopback browser'
 except Exception:
  pg=context.new_page();markup=get(page).decode();ss=BeautifulSoup(markup,'html.parser')
  for link in ss.select('link[rel=stylesheet]'):
   style=ss.new_tag('style');style.string=get(link['href']).decode();link.replace_with(style)
  for script in ss.select('script[src]'):script.decompose()
  pg.set_content(str(ss),wait_until='domcontentloaded');pg.add_script_tag(content=get('/assets/js/session-handoff-prompts.js').decode());mode='offline browser using staged HTTP HTML/CSS/JS bytes'

 print('BROWSER MODE '+mode,flush=True)
 # controlled clipboard stub to test exact payload, not host OS clipboard.
 pg.evaluate('''() => {window.copies=[];Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async t=>window.copies.push(t)}})}''')
 for e in meta['prompts']:
  id=e['id'];pg.locator('[data-copy-prompt="'+id+'-text"]').click();ok(id+' exact copied payload',pg.evaluate('window.copies.at(-1)')==get(e['guidanceUrl'].removeprefix('https://uaix.org')).decode());ok(id+' success feedback',pg.locator('#'+id+'-status').inner_text()=='Prompt copied.')
 pg.evaluate('''() => Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async()=>{throw new Error('denied')}}})''')
 for e in meta['prompts']:
  id=e['id'];pg.locator('[data-copy-prompt="'+id+'-text"]').click();ok(id+' fallback open',pg.locator('#'+id+'-text').is_visible());ok(id+' fallback selects exact prompt',pg.locator('#'+id+'-text').evaluate('(e)=>e.selectionStart===0 && e.selectionEnd===e.value.length'));pg.locator('#'+id+'-text').evaluate('(e)=>e.closest("details").open=false')
 pg.evaluate("document.querySelectorAll('[role=status]').forEach(e=>e.textContent='')");pg.screenshot(path=str(P/'handoff-desktop.png'),full_page=True);pg.set_viewport_size({'width':390,'height':844});ok('mobile no horizontal scroll',pg.evaluate('document.documentElement.scrollWidth<=innerWidth'));pg.screenshot(path=str(P/'handoff-mobile.png'),full_page=True);browser.close()
print('TOTAL',count)
