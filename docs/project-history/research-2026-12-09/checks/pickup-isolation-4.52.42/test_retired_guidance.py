"""Source-derived retired guidance regression, no retired prose stored in fixtures.
Run with verified previous root and current HTTP loopback. Checks scoped changed instructions.
"""
import hashlib,json,re,unicodedata,sys,urllib.parse
from pathlib import Path
from lxml import html
import requests
R,P=map(Path,sys.argv[1:3]);origin=sys.argv[3];assert urllib.parse.urlsplit(origin).hostname=='127.0.0.1';D=Path(__file__).parent
load=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest();norm=lambda x:' '.join(unicodedata.normalize('NFKC',x).casefold().split())
def body(root,l,r):
 p=root/'.uaix-runtime/content';return next(x['html'] for x in load(p/'en-US/content.json')['records'] if x['id']==r) if l=='en-US' else load(p/'locales'/f'{l}.json')['content'][r]['content']
def visible(s):
 t=html.fragment_fromstring(s,create_parent='div')
 for n in t.xpath('.//script|.//style|.//code|.//pre'):n.drop_tree()
 return norm(t.text_content())
controls=[]
def check(old,new,loc):
 old=norm(old);new=norm(new);assert old and old not in new,loc
 h=sha(old.encode());n=len(old)
 # In-memory reintroduction of the actual retired segment; store only its fingerprint.
 assert sha((new+' '+old)[-n:].encode())==h
 assert sha(norm(' \n '.join(old.upper().split())).encode())==h
 controls.append({'source_locator':loc,'normalized_chars':n,'sha256':h})
s=requests.Session();s.trust_env=False
for l in ['en-US','fr-FR','es-ES','zh-CN']:
 for suffix in ['changelog-uai','next-recursive-prompt-uai']:
  r='page:ai-memory/uai-files/'+suffix;old=body(P,l,r);new=body(R,l,r);p=html.fragment_fromstring(old,create_parent='div');path='/'+l.lower()+'/ai-memory/uai-files/'+suffix+'/';a=s.get(origin+path,timeout=30);assert a.status_code==200
  if suffix=='changelog-uai':ids=[8,11,14,19,20,22,27,29,34,35] if l!='zh-CN' else [9,11,15,16]
  else:ids=[j+(l!='en-US') for j in [12,14,31,45]] if l!='zh-CN' else [16]
  for j in ids:
   retired=p.xpath('//p|//li|//td')[j].text_content();check(retired,visible(new),f'{l}:{r}:block-{j}');assert norm(retired) not in visible(a.text),(l,r,j,'actual rendered old prose')
path='assets/js/ai-memory-wizard-strings.json';a,b=load(P/path),load(R/path)
for j in [60,1020,1233,1839]:check(a['strings'][j],b['strings'][j],f'{path}:string-{j}')
path='.uaix-runtime/data/api/prebuilt/ai-memory-package-wizard.json';a,b=load(P/path),load(R/path)
for x,y in zip(a['bundles'],b['bundles']):
 if x['lifecycle']!=y['lifecycle']:
  check(x['lifecycle'],y['lifecycle'],f'{path}:{x["id"]}:lifecycle');assert norm(x['lifecycle']) not in norm(next(f['content'] for f in y['files'] if f['path']=='README.md'))
path='assets/agent-setup-guidance/files.txt';a=(P/path).read_text().splitlines();b=(R/path).read_text();ids=[i for i,v in enumerate(a) if v.strip() and v not in b];assert len(ids)==1;check(a[ids[0]],b,f'{path}:line-{ids[0]+1}')
print('PASS',len(controls),'source-derived retired guidance reinjection/normalization controls');(D/'retired-guidance-fingerprints.json').write_text(json.dumps({'checks':len(controls),'fingerprints':controls,'scope':'Exact normalized changed segments, not semantic detection; source and rendered guide checks, current Wizard string pool and lifecycle, file guidance.'},indent=2)+'\n')
