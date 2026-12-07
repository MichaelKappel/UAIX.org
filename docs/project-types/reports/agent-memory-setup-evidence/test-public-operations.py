"""Independent HTTP and JSON Schema checks. Run phases separately on a clean local rate-limit bucket."""
import json,os,pathlib,sys,urllib.request,urllib.error,hashlib
from jsonschema import Draft202012Validator
R=pathlib.Path(__file__).resolve().parents[4]; B=os.environ['UAIX_TEST_BASE']; O='https://uaix.org'; M='io.modelcontextprotocol/'; phase=sys.argv[1]; count=0
contract=json.loads((R/'public-operations.json').read_text()); tools={t['name']:t for t in contract['tools']}; projects=json.loads((R/'assets/project-types/project-types.json').read_text())['types']; roles=json.loads((R/'assets/project-types/member-role-seeds.json').read_text())['roles']; guidance=json.loads((R/'assets/project-types/role-guidance-seeds.json').read_text())['roles'];
def ok(label,v):
 global count
 assert v,label; count+=1; print('PASS',label,flush=True)
def req(method,params=None):
 p=dict(params or {});p['_meta']={M+'protocolVersion':'2026-07-28',M+'clientCapabilities':{}};h={'Content-Type':'application/json','Accept':'application/json, text/event-stream','MCP-Protocol-Version':'2026-07-28','Mcp-Method':method};name=p.get('name',p.get('uri'));h.update({'Mcp-Name':name} if name else {});b=json.dumps({'jsonrpc':'2.0','id':7,'method':method,'params':p}).encode()
 with urllib.request.urlopen(urllib.request.Request(B+'/api/mcp',data=b,headers=h),timeout=10) as r:
  assert r.status==200 and 'no-store' in r.headers['Cache-Control']; return json.load(r)['result']
def call(name,args,expect_error=False):
 r=req('tools/call',{'name':name,'arguments':args});assert r['isError']==expect_error,(name,r)
 if expect_error:return r['content'][0]['text']
 out=r['structuredContent'];Draft202012Validator(tools[name]['outputSchema']).validate(out);return out
if phase=='catalog':
 ok('tool discovery exactly matches canonical descriptors',req('tools/list')['tools']==contract['tools'])
 for t in tools.values():
  Draft202012Validator.check_schema(t['inputSchema']);Draft202012Validator.check_schema(t['outputSchema']);ok('input/output schema '+t['name'],True)
 for name,args in [('uaix_list_public_answers',{}),('uaix_lookup_public_answer',{'question':'role-memory'}),('uaix_lookup_public_answer',{'question':'not a reviewed question'})]:
  call(name,args);ok('answer output schema '+name+str(args),True)
 r=call('uaix_list_project_types',{});d=r['catalogSha256'];ok('project list equals browser registry',r['projectTypes']==projects and len(projects)==43)
 for x in projects:
  z=call('uaix_describe_project_type',{'projectTypeId':x['id']});ok('project '+x['id'],z['projectType']==x and z['catalogSha256']==d)
 r=call('uaix_list_member_types',{});ok('role list equals browser registry',r['memberTypes']==roles and len(roles)==36 and r['catalogSha256']==d)
 for x in roles:
  z=call('uaix_describe_member_type',{'roleId':x['id']});ok('role '+x['id'],z['memberType']=={'id':x['id'],**guidance[x['id']]} and z['catalogSha256']==d)
 uri=O+'/public-operations.json';r=req('resources/read',{'uri':uri});ok('fixed MCP contract equals published file',r['contents'][0]['text'].encode()==(R/'public-operations.json').read_bytes())
 with urllib.request.urlopen(B+'/public-operations.json') as r:ok('public HTTP contract exact bytes',r.read()==(R/'public-operations.json').read_bytes())
else:
 for x in roles:
  z=call('uaix_get_work_prompt_template',{'roleId':x['id']});t=z['template'];ok('template '+x['id'],z['roleId']==x['id'] and t=='\n\n'.join(contract['workTemplate']).replace('{roleId}',x['id']) and all(y in t for y in ['[PROJECT]','[TASK]','[SCOPE]','[REVISION]','source control','pause role-dependent work',z['setupUrl']]) and z['execution']=='public-advisory-only')
 for name,args in [('uaix_get_work_prompt_template',{'roleId':'book.author','task':'PRIVATE_SENTINEL'}),('uaix_get_work_prompt_template',{'roleId':'PRIVATE_SENTINEL'}),('uaix_describe_member_type',{'roleId':'../../.uai/taboo.uai'}),('uaix_describe_project_type',{'projectTypeId':'https://example.com/'}),('uaix_list_member_types',{'path':'/.uai/'}),('uaix_get_work_prompt_template',{'roleId':None}),('uaix_get_work_prompt_template',{}),('uaix_get_work_prompt_template',{'roleId':['book.author']})]:
  t=call(name,args,True);ok('reject '+name+' '+str(args),'PRIVATE_SENTINEL' not in t and '/.uai/' not in t)
 ok('repeat deterministic',call('uaix_get_work_prompt_template',{'roleId':'book.author'})==call('uaix_get_work_prompt_template',{'roleId':'book.author'}))
print('TOTAL',count)
