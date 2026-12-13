"""Run on an isolated candidate root. No network or external writes."""
import copy, hashlib, json, sys, tempfile, zipfile, subprocess
from pathlib import Path
sys.dont_write_bytecode=True
from reference import *
R=Path(sys.argv[1]).resolve(); parent=Path(sys.argv[2]); D=Path(__file__).resolve().parent
# Expected pins are conveyed by the separately authored review record, never obtained from candidate bytes.
cpin,spin=sys.argv[3:5]; cap=load_candidate(D/'interaction-profile-v1.candidate.json',cpin,'uaix.interaction-profile.v1'); safe=load_candidate(D/'safe-url-interaction-v1.candidate.json',spin,'uaix.safe-url-interaction.v1')
n=0
def ck(test,label):
    global n
    assert test,label
    n+=1
for p,doc,pin in [(D/'interaction-profile-v1.candidate.json',cap,cpin),(D/'safe-url-interaction-v1.candidate.json',safe,spin)]:
    ck(sha(p.read_bytes())==pin,p.name)
    for wrong in ('', '0'*64, doc['predecessorDraft']['sha256']):
        try: load_candidate(p,wrong,doc['format']); raise AssertionError('bad pin accepted')
        except ValueError: ck(True,'wrong or stale pin')
    ck(sha((R/doc['predecessorDraft']['path']).read_bytes())==doc['predecessorDraft']['sha256'],'draft pin')
ck(safe['capabilityContract']['sha256']==cpin,'dependency pin')
for path,row in cap['legacySources'].items():
    for level,label in row['levels'].items(): ck(historical_label(cap,R,{'source':path,'sha256':row['sha256'],'level':level})==label,(path,level))
    for x in [{'source':path,'sha256':'0'*64,'level':'L0'},{'source':path,'sha256':row['sha256'],'level':'L9'},{'source':'other.json','sha256':row['sha256'],'level':'L0'},{'level':'L0'}]: ck(historical_label(cap,R,x) is None,'unresolved legacy')
for x in cap['examples']: ck(valid(cap['profileSchema'],x),'profile example')
p=cap['examples'][0]
for changes in [{'contractVersion':'0.1.0'},{'contractId':'uai.client.v1'},{'profileId':'L8'},{'authority':'authorized'},{'abilities':{'mcp':{'state':'supported'}}},{'abilities':{'invented':{'state':'supported','evidenceRef':'x'}}},{'abilities':{'browser':{'state':'prerequisites-required'}}},{'abilities':{'browser':{'state':'yes'}}}]: ck(not valid(cap['profileSchema'],dict(p,**changes)),changes)
ck(valid(cap['profileSchema'],dict(p,abilities={'browser':{'state':'prerequisites-required','prerequisites':'authorized browser'}})),'prerequisites')
ck(valid(safe['operationSchema'],safe['operation']),'operation schema')
for e in safe['examples']: ck(valid(safe['resultSchema'],e),'result example')
for x in [dict(safe['examples'][0],state='ok'),dict(safe['examples'][1],resultId='premature'),dict(safe['examples'][2],readbackUrl='https://user:secret@example.invalid/x'),dict(safe['examples'][2],readbackUrl='https://example.invalid/x?token=secret'),dict(safe['examples'][3],verification='pending'),dict(safe['examples'][2],resultSha256='wrong')]: ck(not valid(safe['resultSchema'],x),'result negative')
request={'contractId':safe['format'],'contractVersion':'1.0.0','operationId':safe['operation']['id'],'bindingId':'http-submit','requestId':'req_1','resourceScope':'synthetic-notebook','input':{'text':'hello'}}
abilities={k:'supported' for k in cap['independentAbilities']}; scope=request['resourceScope']
def gate(r=request,m='POST',a=abilities,sc=scope,principal='alice',authorized=True,consent=True): return assess(safe,r,m,a,sc,principal,authorized,consent)
ck(gate()=='eligible','valid write')
for m in ['GET','HEAD','DELETE','post','BOGUS']: ck(gate(m=m)=='blocked','method mismatch')
for k,v in [('operationId','wrong'),('bindingId','wrong'),('resourceScope','other'),('contractVersion','0.1.0'),('method','POST'),('effect','read'),('authority','authorized'),('consent',True)]: ck(gate(dict(request,**{k:v}))=='blocked',k)
for st in cap['abilityStates']:
    ck(gate(a=dict(abilities,**{'http-post':st}))==('eligible' if st=='supported' else 'blocked'),st)
ck(gate(a={})=='blocked','empty nominal L7 no authority or abilities')
ck(gate(principal=None)=='blocked','anonymous');ck(gate(authorized=False)=='blocked','denied');ck(gate(consent=False)=='human-review-required','no consent')
for x in [{},{'text':''},{'text':'   '},{'text':1},{'text':'a'*1001},{'text':'hello','extra':True}]:ck(gate(dict(request,input=x))=='input-required',x)
for method,effect in [('GET','mutation'),('HEAD','mutation'),('POST','read')]:
    bad=copy.deepcopy(safe); bad['operation']['bindings'][0].update(method=method,effect=effect)
    ck(not valid(safe['operationSchema'],bad['operation']),'unsafe binding schema')
bad=copy.deepcopy(safe);bad['operation']['bindings'].append(copy.deepcopy(bad['operation']['bindings'][2]));ck(resolve_binding(bad,request,'POST') is None,'duplicate binding')
read_req={k:v for k,v in request.items() if k!='input'}
for binding,m in [('discover','GET'),('preview','GET'),('readback','GET'),('readback-head','HEAD')]:
    r=dict(read_req,bindingId=binding); ck(gate(r,m=m)=='eligible',binding)
    ck(gate(r,m=m,authorized=False,principal=None)==('eligible' if binding in ('discover','preview') else 'blocked'),'read authority')
# Actual local fixture persistence; server context supplies principal/scope/grant, not the request.
with tempfile.TemporaryDirectory() as td:
    store=Path(td)/'notes.json';store.write_text('{}')
    def execute(r,m,principal='alice',auth=True,consent=True):
        eligibility=gate(r,m=m,principal=principal,authorized=auth,consent=consent)
        if eligibility!='eligible':return eligibility,None
        b=resolve_binding(safe,r,m)
        if b['effect']!='mutation':return 'preview',None
        data=json.loads(store.read_bytes()); key=json.dumps([principal,scope,r['operationId'],r['requestId']],separators=(',',':')); payload=json.dumps(r['input'],sort_keys=True,separators=(',',':')).encode()
        if key in data:
            if data[key]['payload']!=payload.decode():return 'rejected',None
            return 'completed',data[key]['result']
        rid='note_'+str(len(data)+1); result={'contractId':safe['format'],'contractVersion':safe['version'],'operationId':r['operationId'],'requestId':r['requestId'],'resourceScope':scope,'state':'completed','verification':'pending','resultId':rid,'readbackUrl':'https://example.invalid/notes/'+rid,'resultSha256':sha(payload)}
        data[key]={'payload':payload.decode(),'result':result}; store.write_text(json.dumps(data,sort_keys=True)); return 'completed',result
    b0=store.read_bytes()
    for r,m,auth,consent in [(request,'GET',True,True),(request,'HEAD',True,True),(request,'POST',False,True),(request,'POST',True,False),(dict(request,input={}), 'POST',True,True),(dict(read_req,bindingId='preview'),'GET',True,True)]:
        execute(r,m,auth=auth,consent=consent);ck(store.read_bytes()==b0,'nonmutation')
    state,result=execute(request,'POST'); ck(state=='completed' and valid(safe['resultSchema'],result),'persisted')
    b1=store.read_bytes();browser=dict(request,bindingId='browser-submit'); ck(execute(browser,'POST')==('completed',result) and store.read_bytes()==b1,'cross-binding idempotency')
    ck(execute(dict(browser,input={'text':'different'}),'POST')[0]=='rejected' and store.read_bytes()==b1,'conflicting payload')
    ck(execute(browser,'POST',auth=False)[0]=='blocked' and store.read_bytes()==b1,'repeat auth rechecked')
    ck(execute(browser,'POST',consent=False)[0]=='human-review-required' and store.read_bytes()==b1,'repeat consent rechecked')
    ck(execute(request,'POST',principal='bob')[1]['resultId']!=result['resultId'],'principal scoping')
    # Read independently from store, not response. Only synthetic authorized GET bytes.
    actual=json.loads(store.read_bytes())[json.dumps(['alice',scope,request['operationId'],request['requestId']],separators=(',',':'))]; payload=actual['payload'].encode(); identity=actual['result']; url=identity['readbackUrl']
    ck(verify_readback(safe,result,identity,'GET',payload,True,url),'exact readback')
    for k in ['contractId','contractVersion','operationId','requestId','resourceScope','resultId']:ck(not verify_readback(safe,result,dict(identity,**{k:'wrong'}),'GET',payload,True,url),'identity '+k)
    for m,raw,auth,u in [('HEAD',payload,True,url),('GET',payload+b'x',True,url),('GET',payload,False,url),('GET',payload,True,url+'/other')]:ck(not verify_readback(safe,result,identity,m,raw,auth,u),'readback negative')
# Historical and protected bytes; no route or discovery modifications.
with zipfile.ZipFile(parent) as z:
    preserve=set(cap['legacySources'])|set(safe['legacyRecords'])|{'.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai','.uai/system-profile.uai','capability-definition-draft.json','safe-url-interaction-draft.json','memory-setup-contract.json'}
    preserve|={p for p in z.namelist() if p.startswith(('agent-file-handoff/','downloads/','.uai/deployment/','.well-known/','.uaix-runtime/app/','.uaix-runtime/data/'))}
    for p in preserve: assert (R/p).read_bytes()==z.read(p),p
    ck(True,f'{len(preserve)} preserved protected, release, intake and active consumer paths')
print(f'{n}/{n} private successor contract checks passed; no active adoption or endpoint')
