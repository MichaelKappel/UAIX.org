import json,os,pathlib,urllib.request as u,urllib.error as e,hashlib
from jsonschema import Draft202012Validator as V
R=pathlib.Path(__file__).resolve().parents[3]; B=os.environ['UAIX_TEST_BASE']; c=json.loads((R/'memory-setup-contract.json').read_text()); ops={x['name']:x for x in json.loads((R/'public-operations.json').read_text())['tools']};names=['uaix_get_memory_configuration','uaix_resolve_memory_setup','uaix_get_memory_bundle','uaix_get_setup_guidance'];count=0
M='io.modelcontextprotocol/';path='/api/mcp/setup'
def ok(n,v):
 global count
 assert v,n;count+=1;print('PASS',n,flush=True)
def req(method,params=None,legacy=False,raw=None,extra=None,notification=False,endpoint=path):
 p=dict(params or {});h={'Content-Type':'application/json','Accept':'application/json, text/event-stream'}
 if legacy:
  if method!='initialize':h['MCP-Protocol-Version']='2025-11-25'
 else:
  h.update({'MCP-Protocol-Version':'2026-07-28','Mcp-Method':method});p['_meta']={M+'protocolVersion':'2026-07-28',M+'clientCapabilities':{}}
  if 'name' in p or 'uri' in p:h['Mcp-Name']=p.get('name',p.get('uri'))
 h.update(extra or {});q={'jsonrpc':'2.0','method':method,'params':p};
 if not notification:q['id']=1
 try:
  with u.urlopen(u.Request(B+endpoint,data=json.dumps(q).encode() if raw is None else raw,headers=h),timeout=10) as r:
   b=r.read();return r.status,r.headers,json.loads(b) if b else None
 except e.HTTPError as r:
  b=r.read();return r.code,r.headers,json.loads(b) if b.startswith(b'{') else b

def result(m,p=None,**kw):
 s,h,r=req(m,p,**kw);assert s==200 and 'result' in r,(m,s,r);assert 'no-store' in h['Cache-Control'];return r['result']
def call(n,a,legacy=False):
 r=result('tools/call',{'name':n,'arguments':a},legacy=legacy);assert not r['isError'],r;v=r['structuredContent'];V(ops[n]['outputSchema']).validate(v);return v
ok('modern four bounded tools',[t['name'] for t in result('tools/list')['tools']]==names)
for n in names:V.check_schema(ops[n]['inputSchema']);V.check_schema(ops[n]['outputSchema']);ok('schema '+n,True)
uri='https://uaix.org/memory-setup-contract.json';ok('one fixed setup resource',[r['uri'] for r in result('resources/list')['resources']]==[uri]);ok('resource exact bytes',result('resources/read',{'uri':uri})['contents'][0]['text'].encode()==(R/'memory-setup-contract.json').read_bytes());ok('catalog parity',call(names[0],{})['configuration']==c)
z=call(names[1],{'mode':'create'});ok('default URL',z['canonicalSetupUrl']=='https://uaix.org/en-us/tools/ai-memory-package-wizard/?loops=1' and z['startingBundle']=='project-ai-memory');flags={x['id']:x['default'] for x in c['features']};zz=call(names[1],{'mode':'update','memory':'none','features':flags});ok('Create Update exact URL parity',zz['canonicalSetupUrl']==z['canonicalSetupUrl'])
for m in c['memoryOptions']:
 for flag in (False,True):
  a={'mode':'create','memory':m['id'],'features':{'file-handoff':flag,'multi-agent':True},'projectTypes':['book','publishing'],'codeScope':'no'};v=call(names[1],a);ok('memory + handoff '+m['id']+' '+str(flag),v['memory']==m['id'] and 'mode=' not in v['canonicalSetupUrl'] and v['canonicalSetupUrl'].endswith('project=book%2Cpublishing&code=no'))
for b in c['bundles']:
 v=call(names[2],{'bundleId':b['id']});ok('starter inventory '+b['id'],len(v['files'])==b['canonicalFileCount'] and v['bundle']['fingerprint']==b['fingerprint']);
 with u.urlopen(B+v['shardUrl'].removeprefix('https://uaix.org'),timeout=10) as resp:raw=resp.read()
 ok('actual shard response hash '+b['id'],hashlib.sha256(raw).hexdigest()==v['httpResponseSha256'])
for mode in ('create','update','add-agent-type','add-project-type'):v=call(names[3],{'mode':mode});ok('guidance '+mode,v['steps']==c['workflows'][mode] and v['executionPerformedByUAIX'] is False and (mode!='update' or v['guidanceUrl']==c['agentEntry']['updateGuidanceUrl']))
for a in [{'mode':'create','projectName':'PRIVATE_SENTINEL'},{'mode':'create','memory':None},{'mode':'create','memory':'PRIVATE_SENTINEL'},{'mode':'create','features':{'loops':'1'}},{'mode':'create','features':{'persona-safety-overlay':True}},{'mode':'create','features':{'secret':'PRIVATE_SENTINEL'}},{'mode':'update'},{'mode':'update','memory':'none','features':{}},{'mode':'create','projectTypes':['book','book']},{'mode':'create','projectTypes':['PRIVATE_SENTINEL']},{'mode':'create','projectTypes':None},{'mode':'create','codeScope':'no'},{'mode':'create','locale':None},{'mode':'create','locale':'../../private'},{'mode':'create','roleId':'book.author'}]:
 V(ops[names[1]]['inputSchema']).is_valid(a)
 r=result('tools/call',{'name':names[1],'arguments':a});ok('reject invalid config '+str(a),r['isError'] and 'PRIVATE_SENTINEL' not in str(r))
for tool,args in [('uaix_lookup_public_answer',{'question':'PRIVATE_SENTINEL'}),('uaix_get_memory_bundle',{'bundleId':'../../.uai/taboo.uai'}),('uaix_get_memory_configuration',{'path':'PRIVATE_SENTINEL'})]:
 s,h,r=req('tools/call',{'name':tool,'arguments':args});ok('reject '+tool,('error' in r or r['result']['isError']) and 'PRIVATE_SENTINEL' not in str(r))
s,h,r=req('server/discover',raw=b'{"jsonrpc":"2.0","id":1,"method":"server/discover","\\u006dethod":"tools/list","params":{}}');ok('duplicate escaped key rejected',s==400 and r['error']['code']==-32700)
s,h,r=req('tools/list',extra={'Origin':'https://evil.example'});ok('cross origin refused',s==403)
s,h,r=req('resources/read',{'uri':'https://uaix.org/.uai/index.uai'});ok('private URI refused',s==400)
r=result('initialize',{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'independent-fixture','version':'1'}},legacy=True);ok('legacy handshake',r['protocolVersion']=='2025-11-25' and 'resultType' not in r);s,h,r=req('notifications/initialized',legacy=True,notification=True);ok('legacy initialized notification 202',s==202 and r is None);ok('legacy tools parity',[t['name'] for t in result('tools/list',legacy=True)['tools']]==names);ok('legacy and modern resolver parity',call(names[1],{'mode':'create'},legacy=True)==z);ok('legacy ping',result('ping',legacy=True)=={});ok('legacy private resource denied','error' in req('resources/read',{'uri':'file:///.uai/index.uai'},legacy=True)[2]);ok('legacy other tools denied','error' in req('tools/call',{'name':'uaix_lookup_public_answer','arguments':{'question':'PRIVATE_SENTINEL'}},legacy=True)[2]);print('TOTAL',count)
