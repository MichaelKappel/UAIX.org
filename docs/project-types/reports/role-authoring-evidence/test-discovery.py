from pathlib import Path
import json,re,urllib.request,urllib.error,xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
import os
R=Path(__file__).resolve().parents[4];P=Path(__file__).resolve().parent;base=os.environ.get('UAIX_TEST_BASE','http://127.0.0.1:18815').rstrip('/');origin='https://uaix.org';logs=[]
def request(path,method='GET',ua='UAIX local audit'):
 try:
  with urllib.request.urlopen(urllib.request.Request(base+path,method=method,headers={'User-Agent':ua}),timeout=20) as r:return r.status,r.read(),r.headers,r.geturl()
 except urllib.error.HTTPError as e:return e.code,e.read(),e.headers,e.geturl()
def ok(label,cond):
 assert cond,label;logs.append('PASS '+label);print(logs[-1],flush=True)
ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9','h':'http://www.w3.org/1999/xhtml'}
code,b,h,u=request('/agent-discovery.json');cat=json.loads(b);ok('public catalog correct release and no unsupported callable endpoints',code==200 and cat['deployment_version']=='2026.12.06.25' and cat['protocol_targets'][0]['callable_endpoint']=='https://uaix.org/api/ag-ui/v1/run' and cat['protocol_targets'][1]['callable_endpoint']=='https://uaix.org/api/mcp' and all(x['callable_endpoint'] is None for x in cat['protocol_targets'][2:]))
for e in cat['resources']:
 path=e['url'].removeprefix(origin);c,b,h,u=request(path);s=BeautifulSoup(b,'html.parser');meta=s.find('meta',attrs={'name':'description'});ld=json.loads(s.find('script',type='application/ld+json').string);ok('public HTML parity '+path,c==200 and u==base+path and len(s.find_all('link',rel='canonical'))==1 and s.find('link',rel='canonical')['href']==e['url'] and meta['content']==e['answer']==ld['description'] and s.find(class_='uaix-answer-summary').get_text(strip=True)==e['answer'] and not s.find('meta',attrs={'name':'robots','content':re.compile('noindex')}))
c,b,h,u=request('/sitemap.xml');idx=ET.fromstring(b);paths=[x.text.removeprefix(origin) for x in idx.findall('s:sitemap/s:loc',ns)];ok('sitemap index includes supplemental and four locale maps',c==200 and len(paths)==5 and '/sitemap-project-tools.xml' in paths)
sets={};alt={}
for path in paths:
 c,b,h,u=request(path);root=ET.fromstring(b);urls=root.findall('s:url',ns);sets[path]={x.find('s:loc',ns).text for x in urls};ok('valid XML unique public URLs '+path,c==200 and len(sets[path])==len(urls) and all('/docs/project-types/reports/' not in x and '/.uai/' not in x for x in sets[path]) and not re.search(rb'>\\t',b))
 for x in urls:
  loc=x.find('s:loc',ns).text;alts={a.attrib['hreflang']:a.attrib['href'] for a in x.findall('h:link',ns)};alt[loc]=alts
allurls=set().union(*sets.values());ok('supplemental sitemap exactly matches catalog',sets['/sitemap-project-tools.xml']=={e['url'] for e in cat['resources']})
# all alternates listed and reciprocal within eligible sitemap entries. Legacy canonical exclusions may expose mismatch.
missing=[(loc,a) for loc,aa in alt.items() for a in aa.values() if a not in allurls];nonrec=[(loc,a) for loc,aa in alt.items() for a in aa.values() if a in alt and loc not in alt[a].values()];ok('all locale sitemap alternates listed and reciprocal',not missing and not nonrec)
for loc in ['en-us','fr-fr','es-es','zh-cn']:
 for sub in ['', 'specification/', 'tools/ai-memory-setup-url-builder/','tools/ai-memory-package-wizard/']:
  path='/'+loc+'/'+sub;c,b,h,u=request(path);s=BeautifulSoup(b,'html.parser');canonical=s.find('link',rel='canonical');robots=s.find('meta',attrs={'name':'robots'});ok('native route '+path,c==200 and canonical is not None and robots is not None)
  if 'noindex' in robots['content']:ok('noindex route excluded '+path,origin+path not in allurls)
  if origin+path in allurls:ok('indexed route canonical '+path,canonical['href']==origin+path and 'noindex' not in robots['content'])
for ua in ['OAI-SearchBot','Claude-SearchBot','Bingbot','Googlebot','PerplexityBot','UnknownCrawler']:
 for path in ['/.uai/index.uai','/docs/project-types/reports/engine-neutral-discovery.md','/docs/project-types/reports/engine-neutral-discovery.html']:
  c,b,h,u=request(path,ua=ua);ok('deny '+ua+' '+path,c==403 and 'UAIX engine-neutral discovery and agent interaction strategy' not in b.decode(errors='ignore'))
for path in ['/.uai/index.uai','/docs/project-types/reports/engine-neutral-discovery.md','/docs/project-types/report-index.json','/.uaix-runtime/bootstrap/app.php','/UAIX.org-v2026.12.06.25-root-deployment.zip']:
 c,b,h,u=request(path,'HEAD');ok('private HEAD '+path,c in (403,404))
c,b,h,u=request('/robots.txt');ok('robots generic policy + private exclusions + sitemap',c==200 and all(x in b for x in [b'User-agent: *',b'Disallow: /.uai/',b'Disallow: /docs/project-types/reports/',b'Sitemap: https://uaix.org/sitemap.xml']))
for path in ['/llms.txt','/llms-full.txt','/visitor-ai-digest.json','/uaix-release.json','/en-us/']:
 c,b,h,u=request(path);ok('discovery catalog/guide cross-link '+path,c==200 and (b'/agent-discovery.json' in b or b'/docs/project-types/agent-discovery.html' in b))
(P/'discovery-tests.txt').write_text('\n'.join(logs)+'\n'+str(len(logs))+' passed\n'+str({k:len(v) for k,v in sets.items()})+'\n');print('TOTAL',len(logs),{k:len(v) for k,v in sets.items()})
