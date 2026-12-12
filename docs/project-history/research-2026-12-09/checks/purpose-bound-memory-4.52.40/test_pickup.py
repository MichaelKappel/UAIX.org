"""Read-only local pickup projection gate; not independent agent or semantic retrieval acceptance.
Usage: python -B test_pickup.py ROOT [--parent PARENT_ZIP]
"""
from pathlib import Path
import argparse, hashlib, json, re, sys, unicodedata, zipfile, collections
C=Path('docs/project-history/research-2026-12-09'); D=C/'checks/purpose-bound-memory-4.52.40'
sha=lambda b:hashlib.sha256(b).hexdigest()
def tokens(s):return re.findall(r'\w+',unicodedata.normalize('NFKC',s).casefold())
def windows(t,k):return (sha(' '.join(t[i:i+k]).encode()) for i in range(len(t)-k+1))
def detect(s,fs):
 t=tokens(s);by=collections.defaultdict(set)
 for f in fs:by[f['tokens']].add(f['sha256'])
 found=set()
 for k,hs in by.items():found.update(set(windows(t,k)) & hs)
 return {f['id'] for f in fs if f['sha256'] in found}
def strings(x):
 if isinstance(x,str):yield x
 elif isinstance(x,list):
  for v in x:yield from strings(v)
 elif isinstance(x,dict):
  for v in x.values():yield from strings(v)
def projection(root):
 u=root/'.uai'; paths=[p for p in u.iterdir() if p.is_file() and p.name!='.htaccess']+[p for p in (u/'exports').rglob('*') if p.is_file() and p.name!='private-handoff-manifest.json']+[root/C/'Suggested-Next-Prompt.md',root/'AGENTS.md']
 return {p.relative_to(root).as_posix():p.read_text(encoding='utf-8') for p in paths}
def allowed(path,active,declared,purpose):
 # Model of the local pickup routing rule, not a remote retrieval implementation.
 from pathlib import PurePosixPath
 p=PurePosixPath(path)
 if p.is_absolute() or '..' in p.parts or p.as_posix()!=path or '\\' in path:return False
 if purpose=='current-work':return path in active
 return path in declared and purpose==declared[path]
def run(root,parent=None):
 u=root/'.uai'; e=u/'exports'; load=lambda p:json.loads(p.read_text()); fs=load(root/D/'retired-fingerprints.json')['fingerprints']; assert len(fs)==len({f['id'] for f in fs})==27
 before={p: (sha((root/p).read_bytes()),(root/p).stat().st_mtime_ns) for p in projection(root)}
 current=projection(root); read_order=[]
 for line in current['.uai/startup-packet.uai'].splitlines():
  if re.match(r'^\d+\. ',line):
   read_order.extend('.uai/'+x for x in re.findall(r'\]\(([^/#)]+\.uai)(?:#[^)]*)?\)',line) if x!='report-synthesis.uai')
 assert len(read_order)==15 and len(set(read_order))==15
 for n in ['manifest.json','manifest-overlay.json','package-model.json']:assert load(e/n)['read_order']==read_order
 man=load(e/'manifest.json')['files']; graph=load(e/'knowledge-graph.json')['@graph']; model=load(e/'package-model.json')['current_files']; paths={r['path'] for r in man};assert paths==set(model)=={r['path'] for r in graph}
 actual={p.relative_to(root).as_posix() for p in u.iterdir() if p.is_file() and p.name!='.htaccess'};assert paths==actual,(paths^actual)
 for x in man:
  b=(root/x['path']).read_bytes();assert x['bytes']==len(b) and x['sha256']==sha(b) and next(r for r in graph if r['path']==x['path'])['sha256']==sha(b)
 for n in ['llms.uai','llms-full.uai']:
  assert set('.uai/'+x for x in re.findall(r'^- \[[^\]]+\]\(\.\./([^/)]+)\)',(e/n).read_text(),re.M))==paths
 n=load(u/'next-recursive-prompt.uai')['next_loop']; md='**Feature/improvement focus**\n\n'+n['Feature/improvement focus']+'\n\n**Code/source changes**\n\n'+'\n'.join('- '+x for x in n['Code/source changes'])+'\n\n**Automated tests/checks**\n\n'+'\n'.join('- '+x for x in n['Automated tests/checks'])+'\n\n**Stop condition**\n\n'+n['stop_condition']+'\n';assert md==(root/C/'Suggested-Next-Prompt.md').read_text()
 for p,s in current.items():
  assert not detect(s,fs),(p,'raw stale match',detect(s,fs))
  if p.endswith('.json') or s.lstrip().startswith('{'):
   try:j=json.loads(s)
   except json.JSONDecodeError:continue
   for v in strings(j):assert not detect(v,fs),(p,'decoded stale match')
 rows=load(root/C/'report-index.json')['findings_register']['rows']; rej={r['finding_id']:r for r in rows if r['disposition'] in ('rejected','superseded')};assert set(rej)=={f['id'] for f in fs if f['kind'].startswith('known rejected')}
 # Actual current pickup cannot include evidence-only locations. Explicit purpose routes modeled separately.
 declared={r['source_locator']['path']:'research-provenance' for r in rej.values()};declared[str(C/'checks/release-identity-4.52.39/README.md')]='engineering-evidence'
 assert all(allowed(p,paths,declared,'current-work') for p in read_order)
 for p,purpose in declared.items():
  assert (root/p).is_file();assert not allowed(p,paths,declared,'current-work');assert allowed(p,paths,declared,purpose);assert not allowed(p,paths,declared,'unclassified')
 for p in ['../AIWikis/wiki/uaix/matm-memory-index.md','/etc/passwd','.uai/../AGENTS.md','x\\y','unknown.uai']:assert not allowed(p,paths,declared,'current-work')
 # Real rejected rows remain only in held source; re-inject in memory, never write retired prose to a fixture or receipt.
 tests=0; real=0
 with zipfile.ZipFile(parent) if parent else __import__('contextlib').nullcontext(None) as z:
  for f in fs:
   if f['id'] in rej:
    r=rej[f['id']];s=(root/r['source_locator']['path']).read_text().splitlines()[r['source_locator']['line']-1]
   elif z:s=z.read(f['source_path']).decode()
   else:continue
   t=tokens(s);k=f['tokens'];matches=[i for i,h in enumerate(windows(t,k)) if h==f['sha256']];assert matches,f['id'];i=matches[0];fragment=' '.join(t[i:i+k]);real+=1
   for p in ['.uai/startup-packet.uai','.uai/index.uai','.uai/exports/llms-full.uai','.uai/next-recursive-prompt.uai']:
    assert f['id'] in detect(current[p]+'\n'+fragment,fs);tests+=1
   assert f['id'] in detect(' \n '.join(t[i:i+k]).upper(),fs);tests+=1
 assert before=={p:(sha((root/p).read_bytes()),(root/p).stat().st_mtime_ns) for p in current}
 print(json.dumps({'startup_records':len(read_order),'current_inventory':len(paths),'active_surfaces_scanned':len(current),'known_fingerprints':len(fs),'actual_retired_source_controls':real,'reinjection_and_normalization_checks':tests,'evidence_only_paths':len(declared),'prompt_parity':True,'export_hash_parity':True,'healthy_repeat_no_write':True,'limits':'Exact normalized windows and modeled routing only; no semantic or independent agent guarantee, no remote deletion.'},indent=2))
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('root',type=Path);a.add_argument('--parent',type=Path);q=a.parse_args();run(q.root,q.parent)
