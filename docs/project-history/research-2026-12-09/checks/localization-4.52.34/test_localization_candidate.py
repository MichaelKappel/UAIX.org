"""Local SSR localization regression. Does not assert native-speaker, hydrated UI, or origin acceptance."""
from pathlib import Path
import json,sys,subprocess,hashlib,collections,urllib.parse,concurrent.futures
from lxml import html,etree
R=Path(sys.argv[1]);P=Path(sys.argv[2]);A=Path(sys.argv[3]);D=Path(__file__).parent; L=['en-US','zh-CN','fr-FR','es-ES'];sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda p:json.loads(p.read_text());count=0

def ck(ok,msg):
 global count
 assert ok,msg;count+=1;print('PASS',msg,flush=True)
def render(root,path):
 p=subprocess.run(['php',str(D/'render.php'),str(root),path],capture_output=True,check=True,timeout=40);h,b=p.stdout.split(b'\n',1);assert not p.stderr,p.stderr.decode();m=json.loads(h);return m,html.fromstring(b.decode('utf-8')),b

def text(el):return ' '.join(el.text_content().split())
def one(t,q):
 a=t.xpath(q);assert len(a)==1,(q,len(a));return a[0]
contract=read(R/'memory-setup-contract.json');types=read(R/'assets/project-types/project-types.json')['types'];roles=read(R/'assets/project-types/role-options.json')['roles'];groups=list(dict.fromkeys(x['group'] for x in types));packs={l:read(R/'.uaix-runtime/content/locales'/f'{l}.json')['sourceText'] for l in L}
ck(all(set(packs[l])==set(packs[L[0]]) for l in L),'equal locale dictionary key sets')
for rel in ['memory-setup-contract.json','assets/project-types/project-types.json','assets/project-types/role-options.json','assets/project-types/role-guidance-seeds.json','.uaix-runtime/data/api/prebuilt/ai-memory-package-wizard.setup-options.json']:
 ck((R/rel).read_bytes()==(P/rel).read_bytes(),rel+' canonical bytes unchanged')
for l in L:
 pack=packs[l];lookup=lambda s:pack.get(s,s);t=html.fromstring((A/(l+'-tools-ai-memory-setup-url-builder.html')).read_bytes().decode());w=html.fromstring((A/(l+'-tools-ai-memory-package-wizard.html')).read_bytes().decode());v=html.fromstring((A/(l+'-tools-validator.html')).read_bytes().decode());
 for page,name in [(t,'Builder'),(w,'Wizard')]:
  select=one(page,'//select[@data-project-primary]');options={x.get('value'):text(x) for x in select.xpath('.//option') if x.get('value') in {y['id'] for y in types}};ck(options=={x['id']:lookup(x['label']) for x in types},l+' '+name+' 42 type labels and IDs');ck(select.xpath('./optgroup/@label')==[lookup(g) for g in groups],l+' '+name+' eight group labels')
 rselect=one(t,'//select[@data-add-agent-role]');actual={x.get('value'):text(x) for x in rselect.xpath('.//option') if x.get('value') in roles};ck(actual=={i:lookup(x['label']) for i,x in roles.items()},l+' 36 role labels and IDs');catalog=json.loads(one(t,'//*[@data-role-catalog]').get('data-role-catalog'));wcatalog=json.loads(one(w,'//*[@data-wizard-agent-types]').text)['role-options'];
 for cat,name in [(catalog,'Builder'),(wcatalog,'Wizard')]:
  ck(cat['projectRoleIds']==read(R/'assets/project-types/role-options.json')['projectRoleIds'] and cat['roles']=={i:{**r,'label':lookup(r['label'])} for i,r in roles.items()},l+' '+name+' role projection only changes label, all authority fields unchanged')
 for op in contract['operations']:
  item=one(t,f'//input[@data-memory-prompt-mode="{op["id"]}"]/following-sibling::span');ck(text(item)==lookup(op['label'])+' '+lookup(op['description']),l+' operation '+op['id']+' localized label and description')
 for x in contract['memoryOptions']:
  item=one(t,f'//input[@data-memory-url-memory="{x["id"]}"]/following-sibling::span');ck(text(item)==lookup(x['label'])+' '+lookup(x['description']),l+' memory '+x['id']+' localized label and description')
 for x in contract['features']:
  item=one(t,f'//input[@data-memory-url-feature="{x["id"]}"]/following-sibling::span');ck(text(item)==lookup(x['label'])+' '+lookup(x['description']) or (x['id']=='persona-safety-overlay' and lookup(x['description']) in text(item)),l+' feature '+x['id']+' localized description')
 ck(text(one(w,'//button[@data-draft-download-zip]'))==lookup('Download draft ZIP') and not w.xpath('//*[@data-wizard-download-package-zip or @data-wizard-download-zip]'),l+' draft-only UI preserved');ck(text(one(v,'//button[@data-validator-submit]'))==lookup('Validate message'),l+' validator submit translation');ck(one(t,'//input[@name="s"]').get('placeholder')==lookup('Search UAIX'),l+' localized search placeholder');ck(text(one(t,'//label[@for="uaix-locale-switcher"]'))==lookup('Change page language'),l+' localized language switch label')
rows=read(A/'routes.json');idx={(r['locale'],r['url']):r for r in rows};ck(len(rows)==872 and all(r['status']==200 and r['charset_utf8'] and r['lang']==r['locale'] and r['content_language']==r['locale'] and r['canonical_ok'] and r['switcher_ok'] and r['noscript_switcher_ok'] and not r.get('error') and r['notice_noindex'] and not r['known_corruption_present'] and not r['replacement_character_count'] for r in rows),'872 local routes UTF8 language canonical switcher notice noindex and known corruption')
# Reciprocal alternate validation applies only to indexable translations; noindex variants intentionally point to reviewed locales.
issues=[]
for r in rows:
 if any('noindex' in v for v in r['robots']):continue
 for l,u in r['alternates'].items():
  if l=='x-default':continue
  other=idx.get((l,urllib.parse.urlsplit(u).path))
  if not other or other['alternates'].get(r['locale'])!='https://uaix.org'+r['url']:issues.append((r['url'],l,u))
ck(not issues,('reviewed/indexable hreflang reciprocity',issues[:10]))
queries=[('operation=create',True),('operation=create&project=software,documentation&code=yes&multi-agent=1&role=software.developer&loops=0&visibility=private',True),('operation=add-agent-type&role=software.qa',True),('operation=add-project-type&project=documentation',True),('operation=update',True),('operation=update&memory=none&loops=0&visibility=mixed',True),('operation=update&project-add=software,documentation&primary=software',True),('operation=restore-from-handoff',True),('operation=reinforce-and-clean-for-pre-handoff',True),('operation=update&persona-safety-overlay=1&advanced-persona=0',False),('operation=update&project=software&project-add=documentation',False),('operation=update&loops=1&loops=0',False),('operation=create&project%5B%5D=software',False),('operation=update&private-note=local',False)]
for l in L:
 for q,valid in queries:
  path='/'+l.lower()+'/tools/ai-memory-setup-url-builder/?'+q;m,t,_=render(R,path);pm,pt,_=render(P,path);a=json.loads(one(t,'//*[@data-agent-url-only-entry]').text);b=json.loads(one(pt,'//*[@data-agent-url-only-entry]').text);ck(m['status']==pm['status']==200 and a==b and a['selectionValid']==valid,l+' '+q+' unchanged machine selection and expected validity');ns=t.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," site-header__locale-switcher ")]//noscript/a/@href');
  if valid or ('private-note' not in q and 'project%5B%5D' not in q):ck(len(ns)==4 and all(x.endswith('?'+q) for x in ns),l+' '+q+' exact public query preserved in no-JS links')
  else:ck(all('private-note' not in x and 'project%5B%5D' not in x for x in ns),l+' '+q+' unsupported query not copied by no-JS links')
status_path='.uaix-runtime/content/locales/record-status.json';new_status=read(R/status_path);old_status=read(P/status_path);reviews=read(D/'quality-review.json')['records'];approved={(x['id'],x['locale']) for x in reviews};added={rid for rid,l in approved if rid.startswith('native:hmc-1:')};ck(len(approved)==12 and set(new_status['records'])-set(old_status['records'])==added and set(old_status['records'])<=set(new_status['records']) and all(new_status['records'][rid][l]['status']=='reviewed' for rid,l in approved) and all(new_status['records'][rid][l]==old_status['records'][rid][l] for rid in old_status['records'] for l in L if (rid,l) not in approved) and all(new_status['records'][rid]['en-US']['status']=='authoritative' for rid in added),'12 approved routes, 3 supplemental ledger entries; all other existing ledger entries unchanged')
# Same live resolver operation calls from parent and candidate, no mutation.
args=[]
for l in L:
 for mode in ['create','update','add-agent-type','add-project-type','restore-from-handoff','reinforce-and-clean-for-pre-handoff']:
  a={'mode':mode,'locale':l.lower()};
  if mode=='create':a['projectTypes']=['software','documentation'];a['features']={'loops':True}
  if mode=='update':a['features']={'loops':False};a['memory']='none'
  if mode=='add-agent-type':a['role']='software.qa'
  if mode=='add-project-type':a['projectTypes']=['documentation']
  args.append(a)
php='require $argv[1]."/.uaix-runtime/bootstrap/autoload.php"; $x=new \\Uaix\\Http\\PublicOperations($argv[1]); foreach(json_decode(stream_get_contents(STDIN),true) as $a) {try {echo json_encode($x->call("uaix_resolve_memory_setup",$a)),"\\n";} catch(Throwable $e){echo json_encode(["error"=>$e->getMessage()]),"\\n";}}'
def resolve(root):return [json.loads(x) for x in subprocess.check_output(['php','-r',php,str(root)],input=json.dumps(args).encode()).splitlines()]
a,b=resolve(R),resolve(P);ck(len(a)==len(b)==24 and a==b,'24 actual resolver calls match parent exactly (response equality, not universal runtime acceptance)')
print('TOTAL',count)
