"""Run with a verified root and output JSON path. Local PHP CLI and prior 872-route evidence only; no HTTP/browser/linguistic acceptance."""
from pathlib import Path
from lxml import html
import subprocess,json,hashlib,collections,urllib.parse,sys
R=Path(sys.argv[1]).resolve();C=R/'docs/project-history/research-2026-12-09';D=C/'checks/localization-4.52.25';L=['en-US','zh-CN','fr-FR','es-ES'];sha=lambda b:hashlib.sha256(b).hexdigest()
read=lambda p:json.loads(p.read_text())
types=read(R/'assets/project-types/project-types.json')['types'];roles=read(R/'assets/project-types/role-options.json')['roles'];contract=read(R/'memory-setup-contract.json')
a={}
for l in L:
 p=subprocess.run(['php',str(D/'render.php'),str(R),'/'+l.lower()+'/tools/ai-memory-setup-url-builder/'],capture_output=True,check=True,timeout=30);m,b=p.stdout.split(b'\n',1);assert json.loads(m)['status']==200 and not p.stderr;t=html.fromstring(b.decode());text=lambda el:' '.join(el.text_content().split())
 ptypes={x.get('value'):text(x) for x in t.xpath('//select[@data-project-primary]//option')};rroles={x.get('value'):text(x) for x in t.xpath('//select[@data-add-agent-role]//option') if x.get('value')};ops={x['id']:text(t.xpath(f'//input[@data-memory-prompt-mode="{x["id"]}"]/following-sibling::span')[0]) for x in contract['operations']};a[l]={'render_sha256':sha(b),'project_options':ptypes,'role_options':rroles,'operations':ops}
 for k,ids in [('project_options',{x['id'] for x in types}),('role_options',set(roles))]: assert ids<=set(a[l][k]);assert all(a[l][k][i] for i in ids)
for l in L[1:]:
 for k in ['project_options','role_options','operations']:
  assert set(a[l][k])==set(a[L[0]][k]);a[l][k+'_equal_to_en']=[i for i in a[l][k] if a[l][k][i]==a[L[0]][k][i]]
 print(l,[(k,len(a[l][k]),a[l][k+'_equal_to_en']) for k in ['project_options','role_options','operations']])
r=read(D/'routes.json');idx={x['url']:x for x in r};noindex=lambda x:any('noindex' in v for v in x['robots']);indexable=[x for x in r if not noindex(x)];edges=[];miss=[];noidx=[];wrong=[]
for x in indexable:
 for l,u in x['alternates'].items():
  path=urllib.parse.urlsplit(u).path;other=idx.get(path)
  if l=='x-default':
   if not other or other['locale']!='en-US':wrong.append((x['url'],l,u));continue
  edges.append((x['url'],l,u))
  if not other or other['alternates'].get(x['locale'])!='https://uaix.org'+x['url']:miss.append((x['url'],l,u))
  if other and noindex(other):noidx.append((x['url'],l,u))
assert not miss and not wrong
print('indexable',len(indexable),'noindex',len(r)-len(indexable),'edges',len(edges),'noindex targets',len(noidx),'notices',sum(x['availability_notice'] for x in r),'noindex without notices',sum(noindex(x) and not x['availability_notice'] for x in r))
result={'scope':'4 new local PHP CLI renders with same selectors as old label comparison; derived alternate edge analysis of previously retained 872 route receipt; equality not linguistic quality; no live HTTP/browser','builder':a,'catalog_counts':{'types':len(types),'roles':len(roles),'operations':len(contract['operations'])},'route_receipt_sha256':sha((D/'routes.json').read_bytes()),'route_analysis':{'routes':len(r),'indexable':len(indexable),'noindex':len(r)-len(indexable),'availability_notices':sum(x['availability_notice'] for x in r),'indexable_alternate_edges_excluding_x_default':len(edges),'missing_reciprocal_edges':miss,'indexable_edges_to_noindex_targets':noidx,'wrong_x_default':wrong,'canonical_failures':sum(not x['canonical_ok'] for x in r),'switcher_failures':sum(not x['switcher_ok'] for x in r),'noscript_switcher_failures':sum(not x['noscript_switcher_ok'] for x in r)}}
Path(sys.argv[2]).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
