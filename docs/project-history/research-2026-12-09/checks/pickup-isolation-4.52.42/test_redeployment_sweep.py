"""Read-only public HTTP sweep, on an explicitly isolated Apache/PHP root.
Usage: python -B test_redeployment_sweep.py ROOT LOOPBACK_ORIGIN [--routes]
No production request, mutation, credentials, private read, or live acceptance claim.
"""
import concurrent.futures, hashlib, json, subprocess, sys, tempfile, threading
from pathlib import Path
from urllib.parse import urlsplit, parse_qs, urljoin
import requests
from lxml import html
R=Path(sys.argv[1]).resolve(); O=sys.argv[2].rstrip('/'); D=Path(__file__).resolve().parent.parent
assert urlsplit(O).scheme=='http' and urlsplit(O).hostname=='127.0.0.1'
local=threading.local(); counts={}; version=json.loads((R/'uaix-release.json').read_bytes())['privateHandoffPackage']['version']
sha=lambda b:hashlib.sha256(b).hexdigest()
def fetch(method,path,**kw):
    if not hasattr(local,'session'):
        local.session=requests.Session();local.session.trust_env=False
    return local.session.request(method,O+path,timeout=30,allow_redirects=False,headers={'Cache-Control':'no-cache'},**kw)
def ck(group,ok,label):
    assert ok,(group,label);counts[group]=counts.get(group,0)+1

def page(path,locale):
    r=fetch('GET',path);assert r.status_code==200,(path,r.status_code)
    t=html.fromstring(r.content)
    assert r.headers.get('Content-Language')==locale,(path,'language')
    assert r.headers.get('X-UAIX-Package-Version')==version,(path,'package header')
    assert t.xpath('//*[@data-uaix-package-version]/@data-uaix-package-version')==[version],(path,'footer')
    assert t.xpath('//link[@rel="canonical"]/@href')==['https://uaix.org'+path.split('?')[0]],(path,'canonical')
    return t
if '--routes' in sys.argv:
    routes=json.loads((D/'localization-4.52.38/routes.json').read_bytes())
    def route(row):page(row['url'],row['locale'])
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:list(pool.map(route,routes))
    counts['localized_routes']=len(routes)

locales=['en-US','es-ES','fr-FR','zh-CN']; ops=[x['id'] for x in json.loads((R/'memory-setup-contract.json').read_bytes())['operations']]
assets={}
for l in locales:
    for path in [f'/{l.lower()}/tools/ai-memory-setup-url-builder/?operation={op}' for op in ops]+[f'/{l.lower()}/tools/ai-memory-package-wizard/']:
        t=page(path,l);ck('setup_pages',True,path)
        for url in t.xpath('//script[@src]/@src|//link[@rel="stylesheet"]/@href'):
            p=urlsplit(url)
            if not p.path.startswith('/assets/') or not p.path.endswith(('.js','.css')):continue
            expected=sha((R/p.path.lstrip('/')).read_bytes())[:16]
            ck('asset_references',parse_qs(p.query)=={'v':[expected]},(path,url,expected))
            assets[url]=p.path
for url,p in assets.items():
    a=fetch('GET',url);h=fetch('HEAD',url)
    ck('asset_bytes',a.status_code==h.status_code==200 and not h.content and a.content==(R/p.lstrip('/')).read_bytes(),url)
    ck('asset_cache', 'max-age=' in a.headers.get('Cache-Control',''),url)
# Verify the fingerprint helper rotates when actual bytes change and fails closed for missing assets.
php=r'''require $argv[1].'/.uaix-runtime/bootstrap/autoload.php'; $f='Uaix\\Support\\PublicAssetVersion'; $p='/assets/a.js'; echo $f::url($argv[2],$p),"\n"; file_put_contents($argv[2].$p,'changed'); echo $f::url($argv[2],$p),"\n"; unlink($argv[2].$p); try{$f::url($argv[2],$p);echo 'unexpected';}catch(Throwable $e){echo 'blocked';}'''
with tempfile.TemporaryDirectory() as tmp:
    q=Path(tmp)/'assets';q.mkdir();(q/'a.js').write_bytes(b'initial')
    got=subprocess.check_output(['php','-r',php,str(R),tmp]).decode().splitlines()
    ck('cache_rotation',got==['/assets/a.js?v='+sha(b'initial')[:16],'/assets/a.js?v='+sha(b'changed')[:16],'blocked'],got)

for path in ['/healthz','/readyz','/uaix-release.json']:
    a=fetch('GET',path);h=fetch('HEAD',path);j=a.json()
    ck('identity',a.status_code==h.status_code==200 and not h.content and 'no-store' in a.headers.get('Cache-Control',''),path)
    ck('identity',(j['privateHandoffPackage']['version'] if path.endswith('.json') else j['package_version'])==version,path)
    if path=='/readyz':ck('identity',j['status']=='ready' and all(v=='ok' for v in j['checks'].values()),path)
static=['/memory-setup-contract.json','/public-operations.json','/public-answers.json','/llms.txt','/llms-full.txt','/agent-discovery.json','/.well-known/uaix.json','/.well-known/uai.json','/.well-known/ai-agent.json','/.well-known/uaix-agent-access.json','/capability-definition-draft.json','/safe-url-interaction-draft.json','/get-action-pattern.json','/get-action-security.json','/get-action-compatibility.json','/agent-capability-framework.json','/agent-capability-ladder.json','/uai-1-capability-ladder.json','/uaix-agent-capability-catalog.json','/spec/agent-executability-matrix.json','/spec/capability-surface-matrix.json']
for p in static:
    a=fetch('GET',p);h=fetch('HEAD',p);ck('public_exact',a.status_code==h.status_code==200 and not h.content and a.content==(R/p.lstrip('/')).read_bytes(),p)
    if p.startswith('/get-action-'):ck('legacy_advisory','do not execute GET or HEAD mutations' in a.headers.get('X-UAIX-Safety-Advisory','') and 'draft' in a.headers.get('Link',''),p)
    if p in static[-6:]:ck('legacy_advisory','no automatic profile equivalence or authority' in a.headers.get('X-UAIX-Capability-Scope',''),p)
for p in ['/capability-definition-draft.json','/safe-url-interaction-draft.json','/get-action-security.json','/get-action-compatibility.json','/spec/agent-executability-matrix.json','/spec/capability-surface-matrix.json']:
    for m in ('GET','HEAD'):
        r=fetch(m,p+'/');ck('canonical_alias',r.status_code==301 and urljoin(O,r.headers['Location'])==O+p and (m!='HEAD' or not r.content),p)
# Restricted paths are never fetched with privileged credentials. Check status and no-store without recording bodies.
private=['/.uai/exports/manifest.json','/%2euai/exports/private-handoff-manifest.json','/.uaix-runtime/config/app.php','/%2euaix-runtime/config/report-prompt-form.json','/.uaix-runtime/var/cache/','/agent-file-handoff/Improvement/','/docs/project-types/reports/','/docs/project-types/report-index.json','/docs/project-history/','/docs/project-history/research-2026-12-09/checks/pickup-isolation-4.52.42/successor-candidates/interaction-profile-v1.candidate.json','/docs/project-history/research-2026-12-09/checks/pickup-isolation-4.52.42/successor-candidates/safe-url-interaction-v1.candidate.json','/config/app.php','/data/','/var/cache/']
for p in private:
    for m in ('GET','HEAD'):
        r=fetch(m,p);ck('restricted_denial',r.status_code in (403,404) and 'no-store' in r.headers.get('Cache-Control','') and 'noindex' in r.headers.get('X-Robots-Tag','') and (m!='HEAD' or not r.content),(m,p,r.status_code,r.headers))
for p in ['/robots.txt','/sitemap.xml','/sitemap-project-tools.xml','/wp-json/uaix/v1/discovery','/wp-json/uaix/v1/openapi.json','/wp-json/uaix/v1/status']:
    r=fetch('GET',p);ck('public_endpoints',r.status_code==200,p)
for p in ['/api/mcp','/api/mcp/setup','/api/ag-ui/v1/run']:
    for m in ['GET','HEAD']:
        r=fetch(m,p);ck('read_method_rejection',r.status_code==405 and (m!='HEAD' or not r.content),p)
print(json.dumps(counts,sort_keys=True),flush=True)
