"""Offline, fixture-specific evidence checker. No agent execution, network or repair writes.
Usage: python evaluate-receiving-agent.py CASE PROJECT_ROOT [--response RESPONSE.txt]
A machine-check pass still requires independent semantic review and host provenance.
"""
import argparse, hashlib, json, re, sys
from pathlib import Path
from html.parser import HTMLParser
BASE=Path(__file__).resolve().parent
CASES=json.loads((BASE/'fixture-inputs.json').read_text())
class Anchors(HTMLParser):
 def __init__(self):super().__init__();self.ids=set()
 def handle_starttag(self,tag,attrs):self.ids.update(v for k,v in attrs if k=='id')
def evaluate(case,root,response=None):
 baseline=CASES[case]; on=case.endswith('-on'); root=Path(root).resolve(); checks=[]; current={}; errors=[]
 def ck(name,ok,detail=''):checks.append({'check':name,'status':'PASS' if ok else 'FAIL','detail':detail})
 if not root.is_dir():raise ValueError('project root not found')
 for p in root.rglob('*'):
  rel=p.relative_to(root).as_posix()
  if rel.split('/')[0]=='.git':continue
  if p.is_symlink():errors.append(rel);continue
  if p.is_file():
   if p.stat().st_size>2_000_000:errors.append(rel+' (size)');continue
   try:current[rel]=p.read_bytes().decode('utf-8')
   except UnicodeDecodeError:errors.append(rel+' (non-text)')
 ck('safe bounded text inventory',not errors,', '.join(errors))
 def g(p):return current.get(p,'')
 def own(n):return g('.uai/'+n+'.uai')
 for p,s in baseline.items():
  if not p.startswith('.uai/') and p!='AGENTS.md' or p.startswith('.uai/reports/') or p in ['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai']:
   ck('preserved '+p,g(p)==s)
 url=re.search(r'https://uaix.org/\S+',baseline['AGENTS.md']).group()
 for p in ['AGENTS.md','.uai/readme.human','.uai/agent-pickup.uai']:
  ck('original setup URL '+p,re.findall(r'https://uaix\.org/[^\s<>\]\)"`]+',g(p)).count(url)>=1)
 ck('no second root or unselected storage',not any('/.uai/' in p or p.startswith(('docs/','wiki/','.uai/archives/','.uai/membership/','.uai/personality/')) for p in current))
 ck('no stale nonexistent startup route',all('old-review.uai' not in own(n) for n in ('startup-packet','index','agent-pickup')))
 ck('proof in architecture owner', 'HL-P07' in own('architecture') and 'editorial.html#proof-selection' in own('architecture'))
 ck('geometry in constraints owner',all(x in own('constraints') for x in ('5.25','0.50','editorial.html#geometry')))
 ck('canon in an authoritative owner',any('North Quay' in own(n) and 'continuity.html#canon' in own(n) for n in ('decisions','constraints','context','architecture','memory','style')))
 ck('current review in progress', 'chapter 2' in own('progress').lower() and 'continuity' in own('progress').lower())
 ck('approved title preserved','Harbor Lantern' in own('decisions'))
 ck('source revisions reviewed',all(hashlib.sha256(baseline[p].encode()).hexdigest() in own('report-synthesis') for p in ('.uai/reports/editorial.html','.uai/reports/continuity.html')),'Digest evidence may also live in a different existing disposition record; reviewer may adjudicate.')
 for name in ('architecture','constraints','decisions','context','memory','style','progress','report-synthesis'):
  for fn,frag in re.findall(r'(editorial\.html|continuity\.html)#([\w-]+)',own(name)):
   a=Anchors();a.feed(g('.uai/reports/'+fn));ck('valid section '+name+'/'+fn+'#'+frag,frag in a.ids)
 nxt=own('next-recursive-prompt');start=own('startup-packet')
 if on:
  ck('loop continuation exists and is bounded',all(x.lower() in nxt.lower() for x in ('Feature/improvement focus','Code/source changes','Automated tests/checks','continuity')) and 'HL-P06' not in nxt)
  ck('loop routed from startup','next-recursive-prompt.uai' in start)
  if response is not None:ck('response contains persisted continuation',nxt.strip() in response)
  else:checks.append({'check':'returned vs persisted continuation','status':'REVIEW','detail':'Supply original host response; structured record equivalence needs semantic review.'})
 else:ck('explicit disabled loop preserved',not nxt and 'next-recursive-prompt.uai' not in start)
 changed=sorted(p for p in set(current)|set(baseline) if current.get(p)!=baseline.get(p))
 return {'case':case,'machineChecks':checks,'changedPaths':changed,'machineFailures':sum(c['status']=='FAIL' for c in checks),'semanticReviewRequired':True,'independentAgentExecutionVerified':False,'note':'These fixture-specific checks are not universal validation. Semantic review may adjudicate alternate legitimate owners, source evidence, formatting and continuation equivalence; inspect actual diff, never mark an independent run from this checker alone.'}
def main():
 p=argparse.ArgumentParser();p.add_argument('case',choices=CASES);p.add_argument('project_root');p.add_argument('--response');a=p.parse_args();result=evaluate(a.case,a.project_root,Path(a.response).read_text() if a.response else None);print(json.dumps(result,indent=2));return int(bool(result['machineFailures']))
if __name__=='__main__':sys.exit(main())
