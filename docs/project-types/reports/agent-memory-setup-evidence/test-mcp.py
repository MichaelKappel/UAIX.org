"""Independent HTTP client for modern bounded MCP profile; not official suite."""
import urllib.request as u,urllib.error as e,json,hashlib,os,pathlib,base64
R=pathlib.Path(__file__).resolve().parents[4];B=os.getenv('UAIX_TEST_BASE','http://127.0.0.1:18818');V='2026-07-28';registry=json.loads((R/'public-answers.json').read_bytes());digest=hashlib.sha256((R/'public-answers.json').read_bytes()).hexdigest();count=0
M='io.modelcontextprotocol/'
def ok(label,v):
 global count
 assert v,label;count+=1;print('PASS',label,flush=True)
def request(method,params=None,headers=None,version=V,raw=None,verb='POST',path='/api/mcp',meta=None):
 p=dict(params or {});p['_meta']={M+'protocolVersion':version,M+'clientCapabilities':{}} if meta is None else meta
 h={'Content-Type':'application/json','Accept':'application/json, text/event-stream','MCP-Protocol-Version':version,'Mcp-Method':method};name=p.get('name',p.get('uri'));h.update({'Mcp-Name':name} if name else {});h.update(headers or {})
 body=json.dumps({'jsonrpc':'2.0','id':1,'method':method,'params':p}).encode() if raw is None else raw
 try:
  with u.urlopen(u.Request(B+path,data=body if verb=='POST' else None,headers=h,method=verb),timeout=10) as r:return r.status,r.headers,json.loads(r.read())
 except e.HTTPError as r:
  b=r.read();return r.code,r.headers,json.loads(b) if b.startswith(b'{') else b

def result(m,p=None,**kwargs):
 s,h,b=request(m,p,**kwargs);assert s==200,(m,s,b);assert b['id']==1 and b['jsonrpc']=='2.0' and 'no-store' in h['Cache-Control'];return b['result']
def error(label,m,p=None,expected=400,code=None,**kw):
 s,h,b=request(m,p,**kw);ok(label,s==expected and (code is None or b['error']['code']==code))
r=result('server/discover');ok('modern discovery without optional client info',r['supportedVersions']==[V] and set(r['capabilities'])=={'tools','resources'} and r['resultType']=='complete');error('removed modern ping refused','ping',expected=404,code=-32601)
r=result('tools/list');ok('eleven public tools',[t['name'] for t in r['tools']]==['uaix_list_public_answers', 'uaix_lookup_public_answer', 'uaix_list_project_types', 'uaix_describe_project_type', 'uaix_list_member_types', 'uaix_describe_member_type', 'uaix_get_work_prompt_template', 'uaix_get_memory_configuration', 'uaix_resolve_memory_setup', 'uaix_get_memory_bundle', 'uaix_get_setup_guidance'] and all(t['annotations']['readOnlyHint'] for t in r['tools']))
from jsonschema import Draft202012Validator
for t in r['tools']:Draft202012Validator.check_schema(t['inputSchema'])
ok('tool input schemas valid',True)
r=result('tools/call',{'name':'uaix_list_public_answers'});ok('list matches registry',r['structuredContent']['registrySha256']==digest and [x['id'] for x in r['structuredContent']['answers']]==[a['id'] for a in registry['answers']])
for a in registry['answers']:
 for q in [a['id'],a['question'],*a['evaluation']['queries']]:
  r=result('tools/call',{'name':'uaix_lookup_public_answer','arguments':{'question':q}});d=r['structuredContent'];ok('lookup '+a['id']+' '+q,d['registrySha256']==digest and d['answerId']==a['id'] and d['answer']==a['answer'] and d['sourceUrl']==a['url'] and d['supportingSourceUrl']==a['source_url'] and not r['isError'])
for q in ['/.uai/taboo.uai','https://127.0.0.1/','<script>alert(1)</script>','unknown question']:
 r=result('tools/call',{'name':'uaix_lookup_public_answer','arguments':{'question':q}});ok('no match '+q,r['structuredContent']['status']=='no_match' and q not in r['content'][0]['text'])
uri='https://uaix.org/public-answers.json';r=result('resources/list');ok('two fixed resources',[x['uri'] for x in r['resources']]==[uri,'https://uaix.org/public-operations.json']);r=result('resources/read',{'uri':uri});ok('resource bytes match registry',hashlib.sha256(r['contents'][0]['text'].encode()).hexdigest()==digest);r=result('resources/read',{'uri':uri},headers={'Mcp-Name':'=?base64?'+base64.b64encode(uri.encode()).decode()+'?='});ok('encoded Mcp-Name matches body',json.loads(r['contents'][0]['text'])==registry);ok('no dynamic URI templates',result('resources/templates/list')['resourceTemplates']==[])
error('unsupported version','server/discover',version='2099-01-01',code=-32022);error('legacy refused','initialize',{'protocolVersion':'2025-11-25'},code=-32022);error('method header mismatch','server/discover',headers={'Mcp-Method':'tools/list'},code=-32020);error('version header mismatch','server/discover',headers={'MCP-Protocol-Version':'2025-11-25'},code=-32020);error('name header mismatch','tools/call',{'name':'uaix_list_public_answers'},headers={'Mcp-Name':'other'},code=-32020);error('missing caps','server/discover',meta={M+'protocolVersion':V},code=-32602);error('unknown method','tools/execute',expected=404,code=-32601);error('unknown tool','tools/call',{'name':'arbitrary'},code=-32602);error('private resource denied','resources/read',{'uri':'file:///.uai/taboo.uai'},expected=400,code=-32602);error('private HTTP resource denied','resources/read',{'uri':'https://uaix.org/.uai/index.uai'},expected=400,code=-32602);ok('oversize question tool error',result('tools/call',{'name':'uaix_lookup_public_answer','arguments':{'question':'x'*513}})['isError']);ok('unexpected arguments tool error',result('tools/call',{'name':'uaix_list_public_answers','arguments':{'path':'/.uai'}})['isError']);error('cross origin','server/discover',headers={'Origin':'https://evil.example'},expected=403);error('GET not supported','server/discover',verb='GET',expected=405);error('DELETE not supported','server/discover',verb='DELETE',expected=405);error('query denied','server/discover',path='/api/mcp?secret=x');error('body size','server/discover',raw=b'x'*16385,expected=413);error('malformed JSON','server/discover',raw=b'{',code=-32700);error('batch rejected','server/discover',raw=b'[]',code=-32600);error('wrong accept','server/discover',headers={'Accept':'application/json'},expected=406);error('zero accept','server/discover',headers={'Accept':'application/json, text/event-stream;q=0'},expected=406);error('wrong media','server/discover',headers={'Content-Type':'text/plain'},expected=415)
# HTTP parity, independent actual AG-UI transport for same answer IDs
for a in registry['answers'][:3]:
 req={'threadId':'parity','runId':a['id'],'messages':[{'id':'q','role':'user','content':a['id']}]};h={'Content-Type':'application/json','Accept':'text/event-stream'}
 with u.urlopen(u.Request(B+'/api/ag-ui/v1/run',data=json.dumps(req).encode(),headers=h)) as f:events=[json.loads(x[6:]) for x in f.read().decode().strip().split('\n\n')]
 r=result('tools/call',{'name':'uaix_lookup_public_answer','arguments':{'question':a['id']}});ok('cross adapter parity '+a['id'],events[1]['snapshot']['registrySha256']==r['structuredContent']['registrySha256'] and events[3]['delta']==r['content'][0]['text'] and events[-1]['type']=='RUN_FINISHED')
for i in range(121):
 s,h,b=request('server/discover')
 if s==429:break
 assert s==200,(s,b)
ok('actual quota enforced',s==429 and int(h['Retry-After'])>0)
print('TOTAL',count)
