"""Read-only current source/body pins, exact machine examples, and optional actual native readback."""
import sys,json,hashlib,urllib.parse,collections
from pathlib import Path
from lxml import html
import requests
R=Path(sys.argv[1]); origin=sys.argv[2] if len(sys.argv)>2 else None; C=R/'.uaix-runtime/content'; D=Path(__file__).parent; read=lambda p:json.loads(p.read_text());sha=lambda s:hashlib.sha256(s.encode()).hexdigest();parse=lambda s:html.fragment_fromstring(s,create_parent='div');norm=lambda s:' '.join(s.split());E={r['id']:r['html'] for r in read(C/'en-US/content.json')['records']}; packs={l:read(C/'locales'/f'{l}.json')['content'] for l in ('en-US','fr-FR','es-ES','zh-CN')}; rows=read(D/'locale-contract-review.json');s=requests.Session();s.trust_env=False; n=0
for row in rows:
 l,k,sh,bh=row;source=E[k];body=packs[l][k]['content'];assert sha(source)==sh and sha(body)==bh,(l,k,'stale targeted review');a,b=map(parse,(source,body));
 if (l,k)==("zh-CN","page:guides/long-running-goal-execution"):assert collections.Counter(a.xpath(".//code/text()"))==collections.Counter(b.xpath(".//code/text()")) # same literals, localized sentence order
 elif k!='page:tools/uai-memory-management':assert a.xpath('.//code/text()')==b.xpath('.//code/text()'),(l,k,'source code drift')
 else:
  assert 'do not archive or journal by default' in body and 'operation=update' in body and '3.198.0' in body
  assert [x.replace('/'+l.lower()+'/','/en-us/') for x in b.xpath('.//code/text()')]==a.xpath('.//code/text()'),(l,k,'prompt drift')
 assert a.xpath('.//script/text()')==b.xpath('.//script/text()'),(l,k,'machine script drift')
 for script in b.xpath('.//script[@type="application/json" or @type="application/ld+json"]/text()'):json.loads(script)
 if origin:
  assert urllib.parse.urlsplit(origin).hostname in ('127.0.0.1','localhost');r=s.get(origin+'/'+l.lower()+'/'+k.removeprefix('page:')+'/',timeout=30);assert r.status_code==200;doc=html.fromstring(r.content.decode());entry=doc.xpath('//div[contains(concat(" ",normalize-space(@class)," ")," entry-content ")]')[0]
  for x in entry.xpath('.//h2//a|.//h3//a'):
   if norm(x.text_content())=='#' and 'entry-heading__permalink' in x.get('class',''):x.drop_tree()
  for tag in ['h2','h3','p','li','tr']:
   expected=[norm(x.text_content()) for x in b.xpath('.//'+tag)];actual=iter(norm(x.text_content()) for x in entry.xpath('.//'+tag));assert all(any(y==x for y in actual) for x in expected),(l,k,tag,'authored readback mismatch')
  for script in b.xpath('.//script/text()'):assert script in entry.xpath('.//script/text()'),(l,k,'machine script not emitted')
 n+=1
print('PASS',n,'targeted source/body pins and exact machine content;',n if origin else 0,'actual HTTP authored readbacks; not independent linguistic acceptance')
