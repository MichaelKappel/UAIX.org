"""Read-only current source/body pins, exact machine examples, and optional actual native readback."""
import sys,json,hashlib,urllib.parse,collections,re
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

# Full current source/locale mechanical parity. These allowances preserve known, deliberate
# reading-aid notes and locale-specific routes in the current copyable English prompt.
# Mechanical equality is not an independent or complete linguistic review.
TAGS=('h2','h3','p','li','tr','a','code','script','pre','table')
def href_key(x):return re.sub(r'^(https://uaix.org)?/(?:en-us|fr-fr|es-es|zh-cn)/',r'\1/LOCALE/',x)
def sig(d,k,locale):
 notes=d.xpath('.//p[@class="uaix-localized-authority-note"]')
 if notes:
  assert locale!='en-US' and len(notes)==1 and d.xpath('.//p')[0] is notes[0] and not notes[0].xpath('.//a|.//code|.//script'),(locale,k,'unexpected authority note')
  notes[0].drop_tree()
 code=d.xpath('.//code/text()')
 if k=='page:tools/uai-memory-management':code=[x.replace('/'+locale.lower()+'/','/en-us/') for x in code]
 return (tuple(len(d.xpath('.//'+t)) for t in TAGS),collections.Counter(map(href_key,d.xpath('.//a/@href'))),collections.Counter(code),d.xpath('.//script/text()'))
# The six supplemental records use the existing English locale mirror for this comparison.
all_sources={**E,**{k:r['content'] for k,r in packs['en-US'].items() if k not in E}}
assert len(E)==211 and len(all_sources)==217
for k,r in packs['en-US'].items():
 if k in E:assert r['content']==E[k],(k,'stale English runtime overlay')
retired_hashes=set(['0232160c02ee2ee95b52bad85a52e23cc757cd051978a29490b07ce4004d399e', '106d3da502f0581f3244d3d53568f1fd72dbc5c07fc130854ea84227b7b8e5a7', '1cfdd2e9797c9549ca493ac884430de09f6770068ca4ec028bb7cf2f0390d247', '271c14a2e0f659a5a285140986ab2406c413d4e84367c1f515ef983bca0b44b5', '4650a30d5afcf4f5cc1e2dd879d58ce276cf09334099ad9208fa73ff9c2960b1', '51457e9ec44ace9e333d31fdf8fa0e9dcc99e82834f5aaf5c2b25b86d9c47dda', '51d7d847315852739b451c4185a5a3462ce16b018bb02a50ef8b020cec8484f8', '60bd3a24d4789e912727afacd62b6b6d08b5018ff0607170795400912f9d0181', '724bbaf7f947c9415c646e7c2b3a76f21d2ac77b872c5e9fbc7c5af366d35a16', '845fe621b4b185b89d8bec458122eb177460e5c2f08db672a686cabf2a2c47b5', '8d99c0394c5337fbfdaca93143158d438eddb443c9db56bb1b527f3877ef49f2', 'a24cdedf9350538e2625d55910999eefba735686b18b49c815a50fc031ec8d83', 'aa01797497d7423f96ab9f1787d402551748436e7c20be9c59288bf12bee2d98', 'b506ad19cf282183c4b606e6abcc8eaec8013c37eba61c168083383825241b22', 'b9d63b7c48866c72c713c194d70f840d408fd599fd2b04238d3c40bed2fa162c', 'dacc302507ba41e3d3bcac0e9d99c80aea3e61549e0af71472246051300faac0', 'e0660632ab10ae6e11ceebf44e7fce23dca6a0fe7511c8bc0590c630790012be', 'e8ae24c0180da2a6ef77d698101d1ea89fd43c7a55e822ef4f6dbb8ff08a25d9', 'e9f442214ca495760b4f8a75f069a635ac3ceb0bb2902976dd09a36adb1c43b5', 'f14b3d376413063429376161224511d893273fccd7a30be29961984e3ad02384'])
def retired(d):return {sha(norm(x.text_content())) for x in d.xpath('.//p|.//li')} & retired_hashes
count=0;note_count=0
for k,source in all_sources.items():
 a=parse(source);assert not retired(a),(k,'retired source instruction');ss=sig(a,k,'en-US')
 for l in ('fr-FR','es-ES','zh-CN'):
  b=parse(packs[l][k]['content']);assert not retired(b),(l,k,'retired localized instruction')
  note_count+=len(b.xpath('.//p[@class="uaix-localized-authority-note"]'))
  assert sig(b,k,l)==ss,(l,k,'normalized authored structure/link/code/script mismatch')
  count+=1
assert count==651
# A repinned short body or a replaced destination must not pass the structural gate.
k='page:governance/changelog';ss=sig(parse(E[k]),k,'en-US');b=parse(packs['fr-FR'][k]['content']);b.xpath('.//li')[0].drop_tree();assert sig(b,k,'fr-FR')!=ss
b=parse(packs['es-ES'][k]['content']);b.xpath('.//a')[0].set('href','/invalid-substitute/');assert sig(b,k,'es-ES')!=ss
print('PASS',count,'normalized structural comparisons,',note_count,'intentional authority notes;',len(retired_hashes),'retired paragraph identities absent; 2 structural negatives')
