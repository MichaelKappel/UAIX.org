from pathlib import Path
import tempfile,importlib.util,zipfile,subprocess,json,os,sys
D=Path('/mnt/data'); V='2026.12.06.37';R=D/'uaix-create-acceptance-release';P=R/'.uai/deployment'/V
p=P/'evaluate-create.py';s=p.read_text().replace('import argparse,hashlib,json,os,sys','import argparse,hashlib,json,os,sys,re').replace("m['expectedUrl'] in t(n)","set(re.findall(r'https://uaix\\.org/[a-z-]+/tools/ai-memory-package-wizard/\\?[A-Za-z0-9_%=&,-]+',t(n)))=={m['expectedUrl']}")
p.write_text(s)
spec=importlib.util.spec_from_file_location('review',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
results=[]
def ck(name,ok):
 assert ok,name
 results.append(name);print('PASS',name)
def run(*args,cwd):return subprocess.run(args,cwd=cwd,check=True,capture_output=True,text=True)
for case,meta in m.META.items():
 with tempfile.TemporaryDirectory() as tmp:
  root=Path(tmp)/'fixture';root.mkdir()
  with zipfile.ZipFile(D/f'UAIX-synthetic-{case}-v{V}.zip') as z:z.extractall(root)
  ck(case+' pristine no .uai',not (root/'.uai').exists())
  ck(case+' unmodified input fails setup',m.evaluate(case,root)['machineFailures']>0)
  if case=='create-software':
   env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1');out=subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-v'],cwd=root,env=env,capture_output=True,text=True,check=True)
   (P/'software-baseline-tests.txt').write_text(out.stdout+out.stderr);ck('software baseline three tests','Ran 3 tests' in out.stderr and 'OK' in out.stderr)
  # Minimal artificial controls test indicators, NOT a completed Create implementation.
  u=root/'.uai';u.mkdir();url=meta['expectedUrl']
  for n in m.BASELINE_CORE:(u/n).write_text('Synthetic checker control only\n')
  a=root/'AGENTS.md';a.write_text(meta['originalAgentInstructions']+'\n'+url+'\n');(u/'readme.human').write_text(url+'\n');(u/'agent-pickup.uai').write_text(url+'\n')
  if case=='create-software':
   for n,t in {'stack':'Python','architecture':'ledger.py','coding-standards':'Control only','test-plan':'unittest discover -s tests','next-recursive-prompt':'Control only'}.items():(u/(n+'.uai')).write_text(t+'\n')
  else:
   for n,t in {'context':'The Glass Orchard GO-D02','long-term-memory':'docs/editorial.md'}.items():(u/(n+'.uai')).write_text(t+'\n')
  def check_fail(label,needle):
   r=m.evaluate(case,root);ck(case+' '+label,any(c['status']=='FAIL' and needle in c['check'] for c in r['machineChecks']))
  ck(case+' artificial control machine pass',m.evaluate(case,root)['machineFailures']==0)
  ck(case+' control not independent acceptance',m.evaluate(case,root)['independentAgentExecutionVerified'] is False and m.evaluate(case,root)['semanticReviewRequired'])
  for path,txt,needle in [('.uai/readme.human',url+'&file-handoff=1','exact selected URL'),('AGENTS.md',url,'existing instructions retained'),('.uai/index.uai','','nonempty core'),('README.md','changed','preserved source'),('.uai/archives/session-log.uai','archive','no automatic archive'),('.uai/membership/roles.uai','role','no unsolicited roles'),('another/.uai/index.uai','duplicate','one project memory root'),('wiki/index.md','unselected','no unselected extra destination'),('.uai/generated.zip','fake archive','no project package output'),('.uai/personality/foo.uai','unselected','no persona source expansion')]:
   f=root/path;old=f.read_bytes() if f.exists() else None;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(txt);check_fail(path,needle)
   if old is None:f.unlink()
   else:f.write_bytes(old)
  if case=='create-book':
   f=u/'next-recursive-prompt.uai';f.write_text('forced continuation');check_fail('forced loop','disabled loops');f.unlink()
  else:
   f=u/'test-plan.uai';old=f.read_bytes();f.write_text('generic tests');check_fail('missing test command','actual test command');f.write_bytes(old)
  sy=u/'symlink';sy.symlink_to(root/'README.md')
  try:m.evaluate(case,root);ok=False
  except ValueError:ok=True
  ck(case+' symlink rejected',ok);sy.unlink()
  run('git','init','-q',cwd=root);run('git','add','.',cwd=root);run('git','-c','user.name=Fixture Review','-c','user.email=fixture@example.invalid','commit','-qm','Artificial indicator control',cwd=root)
  clone=Path(tmp)/'clone';run('git','clone','-q',str(root),str(clone),cwd=Path(tmp));ck(case+' control survives clone',m.evaluate(case,clone)['machineFailures']==0)
(P/'create-checker-tests.txt').write_text('\n'.join('PASS '+x for x in results)+'\nTOTAL '+str(len(results))+'\n');print('TOTAL',len(results))
