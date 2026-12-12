"""Read-only loopback link inventory. External links and non-HTML API targets not exercised here."""
import sys,collections,json,concurrent.futures,urllib.parse,threading
from pathlib import Path
from lxml import html
import requests
R=Path(sys.argv[1]);origin=sys.argv[2];out=Path(sys.argv[3]);assert urllib.parse.urlsplit(origin).hostname=='127.0.0.1';D=Path(__file__).parent;routes=json.loads((D.parent/'localization-4.52.38/routes.json').read_text());local=threading.local()
def get(path):
 if not hasattr(local,'s'):local.s=requests.Session();local.s.trust_env=False
 return local.s.get(origin+path,timeout=30,allow_redirects=False)
def inspect(row):
 path=row['url'];r=get(path);assert r.status_code==200;d=html.fromstring(r.content.decode());return path,set(d.xpath('//*[@id]/@id'))|set(d.xpath('//a[@name]/@name')),d.xpath('//a[@href]/@href')
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:pages=list(pool.map(inspect,routes))
ids={path:identifiers for path,identifiers,_ in pages};targets=collections.defaultdict(set);external=0;skipped=0
for path,_,links in pages:
 for href in links:
  u=urllib.parse.urlsplit(urllib.parse.urljoin('https://uaix.org'+path,href))
  if u.scheme not in ('http','https') or u.hostname not in ('uaix.org','www.uaix.org','uiax.org','www.uiax.org'):external+=1;continue
  if u.query:skipped+=1;continue
  targets[(u.path or '/',urllib.parse.unquote(u.fragment))].add(path)
# Check only known native and public static destinations; unknown paths fetched with GET
# only if clearly content paths, never MCP/action/tool operation endpoints.
missing=[];unknown=[];ok=0;count=0
for (path,frag),sources in targets.items():
 if path in ids:
  ok+=1
  if frag and frag not in ids[path]:missing.append({'target':path+'#'+frag,'source_count':len(sources),'examples':sorted(sources)[:3]})
 elif path=='/' or path.startswith(('/wp-json/','/api/','/.well-known/')):count+=1 # separately covered API/public discovery
 elif path.startswith(('/assets/','/downloads/','/docs/','/schemas/','/examples/','/spec/')) or path.endswith(('.json','.md','.txt','.html','.zip','.pdf','.png','.webp','.svg')):
  p=R/path.lstrip('/');
  if p.is_file():
   ok+=1
   if frag and p.suffix.lower() in ('.html','.htm'):
    d=html.fromstring(p.read_bytes());a=set(d.xpath('//*[@id]/@id'))|set(d.xpath('//a[@name]/@name'))
    if frag not in a:missing.append({'target':path+'#'+frag,'source_count':len(sources),'examples':sorted(sources)[:3]})
  else:unknown.append({'target':path+('#'+frag if frag else ''),'source_count':len(sources),'examples':sorted(sources)[:3]})
 else:unknown.append({'target':path+('#'+frag if frag else ''),'source_count':len(sources),'examples':sorted(sources)[:3]})
# Unknown path status checks, local loopback only, no query and no action/API routes.
paths=sorted(set(x['target'].split('#')[0] for x in unknown));status={}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
 for path,r in zip(paths,pool.map(get,paths),strict=True):status[path]={'status':r.status_code,'location':r.headers.get('Location')}
for x in unknown:x.update(status[x['target'].split('#')[0]])
result={'native_pages':len(pages),'unique_local_link_targets':len(targets),'resolved_native_or_static_targets':ok,'query_link_occurrences_skipped':skipped,'external_or_non_http_link_occurrences_skipped':external,'api_and_root_targets_separate':count,'missing_fragment_candidates':missing,'other_targets':unknown};out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print('link inventory:',len(targets),'unique; fragments',len(missing),'other paths',len(unknown),'HTTP statuses',dict(collections.Counter(x['status'] for x in unknown)))
