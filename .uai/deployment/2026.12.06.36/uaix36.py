from pathlib import Path
import json,zipfile,hashlib,re,shutil
D=Path('/mnt/data');B='2026.12.06.35';V='2026.12.06.36';R=D/'uaix-profile-delivery-release';P=R/'.uai/deployment'/V
sha=lambda b:hashlib.sha256(b).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:z.extractall(R)
P.mkdir(parents=True)
old=R/'.uai/deployment'/B
# Keep the published guidance, configuration, skill, and approved UI intact; only deployment metadata changes.
for n in ['uaix-release.json','agent-discovery.json','visitor-ai-digest.json','.well-known/uaix.json','.uaix-runtime/config/app.php','llms.txt','llms-full.txt']:
 p=R/n;s=p.read_text();p.write_text(s.replace(B,V))
e=json.loads((old/'public-entry-expected.json').read_text());e['deployment']=V
for n in e['static']:
 b=(R/n.lstrip('/')).read_bytes();e['static'][n]={'bytes':len(b),'sha256':sha(b)}
contract=json.loads((R/'memory-setup-contract.json').read_text());e['canonicalJson']={}
for suffix,field in [('.client','clientSha256'),('','wizardSha256')]:
 p=R/f'.uaix-runtime/data/api/prebuilt/ai-memory-package-wizard{suffix}.json';b=p.read_bytes();assert sha(b)==contract['source'][field];obj=json.loads(b);path='/wp-json/uaix/v1/ai-memory-package-wizard'+('/client' if suffix else '')
 e['canonicalJson'][path]={'canonicalSha256':sha(json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()),'sourceFileSha256':sha(b),'maxResponseBytes':len(b)*2+4096,'sourceFile':p.relative_to(R).as_posix()}
j(P/'public-entry-expected.json',e)
s=(old/'verify-public-entry.py').read_text();s=s.replace('def check(expected,base,reader=fetch):','''def unique_object(pairs):
    result={}
    for k,v in pairs:
        if k in result: raise ValueError('duplicate JSON key')
        result[k]=v
    return result

def invalid_constant(value):
    raise ValueError('non-finite JSON number')

def json_digest(body):
    value=json.loads(body.decode('utf-8'),object_pairs_hook=unique_object,parse_constant=invalid_constant)
    if not isinstance(value,dict): raise ValueError('expected JSON object')
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode('utf-8')).hexdigest()

def check(expected,base,reader=fetch):''');s=s.replace("    for path in expected['builderPaths']:",'''    # Required profile endpoints are live JSON responses, not static file bytes.
    # Pin the entire decoded object, including nested requirements, against the release source.
    for path,meta in expected['canonicalJson'].items():
        try:
            body,ct=reader(base,path,meta['maxResponseBytes'])
        except Exception as ex:
            results.append({'path':path,'status':'BLOCKED','reason':type(ex).__name__,'httpStatus':getattr(ex,'code',None)})
            continue
        try:
            observed=json_digest(body)
            valid=ct=='application/json' and len(body)<=meta['maxResponseBytes'] and observed==meta['canonicalSha256']
            results.append({'path':path,'status':'PASS' if valid else 'FAIL','canonicalSha256':observed,'bytes':len(body),'contentType':ct})
        except (ValueError,UnicodeError,RecursionError,OverflowError) as ex:
            results.append({'path':path,'status':'FAIL','reason':str(ex),'contentType':ct})
    for path in expected['builderPaths']:''');(P/'verify-public-entry.py').write_text(s)
# The checker remains private; avoid counting the same old tests as new.
(P/'test-profile-delivery.py').write_text('''import importlib.util,json,pathlib,hashlib,mimetypes
P=pathlib.Path(__file__).parent;R=P.parents[2]
spec=importlib.util.spec_from_file_location('gate',P/'verify-public-entry.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
e=json.loads((P/'public-entry-expected.json').read_text());n=0
html=b'<p data-agent-setup-entry><a href="/agent-setup.txt">Agent</a><a href="/memory-setup-contract.json">JSON</a></p>'
def good(base,path,limit):
 if path in e['builderPaths']:return html,'text/html'
 if path in e['canonicalJson']:return (R/e['canonicalJson'][path]['sourceFile']).read_bytes(),'application/json'
 return (R/path.lstrip('/')).read_bytes(),mimetypes.guess_type(path)[0]
def ck(ok,label):
 global n
 assert ok,label;n+=1;print('PASS',label)
def run(f):return m.check(e,'http://127.0.0.1:1',f)
def mutate(path,new):return lambda b,p,l:new if p==path else good(b,p,l)
def row(result,path):return next(x for x in result['results'] if x['path']==path)
ck(run(good)['readyForHostAcceptance'],'all current static, builder and profile responses')
for path,meta in e['canonicalJson'].items():
 body,ct=good('',path,0);obj=json.loads(body)
 ck(hashlib.sha256(body).hexdigest()==meta['sourceFileSha256'],'release source bytes '+path)
 ck(m.json_digest(body)==meta['canonicalSha256'],'release decoded object '+path)
 changed=json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
 ck(run(mutate(path,(changed,ct)))['readyForHostAcceptance'],'equivalent serialization '+path)
 payload=obj.get('payload',obj);payload.pop('requirement_rules')
 ck(row(run(mutate(path,(json.dumps(obj).encode(),ct))),path)['status']=='FAIL','missing required rules '+path)
 for label,new in [('empty object',b'{}'),('malformed JSON',b'{'),('duplicate decoded key',b'{"payload":{},"paylo\\\\u0061d":{}}'),('nonfinite number',b'{"a":NaN}'),('array',b'[]')]:
  ck(row(run(mutate(path,(new,ct))),path)['status']=='FAIL',label+' '+path)
 ck(row(run(mutate(path,(body,'text/html'))),path)['status']=='FAIL','wrong media type '+path)
 def timeout(b,p,l):
  if p==path:raise TimeoutError()
  return good(b,p,l)
 ck(row(run(timeout),path)['status']=='BLOCKED','missing endpoint '+path)
ck(not run(good)['independentAgentExecuted'],'delivery check never proves agent execution')
ck(not run(mutate('/agent-setup.txt',(b'old','text/plain')))['readyForHostAcceptance'],'still rejects stale guidance')
ck(not run(mutate(e['builderPaths'][0],(b'<html>old builder</html>','text/html')))['readyForHostAcceptance'],'still rejects stale builder')
print('TOTAL',n)
''')
print(R,P)
