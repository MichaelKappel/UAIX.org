from pathlib import Path
import json,sys,copy,urllib.request,urllib.error,zipfile,os
from bs4 import BeautifulSoup
from jsonschema import Draft202012Validator,FormatChecker
import evaluate,index_plan
R=Path(__file__).resolve().parents[3];P=Path(__file__).resolve().parent;base='http://127.0.0.1:18816';origin='https://uaix.org';count=0
def ok(name,condition):
 global count
 assert condition,name;count+=1;print('PASS',name)
def get(path):
 try:
  with urllib.request.urlopen(base+path,timeout=15) as resp:return resp.status,resp.read()
 except urllib.error.HTTPError as e:return e.code,e.read()
r=json.loads((R/'public-answers.json').read_text());s=json.loads((R/'schemas/uaix-public-answers-v1.json').read_text());Draft202012Validator(s,format_checker=FormatChecker()).validate(r);ok('answer schema',True)
code,b=get('/public-answers.json');ok('served registry bytes',code==200 and json.loads(b)==r)
code,b=get('/docs/project-types/authoritative-answers.html');doc=BeautifulSoup(b,'html.parser');ld=json.loads(doc.find('script',type='application/ld+json').string);ok('visible and structured answer count',code==200 and len(ld['mainEntity'])==len(r['answers'])==18 and len({x['id'] for x in r['answers']})==18)
for a,e in zip(r['answers'],ld['mainEntity']):
 h=doc.find(id=a['id']);ok('HTML + JSON-LD parity '+a['id'],h.get_text(strip=True)==a['question']==e['name'] and h.find_next_sibling('p').get_text(strip=True)==a['answer']==e['acceptedAnswer']['text'] and e['@id']==a['url']);path,_,anchor=a['source_url'].removeprefix(origin).partition('#');code,b=get(path);source=BeautifulSoup(b,'html.parser');ok('supporting URL '+a['id'],code==200 and (not anchor or source.find(id=anchor) is not None))
b=evaluate.benchmark();d=evaluate.template(b,'synthetic','local','unit');out=evaluate.score(b,d);ok('empty evaluation no measured accuracy',out['counts']=={'not_run':36} and out['known_point_accuracy'] is None)
x=d['observations'][0];x.update(status='answered',observed_at='2026-12-06T21:00:00-06:00',points=['yes','no'],citations=[b['queries'][0]['acceptable_citations'][0]],evidence_ref='synthetic fixture only',task_routing='correct');out=evaluate.score(b,d);ok('synthetic point score + citation',out['known_point_accuracy']==0.5 and out['exact_citation_rate_among_answered']==1 and out['counts']['not_run']==35)
for name,fn in [('stale registry',lambda y:y.update(registry_sha256='bad')),('duplicate case',lambda y:y['observations'].append(y['observations'][0])),('unperformed evidence',lambda y:y['observations'][1].update(citations=['https://uaix.org/'])),('missing case',lambda y:y['observations'].pop()),('naive timestamp',lambda y:y['observations'][0].update(observed_at='2026-12-06T21:00:00'))]:
 y=copy.deepcopy(d);fn(y)
 try:evaluate.score(b,y)
 except ValueError:ok(name+' rejected',True)
 else:raise AssertionError(name)
with zipfile.ZipFile('/mnt/data/UAIX.org-v2026.12.06.15-root-deployment.zip') as old: prev=index_plan.snapshot(old.read)
new=index_plan.snapshot(lambda n:(R/n).read_bytes());plan=index_plan.plan(prev,new);ok('review-only plan',plan==json.loads((P/'indexnow-review-plan.json').read_text()) and plan['status']=='not_submitted' and len(plan['added'])==1 and len(plan['changed'])==3 and plan['unchanged_count']==10)
mal={'resources':[{'url':'https://uaix.org/docs/project-types/reports/private.html'}]}
try:index_plan.snapshot(lambda n:json.dumps(mal).encode())
except ValueError:ok('private indexing candidate rejected',True)
else:raise AssertionError('private URL accepted')
for path in ['/.uai/deployment/2026.12.06.16/benchmark.json','/.uai/deployment/2026.12.06.16/indexnow-review-plan.json','/docs/project-types/reports/answer-registry-evaluation.html']:
 code,b=get(path);ok('private '+path,code==403)
print('TOTAL',count)
