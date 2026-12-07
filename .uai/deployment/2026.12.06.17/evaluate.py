#!/usr/bin/env python3
"""Local, manual cross-engine evaluation; no network calls or external account access."""
import argparse,json,datetime,collections,hashlib
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]

def load(p):
 def unique(items):
  d={}
  for k,v in items:
   if k in d:raise ValueError('duplicate key '+k)
   d[k]=v
  return d
 return json.loads(Path(p).read_text(),object_pairs_hook=unique)

def benchmark():
 b=load(HERE/'benchmark.json')
 if b['answer_registry_sha256']!=hashlib.sha256((ROOT/'public-answers.json').read_bytes()).hexdigest():raise ValueError('registry revision mismatch')
 return b

def template(b,provider,surface,run_id,locale='en-US'):
 if not all(isinstance(x,str) and x.strip() for x in (provider,surface,run_id,locale)):raise ValueError('metadata required')
 return {'format':'uaix.cross-engine-observations.v1','registry_sha256':b['answer_registry_sha256'],'provider':provider,'surface':surface,'run_id':run_id,'locale':locale,'observations':[{'case_id':c['case_id'],'observed_at':None,'status':'not_run','points':['unknown']*len(c['expected_points']),'citations':[],'evidence_ref':None,'task_routing':'unknown'} for c in b['queries']]}

def score(b,d):
 expected=template(b,d['provider'],d['surface'],d['run_id'],d['locale'])
 if set(d)!=set(expected) or d['format']!=expected['format'] or d['registry_sha256']!=b['answer_registry_sha256']:raise ValueError('invalid envelope or stale registry')
 cases={c['case_id']:c for c in b['queries']};seen=set();counts=collections.Counter(); citations=collections.Counter()
 for x in d['observations']:
  if set(x)!=set(expected['observations'][0]) or x['case_id'] in seen or x['case_id'] not in cases:raise ValueError('invalid or duplicate case')
  seen.add(x['case_id']);c=cases[x['case_id']];status=x['status'];points=x['points'];urls=x['citations']
  if status not in ('not_run','answered','no_answer','unavailable') or not isinstance(points,list) or len(points)!=len(c['expected_points']) or any(p not in ('yes','no','unknown') for p in points) or not isinstance(urls,list) or any(not isinstance(u,str) or not u.startswith(('https://','http://')) for u in urls) or x['task_routing'] not in ('correct','incorrect','unknown','not_applicable'):raise ValueError('invalid observation')
  if status=='not_run':
   if x['observed_at'] is not None or x['evidence_ref'] is not None or urls or any(p!='unknown' for p in points) or x['task_routing']!='unknown':raise ValueError('not_run contains evidence')
  else:
   if not isinstance(x['evidence_ref'],str) or not x['evidence_ref'].strip() or not isinstance(x['observed_at'],str):raise ValueError('observed result requires evidence/date')
   dt=datetime.datetime.fromisoformat(x['observed_at'].replace('Z','+00:00'))
   if dt.tzinfo is None:raise ValueError('timestamp requires offset')
   if status!='answered' and (urls or any(p!='unknown' for p in points) or x['task_routing']!='unknown'):raise ValueError('non-answer cannot claim answer evidence')
  counts[status]+=1
  if status=='answered':
   counts['points_yes']+=points.count('yes');counts['points_no']+=points.count('no');counts['points_unknown']+=points.count('unknown')
   counts['all_points_correct']+=int(all(p=='yes' for p in points));counts['routing_correct']+=int(x['task_routing']=='correct');counts['routing_incorrect']+=int(x['task_routing']=='incorrect')
   if urls:counts['answers_with_citation']+=1
   exact=set(c['acceptable_citations']); pages={u.split('#')[0] for u in exact}
   for u in set(urls):citations['exact' if u in exact else 'page_only' if u.split('#')[0] in pages else 'other']+=1
   counts['answers_with_exact_citation']+=int(bool(exact.intersection(urls)))
 if seen!=set(cases):raise ValueError('include all cases, mark unperformed cases not_run')
 def ratio(n,k):return n/k if k else None
 return {'provider':d['provider'],'surface':d['surface'],'run_id':d['run_id'],'locale':d['locale'],'total_cases':len(cases),'counts':dict(counts),'citation_counts':dict(citations),'answer_coverage':ratio(counts['answered'],len(cases)),'all_points_correct_among_answered':ratio(counts['all_points_correct'],counts['answered']),'known_point_accuracy':ratio(counts['points_yes'],counts['points_yes']+counts['points_no']),'exact_citation_rate_among_answered':ratio(counts['answers_with_exact_citation'],counts['answered']),'routing_accuracy_among_judged':ratio(counts['routing_correct'],counts['routing_correct']+counts['routing_incorrect']),'boundary':'Manual evidence, not a ranking or automated judge; null means no applicable observations. Compare matched query sets, locales, dates and surfaces.'}

def main():
 p=argparse.ArgumentParser();s=p.add_subparsers(dest='cmd',required=True);t=s.add_parser('template');t.add_argument('--provider',required=True);t.add_argument('--surface',required=True);t.add_argument('--run-id',required=True);t.add_argument('--locale',default='en-US');t.add_argument('output');q=s.add_parser('score');q.add_argument('input');a=p.parse_args();b=benchmark()
 if a.cmd=='template':
  with open(a.output,'x') as f:json.dump(template(b,a.provider,a.surface,a.run_id,a.locale),f,indent=2)
 else:print(json.dumps(score(b,load(a.input)),indent=2))
if __name__=='__main__':main()
