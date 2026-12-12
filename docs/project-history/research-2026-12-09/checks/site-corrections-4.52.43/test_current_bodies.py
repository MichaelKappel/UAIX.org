"""Fresh source/translation identity, complete authored markup and actual HTTP readback.
Structural equality is necessary for these reconstructed records, not a linguistic proof.
"""
import sys,json,hashlib,re,copy,collections,concurrent.futures,threading
from pathlib import Path
from lxml import html,etree
import requests
R=Path(sys.argv[1]);origin=sys.argv[2];D=Path(__file__).parent;read=lambda p:json.loads(p.read_text());sha=lambda s:hashlib.sha256(s.encode() if isinstance(s,str) else s).hexdigest();C=R/'.uaix-runtime/content';E={r['id']:r for r in read(C/'en-US/content.json')['records']};packs={l:read(C/'locales'/f'{l}.json') for l in ['en-US','fr-FR','es-ES','zh-CN']};review=read(D/'guide-review.json');session=requests.Session();session.trust_env=False
# Compare exact source and review-body hashes, full section counts, code and machine script contents.
parse=lambda s:html.fragment_fromstring(s,create_parent='div');norm=lambda s:' '.join(s.split());checks=[]
def check_record(row,source,body):
 assert sha(source)==row['english_body_sha256'] and sha(body)==row['localized_body_sha256'],'stale review basis'
 a,b=map(parse,(source,body));
 for tag in ['h2','h3','li','p','tr','a','pre','code','script']:assert len(a.xpath('.//'+tag))==len(b.xpath('.//'+tag)),(row['record'],tag)
 for xp in ['.//code/text()','.//pre/text()','.//script/text()']:assert a.xpath(xp)==b.xpath(xp),(row['record'],xp)
 for i,j in zip(a.xpath('.//a/@href'),b.xpath('.//a/@href'),strict=True):assert j==i or i.startswith('/en-us/') and j==i.replace('/en-us/','/'+row['locale'].lower()+'/',1),(i,j)
 return b
for row in review:
 l,k=row['locale'],row['record'];p=packs[l]['content'][k];source=E[k]['html'];body=p['content'];b=check_record(row,source,body);u='/'+l.lower()+'/'+k.removeprefix('page:')+'/';resp=session.get(origin+u,timeout=30);assert resp.status_code==200;doc=html.fromstring(resp.content.decode());entry=doc.xpath('//div[contains(concat(" ",normalize-space(@class)," ")," entry-content ")]')[0];
 # Compare all source-authored headings and body paragraphs in order, ignoring only permalink chrome.
 for x in entry.xpath('.//a[contains(@class,"heading-anchor") or contains(@class,"entry-heading__permalink")]'):x.drop_tree()
 # Renderer may add headings' permalink anchor under a different class; remove only the # link with a same-heading id target.
 for x in entry.xpath('.//h2//a|.//h3//a'):
  if norm(x.text_content())=='#' and x.get('href','').startswith('#'):x.drop_tree()
 for tag in ['h2','h3','p','li','tr']:
  expected=[norm(x.text_content()) for x in b.xpath('.//'+tag)];actual=[norm(x.text_content()) for x in entry.xpath('.//'+tag)];
  # allow additional generated notes and code-copy/accessible chrome; authored text must appear exactly in sequence
  it=iter(actual); assert all(any(y==x for y in it) for x in expected),(l,k,tag,[(x) for x in expected if x not in actual][:2])
 checks.append({'locale':l,'record':k,'full_source_counts':True,'review_hashes':True,'actual_heading_paragraph_list_table_readback':True})
 for s,c in [(source+' ',body),(source,body+' ')]:
  try:check_record(row,s,c)
  except AssertionError:pass
  else:raise AssertionError('changed source or translation still accepted')
# Synthetic omissions with consistently repinned identity must still fail structural completeness.
r=review[0];a=E[r['record']]['html'];b=packs[r['locale']]['content'][r['record']]['content'];t=parse(b);t.xpath('.//h2')[0].drop_tree();bad=''.join(etree.tostring(x,encoding='unicode',method='html') for x in t);rep={**r,'localized_body_sha256':sha(bad)}
try:check_record(rep,a,bad)
except AssertionError:pass
else:raise AssertionError('shortened body accepted')
print('PASS',len(checks),'actual full authored bodies;',2*len(checks)+1,'review-freshness/omission negatives');(D/'body-readback.json').write_text(json.dumps({'records':checks,'freshness_negatives':2*len(checks)+1,'scope':'Deterministic source/translation identity, full structure and actual rendered authored text; not independent linguistic or semantic certification.'},ensure_ascii=False,indent=2)+'\n')
