"""Loopback Apache/PHP end-to-end comparison. Parent and candidate vhosts must be local.
Usage: python -B test_http_routes.py ROOT PARENT_ROOT CANDIDATE_ORIGIN PARENT_ORIGIN OUTPUT
"""
import sys,json,concurrent.futures,re,hashlib,collections,urllib.parse,threading
from pathlib import Path
from lxml import html,etree
import requests
R,P=map(Path,sys.argv[1:3]);origins=sys.argv[3:5];out=Path(sys.argv[5]);D=Path(__file__).parent;L=['en-US','fr-FR','es-ES','zh-CN'];load=lambda p:json.loads(p.read_text());release=load(R/'uaix-release.json');v=release['privateHandoffPackage']['version'];base=release['deployment_version'];prior=load(P/'docs/project-history/research-2026-12-09/checks/localization-4.52.38/routes.json');assert len(prior)==872
for origin in origins:assert urllib.parse.urlparse(origin).hostname in ('127.0.0.1','localhost')
local=threading.local()
def get(origin,path):
 if not hasattr(local,'s'):
  local.s=requests.Session();local.s.trust_env=False
 return local.s.get(origin+path,timeout=40,allow_redirects=False,headers={'Cache-Control':'no-cache'})
def sig(t, history=False):
 for n in t.xpath('//*[@nonce]'):n.attrib.pop('nonce',None)
 if history:
  for n in t.xpath('//nav[@class="breadcrumbs"]|//nav[@class="section-nav"]|//script[@type="application/ld+json"]'):n.drop_tree()
 # Only deliberately changed footer metadata is excluded, not other layout/body.
 for n in t.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," site-footer__meta ")]'):n.drop_tree()
 return etree.tostring(t,method='html',encoding='utf-8')
translations=load(D/'footer-translations.json')
def route(row):
 path=row['url'];l=row['locale'];a,b=[get(o,path) for o in origins];assert a.status_code==b.status_code==200,(path,a.status_code,b.status_code)
 assert a.headers.get('X-UAIX-Package-Version')==v and a.headers.get('Content-Language')==l,(path,a.headers)
 t,p=[html.fromstring(x.content.decode('utf-8')) for x in (a,b)];node=t.xpath('//*[@data-uaix-package-version]');assert len(node)==1 and node[0].get('data-uaix-package-version')==v,path
 assert t.xpath('//*[@data-uaix-base-deployment]/@data-uaix-base-deployment')==[base],path
 i=L.index(l);assert ' '.join(node[0].text_content().split())==('Package version' if i==0 else translations['Package version'][i-1])+' '+v
 history=path.endswith('/governance/cognitive-liberty-charter/history/2026-06-15/')
 if history:
  dead=path.rsplit('2026-06-15/',1)[0];assert p.xpath('//a/@href').count(dead)==2 and dead not in t.xpath('//a/@href')
  assert t.xpath('//a/@href')==[x for x in p.xpath('//a/@href') if x!=dead]
  assert t.xpath('//nav[@class="breadcrumbs"]//a/@href')==[x for x in p.xpath('//nav[@class="breadcrumbs"]//a/@href') if x!=dead]
  j,k=[json.loads(e.xpath('//script[@type="application/ld+json"]/text()')[0]) for e in (t,p)]
  for g in k['@graph']:
   if g.get('@type')=='BreadcrumbList':
    g['itemListElement']=[x for x in g['itemListElement'] if x['item']!='https://uaix.org'+dead]
    for i,x in enumerate(g['itemListElement'],1):x['position']=i
  assert j==k,(path,'JSON-LD except removed phantom parent')
 else:assert t.xpath('//a/@href')==p.xpath('//a/@href'),(path,'link mismatch')
 x,y=sig(t,history),sig(p,history);assert x==y,(path,'non-footer HTML changed',next(((x[i:i+100],y[i:i+100]) for i in range(min(len(x),len(y))) if x[i]!=y[i]),(len(x),len(y))))
 # Inventory duplicates from actual candidate; report pre-existing IDs for follow-up instead of concealing.
 ids=collections.Counter(t.xpath('//*[@id]/@id'));duplicates=sorted(k for k,n in ids.items() if n>1)
 return {'url':path,'locale':l,'footer':v,'status':200,'non_footer_sha256':hashlib.sha256(x).hexdigest(),'history_navigation_correction':history,'duplicate_ids':duplicates}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
 rows=list(pool.map(route,prior))
 print('PASS',len(rows),'actual Apache route pairs; exact non-footer DOM except 4 verified history breadcrumb corrections',flush=True)
checks=[]
for l in L:
 for path in ['/'+l.lower()+'/sitemap.xml','/'+l.lower()+'/sitemap.html']:
  a,b=[get(o,path) for o in origins];assert a.status_code==b.status_code==200,path
  if path.endswith('.xml'):assert a.content==b.content,path
  else:assert sig(html.fromstring(a.content.decode()))==sig(html.fromstring(b.content.decode())),path
  checks.append({'url':path,'status':200,'parent_parity':True})
for path in ['/healthz','/readyz','/uaix-release.json']:
 a=get(origins[0],path);assert a.status_code==200 and 'no-store' in a.headers['Cache-Control'],(path,a.status_code,a.headers);j=a.json()
 assert (j['privateHandoffPackage']['version'] if path.endswith('.json') else j['package_version'])==v,path
 if path=='/readyz':assert j['checks']['package_identity']=='ok'
 checks.append({'url':path,'status':200,'identity':v,'cache':a.headers['Cache-Control']})
# Real Apache access checks; do not read protected response bodies into evidence.
private=['/.uai/exports/private-handoff-manifest.json','/.uai/totem.uai','/.uai/taboo.uai','/.uai/talisman.uai','/.uaix-runtime/config/app.php','/.uaix-runtime/DEPLOYMENT-MANIFEST.json','/agent-file-handoff/Improvement/','/docs/project-history/','/docs/project-types/reports/','/docs/project-types/report-index.json','/%2euai/exports/private-handoff-manifest.json','/UAIX.org-4.52.39.zip']
for path in private:
 a=get(origins[0],path);assert a.status_code in (403,404),(path,a.status_code);checks.append({'url':path,'status':a.status_code,'protected':True})
# Actual GET/HEAD response, public assets and both important setup pages in each locale.
for path in ['/','/assets/js/navigation.js','/assets/css/site.css','/uaix-project-types.html','/docs/project-types/agent-discovery.html','/docs/project-types/authoritative-answers.html','/downloads/manifest.json','/memory-setup-contract.json','/public-operations.json']:
 a,b=[get(o,path) for o in origins];assert a.status_code==b.status_code==200,(path,a.status_code,b.status_code)
 if path!='/':assert a.content==b.content,path
 else:assert sig(html.fromstring(a.content.decode()))==sig(html.fromstring(b.content.decode())),path
 checks.append({'url':path,'status':200,'parent_parity':True})
# All demonstrated failing artifact URLs must work in actual Apache, with exact bytes.
artifacts=['agent-capability-framework','uaix-agent-capability-catalog','uai-1-profiles','uai-1-field-registry','uai-1-evaluation-packets','uai-1-no-op-triggers','uai-1-authority-boundaries','uai-1-conformance-targets','memory-firewall','evaluation-packet-scaffolding','minimal-access-tier','get-action-pattern','agent-compatibility']
for name in artifacts:
 path='/'+name+'.json/';a,b=[get(o,path) for o in origins];assert b.status_code==404 and a.status_code==200,(path,a.status_code,b.status_code);assert a.content==(R/(name+'.json')).read_bytes() and 'application/json' in a.headers['Content-Type'];checks.append({'url':path,'parent_status':404,'status':200,'exact_file_bytes':True})
for l in L:
 path='/'+l.lower()+'/governance/cognitive-liberty-charter/history/';a,b=[get(o,path) for o in origins];assert b.status_code==404 and a.status_code==301 and a.headers['Location']==path+'2026-06-15/',(path,a.status_code,b.status_code,a.headers);assert get(origins[0],a.headers['Location']).status_code==200;checks.append({'url':path,'parent_status':404,'status':301,'destination':a.headers['Location'],'destination_status':200})
for path in ['/uaix-release.json/','/agent-capability-framework.json/']:
 a=get(origins[0],path);assert a.status_code==200
 if 'uaix-release' in path:assert 'no-store' in a.headers['Cache-Control'] and a.json()['privateHandoffPackage']['version']==v
 h=local.s.head(origins[0]+path,timeout=20,allow_redirects=False);assert h.status_code==200 and not h.content and h.headers.get('Content-Length')==a.headers.get('Content-Length');checks.append({'url':path,'HEAD_status':200,'no_body':True})
for path in ['/deployment-manifest.json/','/not-a-public-artifact.json/','/.uai/exports/private-handoff-manifest.json/']:
 a=get(origins[0],path);assert a.status_code in (403,404);checks.append({'url':path,'status':a.status_code,'denied_or_missing':True})
print('PASS',len(checks),'additional HTTP checks',flush=True);out.write_text(json.dumps({'route_pairs':rows,'additional_checks':checks,'duplicate_id_routes':[{k:r[k] for k in ('url','duplicate_ids')} for r in rows if r['duplicate_ids']]},ensure_ascii=False,indent=2)+'\n')
