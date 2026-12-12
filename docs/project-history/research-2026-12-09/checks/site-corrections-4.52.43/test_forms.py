from pathlib import Path
import sys,json,hashlib,requests
from lxml import html
R=Path(sys.argv[1]);O=sys.argv[2];D=Path(__file__).parent;w=json.loads((D/'wizard-default-review.json').read_text());rows=[];sha=lambda s:hashlib.sha256(s.encode()).hexdigest();s=requests.Session();s.trust_env=False
for r in w['forms']:
 l=r['locale'];p=R/'.uaix-runtime/data/wizard'/f'ai-memory-package-wizard.form.{l}.html';t=html.fragment_fromstring(p.read_text(),create_parent='div');resp=s.get(O+'/'+l.lower()+'/tools/ai-memory-package-wizard/',timeout=30);assert resp.status_code==200;q=html.fromstring(resp.content.decode());
 def fields(x):return [(n.get('data-wizard-field'),n.tag,n.get('type'),n.get('value'),n.text_content() if n.tag=='textarea' else '',n.get('checked'),[(o.get('value'),o.get('selected')) for o in n.xpath('.//option')]) for n in x.xpath('.//*[@data-wizard-field]')]
 a,b=fields(t),fields(q);assert len(a)==len(b)==145;filtered=[]
 for x,y in zip(a,b,strict=True):
  assert x[:6]==y[:6],(l,x[0]);
  if x[6]!=y[6]:
   assert x[0] in ['target_environment','package_target','deployment_strategy'] and all(i in x[6] for i in y[6]),(l,x[0]);filtered.append(x[0])
 for k,d in w['known_retired_fingerprints'].items():
  matches=q.xpath(f'//*[@data-wizard-field="{k}"]');assert len(matches)==1 and sha(matches[0].text_content())!=d
 rows.append({'locale':l,'field_count':145,'field_identity_and_default_readback':True,'native_option_filtering':filtered,'retired_default_identity_absent':10})
(D/'form-readback.json').write_text(json.dumps({'forms':rows,'scope':'Actual server HTML; native option filtering permitted only in three named fields; no browser hydration.'},ensure_ascii=False,indent=2)+'\n');print('PASS',len(rows)*145,'actual field elements and defaults;',10*len(rows),'retired identity negatives')
