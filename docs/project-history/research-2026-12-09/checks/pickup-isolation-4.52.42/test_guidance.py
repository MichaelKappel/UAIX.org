"""Purpose-bound retention consistency on current local candidate, not independent pickup or browser acceptance."""
import sys,json,hashlib,zipfile,gzip,re,concurrent.futures,urllib.parse,threading,subprocess,collections,base64
from pathlib import Path
from lxml import html,etree
import requests
R,P=map(Path,sys.argv[1:3]); O,B=sys.argv[3:5]; D=Path(__file__).parent; load=lambda p:json.loads(p.read_text()); sha=lambda b:hashlib.sha256(b).hexdigest(); norm=lambda s:' '.join(s.split()); policy=load(D.parent/'purpose-bound-guidance-4.52.41/policy-translations.json'); review=load(D/'localized-defect-review.json'); targets={(x['locale'],x['record']):x for x in review['changes']}; C=R/'.uaix-runtime/content'; prior=P/'.uaix-runtime/content'; L=list(policy); results=[];local=threading.local();
def get(o,path):
 if not hasattr(local,'session'):local.session=requests.Session();local.session.trust_env=False
 return local.session.get(o+path,timeout=40,allow_redirects=False)
def clean(t):
 for n in t.xpath('//*[@nonce]'):n.attrib.pop('nonce',None)
 for n in t.xpath('//*[@data-uaix-package-version]'):
  v=n.get('data-uaix-package-version');n.set('data-uaix-package-version','PACKAGE');n.text=(n.text or '').replace(v,'PACKAGE')
 return etree.tostring(t,method='html',encoding='utf-8')
def route(row):
 path=row['url'];l=row['locale'];a,b=get(O,path),get(B,path);assert a.status_code==b.status_code==200,(path,a.status_code,b.status_code);assert a.headers.get('X-UAIX-Package-Version')=='4.52.42' and a.headers.get('Content-Language')==l,path
 t,p=map(lambda x:html.fromstring(x.content.decode('utf-8')),(a,b));assert t.xpath('//*[@data-uaix-package-version]/@data-uaix-package-version')==['4.52.42'],path
 for q in ['//link[@rel="canonical"]/@href','//link[@rel="alternate"]/@href','//meta[@name="robots"]/@content']:
  assert t.xpath(q)==p.xpath(q),(path,q)
 assert not t.xpath('//*[contains(@class,"uaix-locale-availability-notice")]'),path
 oldids=set(p.xpath('//*[@id]/@id'));newids=set(t.xpath('//*[@id]/@id'));missing=sorted(oldids-newids);assert not missing,(path,'lost fragment',missing)
 key=(l,row['record']);x=targets.get(key)
 if x:
  assert [norm(n.text_content()) for n in t.xpath('//*[@id="pickup-evidence-boundary"]')]==[norm(x['note'])],(path,'policy readback')
 if x:
  # Existing authored code/links/scripts preserved in canonical source; generated UI may carry new bundle identity.
  assert all(v in t.xpath('//a/@href') or v.replace('v0.1.13.zip','v0.1.14.zip') in t.xpath('//a/@href') for v in p.xpath('//a/@href')),(path,'lost links')
 changed=clean(t)!=clean(p)
 return {'url':path,'locale':l,'status':200,'authored_target':bool(x),'policy_readback':bool(x),'rendered_change':changed,'preserved_ids':len(oldids),'indexable':not any('noindex' in s for s in t.xpath('//meta[@name="robots"]/@content'))}
rows=load(P/'docs/project-history/research-2026-12-09/checks/localization-4.52.38/routes.json');assert len(rows)==872
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool: routes=list(pool.map(route,rows))
print('PASS',len(routes),'actual HTTP route pairs',flush=True)
# Exact authored records, including text/links/scripts and stable identifiers, checked against trusted parent.
def records(root,l):
 c=root/'.uaix-runtime/content';return ({r['id']:r['html'] for r in load(c/'en-US/content.json')['records']} if l=='en-US' else {k:v['content'] for k,v in load(c/'locales'/f'{l}.json')['content'].items()})
for l in L:
 a,b=records(R,l),records(P,l);assert a.keys()==b.keys();assert {k for k in a if a[k]!=b[k]}=={k for loc,k in targets if loc==l}
 for k in a:
  if a[k]==b[k]:continue
  x=targets[l,k];assert sha(a[k].encode())==x['candidate_body_sha256'] and sha(b[k].encode())==x['source_body_sha256']
  n,o=[html.fragment_fromstring(v,create_parent='div') for v in (a[k],b[k])]
  for q in ['.//a/@href','.//code/text()','.//pre/text()','.//script/text()']:
   assert n.xpath(q)==o.xpath(q),(l,k,q)
  assert set(o.xpath('.//*[@id]/@id'))<=set(n.xpath('.//*[@id]/@id'))
print('PASS',len(targets),'source/locale body integrity comparisons',flush=True)
# Six operations in each locale, machine selection parity, actual SSR prompt contains policy once.
c=load(R/'memory-setup-contract.json');old=load(P/'memory-setup-contract.json');ops=list(c['workflows']);assert len(ops)==6;prompt_checks=[]
for l in L:
 for op in ops:
  q='operation='+op+('&role=software.qa' if op=='add-agent-type' else '&project=documentation' if op=='add-project-type' else '')
  path='/'+l.lower()+'/tools/ai-memory-setup-url-builder/?'+q;a,b=[html.fromstring(get(o,path).content.decode()) for o in (O,B)]
  x,y=[json.loads(t.xpath('//*[@data-agent-url-only-entry]')[0].text) for t in (a,b)];assert x==y and x['selectionValid'],(l,op,x)
  prompt=a.xpath('//textarea[@data-memory-setup-prompt]')[0].text_content();assert prompt.count(policy['en-US'])==1,(l,op,prompt.count(policy['en-US']));assert 'Read this exact configured URL:' in prompt
  prompt_checks.append({'locale':l,'operation':op,'valid':True,'policy_exactly_once':True,'selection_unchanged':True})
 for q in ['operation=update&loops=1&loops=0','operation=update&project=software&project-add=documentation','operation=create&project%5B%5D=software','operation=update&private-note=local']:
  t=html.fromstring(get(O,'/'+l.lower()+'/tools/ai-memory-setup-url-builder/?'+q).content.decode());x=json.loads(t.xpath('//*[@data-agent-url-only-entry]')[0].text);assert not x['selectionValid'] and t.xpath('//textarea[@data-memory-setup-prompt]')[0].text_content().startswith('STOP:');prompt_checks.append({'locale':l,'query':q,'valid':False})
print('PASS',len(prompt_checks),'actual prompt/negative HTTP checks',flush=True)
for op,url in c['agentEntry']['operationGuidanceUrls'].items():
 path=urllib.parse.urlsplit(url).path;raw=get(O,path);assert raw.status_code==200 and sha(raw.content)==c['agentEntry']['operationGuidanceSha256'][op] and policy['en-US'].encode() in raw.content
 assert policy['en-US'] in '\n'.join(c['workflows'][op])
assert c['agentEntry']['sessionHandoff']==load(R/'session-handoff-prompts.json')
for path in ['agent-discovery.json','uaix-release.json']:
 j=load(R/path);assert j['agent_setup_entry']==c['agentEntry'] and j['session_handoff']==c['agentEntry']['sessionHandoff']
# Actual native MCP setup guidance and bundle service (no private inputs).
php='require $argv[1]."/.uaix-runtime/bootstrap/autoload.php"; $x=new \\Uaix\\Http\\PublicSetup($argv[1]); foreach(json_decode(stream_get_contents(STDIN),true) as $a){echo json_encode($x->call($a[0],(object)$a[1]),JSON_UNESCAPED_UNICODE|JSON_UNESCAPED_SLASHES),"\\n";}'
args=[['uaix_get_setup_guidance',{'mode':op}] for op in ops]+[['uaix_get_memory_bundle',{'bundleId':b['id']}] for b in c['bundles']];out=subprocess.check_output(['php','-r',php,str(R)],input=json.dumps(args).encode());res=[json.loads(x) for x in out.splitlines()];assert len(res)==24
for op,x in zip(ops,res):assert not x['executionPerformedByUAIX'] and x['steps']==c['workflows'][op]
print('PASS',len(res),'native setup service calls',flush=True)
# Actual ZIP and shard API bytes, source manifest, response digest, bundle manifest and protected anchors.
W=R/'.uaix-runtime/data/api/prebuilt'; stem='ai-memory-package-wizard';full=load(W/(stem+'.json'));pf=load(P/W.relative_to(R)/(stem+'.json'));sm=load(W/(stem+'.source-manifest.json'));source=sha((W/(stem+'.json')).read_bytes());assert source==c['source']['wizardSha256']==sm['payload']['sha256'];api='/wp-json/uaix/v1/ai-memory-package-wizard';client=get(O,api+'/client');assert client.status_code==200 and sha(client.content)==sm['client_payload']['response_sha256'];bundle_checks=[]
for b,oldb,e in zip(full['bundles'],pf['bundles'],sm['bundle_payloads']['bundles']):
 path=urllib.parse.urlsplit(b['download_url']).path;z=get(O,path);assert z.status_code==200,(path,z.status_code); shard=get(O,api+'/bundles/'+b['id']);assert shard.status_code==200 and sha(shard.content)==e['response_sha256'],b['id'];s=shard.json();assert s['files']==b['files'] and s['fingerprint']==b['fingerprint'];assert s['source_payload_sha256']==source
 import io
 with zipfile.ZipFile(io.BytesIO(z.content)) as zi:
  assert zi.testzip() is None and set(zi.namelist())=={f['path'] for f in b['files']}
  for f,oldf in zip(b['files'],oldb['files']):
   raw=zi.read(f['path']);assert raw==f['content'].encode() and sha(raw)==f['sha256'] and len(raw)==f['bytes'];
   if f['path'] in ['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai']:assert f==oldf
  m=json.loads(zi.read('.uai/exports/manifest.json'));assert all(sha(zi.read(x['path']))==x['sha256'] and len(zi.read(x['path']))==x['bytes'] for x in m['files']);assert policy['en-US'].encode() in zi.read('.uai/memory-maintenance.uai')
  required=set(m['universal_required_files'])|set(m['required_files_effective']); missing=sorted(required-set(zi.namelist())); assert '.uai/startup-packet.uai' in missing; assert m['reference_readiness']==b['reference_readiness']==s['reference_readiness']; assert m['reference_readiness']['missing_required_paths']==missing and not m['reference_readiness']['activation_ready'];
  if '.uai/next-recursive-prompt.uai' in zi.namelist():
   import jsonschema
   q=json.loads(zi.read('.uai/next-recursive-prompt.uai'));jsonschema.Draft202012Validator(load(R/'schemas/uaix-next-recursive-prompt.schema.json')).validate(q);assert q['lifecycle']['status']=='draft' and len(zi.read('.uai/next-recursive-prompt.uai'))<10000 and 'prompt' not in q['next_loop']
  if 'AGENTS.md' in zi.namelist(): assert b'@memory[' not in zi.read('AGENTS.md')
 bundle_checks.append({'id':b['id'],'files':len(b['files']),'sha256':sha(z.content),'shard_response_sha256':sha(shard.content)})
print('PASS',len(bundle_checks),'actual download and shard pairs',flush=True)
# Skill current snapshot exact, unchanged validator scripts, historical skill retained.
d=load(R/'memory-setup-distribution.json');z=get(O,urllib.parse.urlsplit(d['skill']['url']).path);assert z.status_code==200 and sha(z.content)==d['skill']['sha256'];pre='uaix-memory-setup/references/public-guidance/'
with zipfile.ZipFile(io.BytesIO(z.content)) as zi,zipfile.ZipFile(P/'downloads/uaix-memory-setup-skill-v0.1.13.zip') as oldzip:
 snapraw=zi.read(pre+'snapshot.json');snap=json.loads(snapraw);assert sha(snapraw)==d['publicGuidanceSnapshot']['snapshotSha256'];assert len(snap['files'])==d['publicGuidanceSnapshot']['files'];assert zi.testzip() is None
 assert d['skill']['version']=='0.1.14'; assert b'Six operation dispatch' in zi.read('uaix-memory-setup/references/contract.md'); assert b'four setup operations' not in zi.read('uaix-memory-setup/SKILL.md');
 for x in snap['files']:assert zi.read(pre+x['path'])==(R/x['path']).read_bytes() and sha(zi.read(pre+x['path']))==x['sha256']
 for n in oldzip.namelist():
  if '/scripts/' in n:assert zi.read(n)==oldzip.read(n)
print('PASS',len(snap['files']),'current skill snapshot files',flush=True)
for l in L:
 for suffix in ['sitemap.xml','sitemap.html']:
  path='/'+l.lower()+'/'+suffix;a,b=get(O,path),get(B,path);assert a.status_code==b.status_code==200
  if suffix.endswith('xml'):assert a.content==b.content
  else:assert html.fromstring(a.content).xpath('//a/@href')==html.fromstring(b.content).xpath('//a/@href')
print('PASS 4 sitemap pairs',flush=True)
# Wizard string pool identical readable/gzip bytes and exact SRI, unchanged historical provenance.
p=R/'assets/js/ai-memory-wizard-strings.json';q=p.with_suffix('.bin');assert gzip.decompress(q.read_bytes())==p.read_bytes();loader=(R/'assets/js/ai-memory-wizard.js').read_text();assert all('sha384-'+base64.b64encode(hashlib.sha384(x.read_bytes()).digest()).decode() in loader for x in (p,q));assert len(load(p)['strings'])==1883
# Scope of schema review: existing grammar and protected constraints remain byte exact, setup policy is behavioral not hosted semantic enforcement.
for path in ['schemas/uaix-memory-maintenance.schema.json','examples/uaix-memory-maintenance.example.json']:assert (R/path).read_bytes()==(P/path).read_bytes()
# Direct full-payload digest must agree with current bundle list and operation options.
fullresponse=get(O,api);assert fullresponse.status_code==200 and fullresponse.json()==full
assert full['ai_digest']['setup_url_options']==full['setup_url_options']
assert {x['id']:x['fingerprint'] for x in full['ai_digest']['supported_bundles']}=={x['id']:x['fingerprint'] for x in full['bundles']}
assert policy['en-US'] in full['ai_digest']['agent_instructions']
visitor=load(R/'visitor-ai-digest.json');release=load(R/'uaix-release.json')
for key in ['memory_retention','agent_setup_entry','session_handoff','memory_setup_integration','agent_owned_setup']:assert visitor[key]==release[key]

result={'routes':routes,'prompt_checks':prompt_checks,'bundle_checks':bundle_checks,'source_locale_records':len(targets),'policy_readbacks':sum(r['policy_readback'] for r in routes),'native_service_calls':len(res),'skill_snapshot_files':len(snap['files']),'sitemap_pairs':4,'indexable':sum(r['indexable'] for r in routes),'scope':'actual local HTTP, current source-aligned corrections and draft checks; no browser, independent linguistic or independent agent acceptance'}
(D/'guidance-verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print('PASS guidance verification',flush=True)
