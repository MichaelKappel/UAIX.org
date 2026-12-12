"""Current authored-body parity and exact reviewed source identities; scoped review, not independent linguistics."""
from pathlib import Path
import sys,json,hashlib,requests
from lxml import html
R=Path(sys.argv[1]); O=sys.argv[2]; D=Path(__file__).parent; C=R/'.uaix-runtime/content';k='page:tools/ai-memory-package-wizard';sha=lambda x:hashlib.sha256(x.encode()).hexdigest(); read=lambda p:json.loads(p.read_text());base=next(x for x in read(C/'en-US/content.json')['records'] if x['id']==k)['html'];a=html.fragment_fromstring(base,create_parent='div');norm=lambda x:' '.join(x.split());s=requests.Session();s.trust_env=False;review=read(D/'wizard-review.json');assert sha(base)==review['source_sha256'];count=0
for l,entry in review['locales'].items():
 body=read(C/'locales'/f'{l}.json')['content'][k]['content'];assert sha(body)==entry['body_sha256'];b=html.fragment_fromstring(body,create_parent='div');
 for tag in ['h2','p','li','a','code']:assert len(a.xpath('.//'+tag))==len(b.xpath('.//'+tag)),(l,tag)
 assert a.xpath('.//code/text()')==b.xpath('.//code/text()');assert 'reports/advanced-persona-readiness.json' in b.xpath('.//code/text()');assert b.xpath('//*[@id="whole-package-retention"]');assert all(x==y or y==x.replace('/en-us/','/'+l.lower()+'/',1) for x,y in zip(a.xpath('.//a/@href'),b.xpath('.//a/@href'),strict=True));assert body.count('[uaix_ai_memory_package_wizard]')==body.count('[uaix_ai_memory_wizard_entry_paths]')==1
 r=s.get(O+'/'+l.lower()+'/tools/ai-memory-package-wizard/',timeout=30);assert r.status_code==200;doc=html.fromstring(r.content.decode());entrydoc=doc.xpath('//div[contains(concat(" ",normalize-space(@class)," ")," entry-content ")]')[0]
 for x in entrydoc.xpath('.//h2//a|.//h3//a'):
  if norm(x.text_content())=='#' and 'entry-heading__permalink' in x.get('class',''):x.drop_tree()
 for tag in ['h2','p','li']:
  exp=[norm(x.text_content()) for x in b.xpath('.//'+tag)];actual=iter(norm(x.text_content()) for x in entrydoc.xpath('.//'+tag));assert all(any(y==x for y in actual) for x in exp),(l,tag)
 assert set(entry['previous_heading_ids']).issubset(set(doc.xpath('//*[@id]/@id'))),(l,set(entry['previous_heading_ids'])-set(doc.xpath('//*[@id]/@id')));count+=1
print('PASS',count,'complete Wizard authored structure and native readbacks; exact source and review hashes; legacy heading IDs preserved')
