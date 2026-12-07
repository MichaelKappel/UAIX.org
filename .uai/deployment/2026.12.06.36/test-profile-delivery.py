import importlib.util,json,pathlib,hashlib,mimetypes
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
 for label,new in [('empty object',b'{}'),('malformed JSON',b'{'),('duplicate decoded key',b'{"payload":{},"paylo\\u0061d":{}}'),('nonfinite number',b'{"a":NaN}'),('array',b'[]')]:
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
