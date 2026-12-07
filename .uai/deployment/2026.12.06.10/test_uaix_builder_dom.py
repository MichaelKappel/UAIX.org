from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import urlparse,parse_qs
import argparse, requests
parser=argparse.ArgumentParser();parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[3]);parser.add_argument('--base',default='http://127.0.0.1:18789');args=parser.parse_args();R=args.root;base=args.base.rstrip('/')
# Browser runs offline on the exact HTML returned by Apache; scripts are evaluated locally, not network-loaded. No bypass of environment navigation policy.
html=BeautifulSoup(requests.get(base+'/en-us/tools/ai-memory-setup-url-builder/',timeout=10).text,'html.parser')
root=html.select_one('[data-memory-setup-url-builder]'); scripts=['assets/project-types/registry.js','assets/project-types/project-profile.js','assets/project-types/book-workspace.js','assets/project-types/book-ui.js','assets/project-types/native-interface.js','assets/js/ai-memory-setup-url-builder.js']
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--no-proxy-server']);page=b.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content('<base href="'+base+'/en-us/tools/ai-memory-setup-url-builder/">'+str(root));
 assert page.locator('[data-project-primary]').is_visible();assert page.locator('[data-project-init-warning]').is_visible();print('Server-rendered selector and pending warning visible before JS')
 for s in scripts:page.evaluate(Path(R/s).read_text())
 print('state',page.locator('[data-uaix-project-selector]').get_attribute('data-project-controls-state'));print('errors',errors)
 assert page.locator('[data-uaix-project-selector]').get_attribute('data-project-controls-state')=='ready';assert not page.locator('[data-project-init-warning]').is_visible()
 page.locator('[data-project-primary]').select_option('book');page.locator('[data-project-additional]').select_option(['publishing','research']);page.locator('[data-project-code]').select_option('no')
 assert page.locator('.uaix-book-workspace').is_visible();q=parse_qs(urlparse(page.locator('[data-memory-setup-url]').input_value()).query);assert q['project']==['book,publishing,research'] and q['code']==['no'];print('Book fields visible; project types and code scope in URL')
 prompt=page.locator('[data-memory-setup-prompt]').input_value();assert 'Writing a book' in prompt and 'single project-root .uai/' in prompt and 'Private by default' in prompt and 'Do not invent a software stack' in prompt;assert 'You are working inside an existing software repository.' not in prompt;print('Book prompt contains project guidance, single-root, private memory and no-code instructions')
 page.locator('[data-project-custom]').fill('PRIVATE CUSTOM TEST');page.locator('[data-project-custom]').press('Tab');assert 'PRIVATE' not in page.locator('[data-memory-setup-url]').input_value()
 page.locator('[data-memory-prompt-mode="update"]').check();assert page.locator('[data-memory-setup-url]').input_value().find('project=')!=-1;assert 'Update the existing project memory' in page.locator('[data-memory-setup-prompt]').input_value();print('Update mode and private custom-field URL exclusion verified')
 page.locator('[data-project-primary]').select_option('art');page.locator('[data-project-additional]').select_option([]);assert not page.locator('.uaix-book-workspace').is_visible();assert 'Visual art' in page.locator('[data-memory-setup-prompt]').input_value();print('Non-book profile updates prompt and hides book fields')
 assert not errors,errors;b.close()
