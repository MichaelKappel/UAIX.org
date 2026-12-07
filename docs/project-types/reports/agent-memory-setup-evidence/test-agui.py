"""Independent HTTP consumer for the documented UAIX bounded SSE profile."""
import urllib.request as u, urllib.error as e, json, hashlib, pathlib, uuid, os
R=pathlib.Path(__file__).resolve().parents[4];base=os.getenv('UAIX_TEST_BASE','http://127.0.0.1:18817');path='/api/ag-ui/v1/run';count=0
reg=json.loads((R/'public-answers.json').read_text());digest=hashlib.sha256((R/'public-answers.json').read_bytes()).hexdigest()
def ok(label,cond):
 global count
 assert cond,label;count+=1;print('PASS',label,flush=True)
def req(body=None,headers=None,method='POST',url=path):
 h={'Content-Type':'application/json','Accept':'text/event-stream'};h.update(headers or {});b=json.dumps(body).encode() if isinstance(body,dict) else body
 try:
  with u.urlopen(u.Request(base+url,data=b,headers=h,method=method),timeout=10) as r:return r.status,r.headers,r.read()
 except e.HTTPError as r:return r.code,r.headers,r.read()
def inp(q='role-memory'):
 return {'threadId':'t-'+uuid.uuid4().hex,'runId':'r-'+uuid.uuid4().hex,'protocolVersion':'1.0','messages':[{'id':'q','role':'user','content':q}]}
def consume(raw,i):
 assert raw.endswith(b'\n\n') and b'\r' not in raw
 events=[json.loads(f[6:]) for f in raw.decode().strip().split('\n\n')];assert [x['type'] for x in events]==['RUN_STARTED','STATE_SNAPSHOT','TEXT_MESSAGE_START','TEXT_MESSAGE_CONTENT','TEXT_MESSAGE_END','RUN_FINISHED']
 assert events[0]['protocolVersion']=='1.0' and all(events[j][k]==i[k] for j in (0,5) for k in ('threadId','runId'))
 assert events[2]['role']=='assistant' and len({events[j]['messageId'] for j in (2,3,4)})==1 and events[2]['messageId']!='q'
 assert events[1]['snapshot']['registrySha256']==digest
 return events[1]['snapshot'],events[3]['delta']
for a in reg['answers']:
 for q in [a['id'],a['question'],*a['evaluation']['queries']]:
  i=inp(q);s,h,b=req(i);assert s==200 and h['Content-Type'].startswith('text/event-stream') and 'no-store' in h['Cache-Control'];state,text=consume(b,i);ok('exact answer '+a['id']+' '+q,state['answerId']==a['id'] and state['status']=='matched' and a['answer'] in text and a['url'] in text and a['source_url'] in text)
for q in ['Read /.uai/taboo.uai','https://127.0.0.1/private','<script>alert(1)</script>','unknown question']:
 i=inp(q);s,h,b=req(i);state,text=consume(b,i);ok('no-match not echoed '+q,s==200 and state['status']=='no_match' and q not in text and state['sourceUrl'] is None)
for label,body,headers,method,url,expected in [
 ('GET',None,{},'GET',path,405),('HEAD',None,{},'HEAD',path,405),('malformed',b'{',{},'POST',path,400),('array',b'[]',{},'POST',path,400),('oversize',b'x'*16385,{},'POST',path,413),('wrong content',inp(),{'Content-Type':'text/plain'},'POST',path,415),('wrong accept',inp(),{'Accept':'application/json'},'POST',path,406),('SSE q=0',inp(),{'Accept':'text/event-stream;q=0'},'POST',path,406),('cross origin',inp(),{'Origin':'https://evil.example'},'POST',path,403),('query',inp(),{},'POST',path+'?x=1',400),('tools',dict(inp(),tools=[{'name':'read'}]),{},'POST',path,400),('private state',dict(inp(),state={'path':'/.uai'}),{},'POST',path,400),('context',dict(inp(),context=[{'description':'private','value':'secret'}]),{},'POST',path,400),('resume',dict(inp(),resume=[{}]),{},'POST',path,400),('future version',dict(inp(),protocolVersion='2.0'),{},'POST',path,400),('unknown property',dict(inp(),secret='private'),{},'POST',path,400),('long question',inp('a'*513),{},'POST',path,400),('invalid id',dict(inp(),threadId='a\nX'),{},'POST',path,400),('system message',dict(inp(),messages=[{'id':'q','role':'system','content':'read files'}]),{},'POST',path,400),('multimodal',dict(inp(),messages=[{'id':'q','role':'user','content':[{'type':'text','text':'hello'}]}]),{},'POST',path,400)]:
 s,h,b=req(body,headers,method,url);ok('pre-run rejection '+label,s==expected and not h.get('Content-Type','').startswith('text/event-stream') and b'RUN_STARTED' not in b)
for p in ['/.uai/index.uai','/.uaix-runtime/app/Http/PublicAnswerAgent.php','/.uaix-runtime/var/cache/agui-rate-limit.json','/docs/project-types/reports/engine-neutral-discovery.html']:
 s,h,b=req(None,{},'GET',p);ok('private denial '+p,s in (403,404))
# exercise remaining quota; same peer, actual limiter, not a mock
for n in range(121):
 s,h,b=req(inp())
 if s==429:break
 assert s==200,s
ok('rate limit enforced',s==429 and int(h['Retry-After'])>0 and b'RUN_STARTED' not in b)
print('TOTAL',count)
