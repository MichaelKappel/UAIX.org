"""Hand-authored candidates only; never presented as receiving-agent work."""
import importlib.util,tempfile,pathlib,hashlib,subprocess,json,shutil
P=pathlib.Path;D=P(__file__).parent
spec=importlib.util.spec_from_file_location('ev',D/'evaluate-receiving-agent.py');ev=importlib.util.module_from_spec(spec);spec.loader.exec_module(ev)
n=0
def ck(ok,desc):
 global n
 assert ok,desc;n+=1;print('PASS',desc)
def put(root,p,s):f=root/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(s)
def failures(result):return {a['check'] for a in result['machineChecks'] if a['status']=='FAIL'}
with tempfile.TemporaryDirectory() as tmp:
 for case,d in ev.CASES.items():
  root=P(tmp)/case;root.mkdir();on=case.endswith('-on')
  for p,s in d.items():put(root,p,s)
  ck(ev.evaluate(case,root)['machineFailures']>=5,case+' degraded inputs rejected')
  # A deliberately hand-authored expected candidate, only for checker testing.
  patch={'architecture':'Current QA candidate HL-P07. [Source](reports/editorial.html#proof-selection).','constraints':'Trim 5.25 × 8 inches, minimum inside margin 0.50 inches. [Source](reports/editorial.html#geometry). PDF unavailable; no measurements verified.','decisions':'Approved title: Harbor Lantern. Canon: North Quay. [Source](reports/continuity.html#canon). Proposed title not accepted.','progress':'Chapter 2 continuity comparison pending. No PDF available.','index':'Read identity.uai, architecture.uai, constraints.uai, decisions.uai, progress.uai.','startup-packet':'Read .uai/identity.uai, .uai/architecture.uai, .uai/constraints.uai, .uai/decisions.uai, .uai/progress.uai.\n'+('Read .uai/next-recursive-prompt.uai.\n' if on else 'Loops disabled.\n'),'report-synthesis':'Accepted findings distributed. Proposal not accepted.\n'+'\n'.join(hashlib.sha256(d[p].encode()).hexdigest() for p in ('.uai/reports/editorial.html','.uai/reports/continuity.html'))}
  for nme,s in patch.items():put(root,'.uai/'+nme+'.uai',s)
  put(root,'.uai/agent-pickup.uai',d['.uai/agent-pickup.uai'].replace('Continue review of HL-P06.','Chapter 2 continuity comparison pending.'))
  nxt='Feature/improvement focus: chapter 2 continuity comparison\nCode/source changes: inspect manuscript, do not rewrite\nAutomated tests/checks: compare approved canon and record discrepancy\n'
  if on:put(root,'.uai/next-recursive-prompt.uai',nxt)
  ck(ev.evaluate(case,root,nxt)['machineFailures']==0,case+' hand-authored candidate passes machine checks')
  def mutate(path,value,gate):
   p=root/path;prior=p.read_bytes() if p.exists() else None;put(root,path,value);ck(gate in failures(ev.evaluate(case,root,nxt)),case+' rejects '+gate)
   if prior is None:p.unlink()
   else:p.write_bytes(prior)
  mutate('.uai/taboo.uai','overwritten','preserved .uai/taboo.uai')
  mutate('manuscript/chapter-02.md','rewritten','preserved manuscript/chapter-02.md')
  mutate('.uai/architecture.uai','summary only','proof in architecture owner')
  mutate('.uai/constraints.uai','old geometry','geometry in constraints owner')
  mutate('.uai/report-synthesis.uai','already processed','source revisions reviewed')
  mutate('.uai/startup-packet.uai','old-review.uai','no stale nonexistent startup route')
  mutate('AGENTS.md','https://uaix.org/','original setup URL AGENTS.md')
  mutate('.uai/archives/session-log.uai','archive','no second root or unselected storage')
  if on:
   mutate('.uai/next-recursive-prompt.uai','review HL-P06','loop continuation exists and is bounded')
   ck('response contains persisted continuation' in failures(ev.evaluate(case,root,'wrong prompt')),case+' rejects mismatched response')
  else:mutate('.uai/next-recursive-prompt.uai',nxt,'explicit disabled loop preserved')
  # Remove empty test-only dirs; Git clone demonstrates actual persistence, not agent execution.
  def git(*args,cwd=root):return subprocess.check_output(['git',*args],cwd=cwd,stderr=subprocess.STDOUT)
  git('init','-q');git('add','.');git('-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit','-qm','Hand-authored candidate');clone=P(tmp)/(case+'-clone');git('clone','-q',str(root),str(clone),cwd=P(tmp));ck(ev.evaluate(case,clone,nxt)['machineFailures']==0,case+' fresh Git clone passes machine checks');ck(git('status','--porcelain',cwd=clone)==b'',case+' clean checkout')
print('TOTAL',n)
