"""Read-only current gate with isolated synthetic negatives; no retained duplicate receipts."""
from pathlib import Path
import sys,json,tempfile,shutil,hashlib,os,zipfile
from retention import Resolver,check,inventory,sha,INDEX,POLICY,HISTORY
root=Path(sys.argv[1]);parent=Path(sys.argv[2]) if len(sys.argv)>2 else None
count=0
def ck(ok,label):
 global count
 assert ok,label;count+=1

def blocked(fn,label):
 try:fn()
 except (ValueError,OSError,KeyError):ck(True,label)
 else:raise AssertionError(label)
def snapshot(r):return [(p.relative_to(r).as_posix(),p.stat().st_size,p.stat().st_mtime_ns,sha(p.read_bytes())) for p in sorted(r.rglob('*')) if p.is_file()]
before=snapshot(root);result=check(root);res=Resolver(root);ck(result==check(root),'repeat result');ck(before==snapshot(root),'healthy repeat no writes');ck(result['resolved_retired_paths']==len(res.maps),'all locators checked')
if parent:
 with zipfile.ZipFile(parent) as z:
  for name in res.maps:ck(res.resolve(name,'engineering-evidence')==z.read(name),'parent exact evidence '+name)
name=next(iter(res.maps));blocked(lambda:res.resolve(name,'current-work'),'no normal pickup');blocked(lambda:res.resolve('../AGENTS.md','engineering-evidence'),'no traversal');blocked(lambda:res.resolve('.uai/totem.uai','engineering-evidence'),'no arbitrary protected reads')
# Test actual package gates in a temporary hard-linked tree, never edit a linked source in place.
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp)/'root';shutil.copytree(root,t,copy_function=os.link)
 q=t/'docs/project-history/extra-receipt.json';q.write_text('{}');blocked(lambda:check(t),'new historical receipt blocked');q.unlink()
 q=t/'new-duplicate.txt';q.write_bytes((root/'AGENTS.md').read_bytes());blocked(lambda:check(t),'duplicate growth blocked');q.unlink()
 q=t/name;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(res.resolve(name,'engineering-evidence'));blocked(lambda:Resolver(t).verify(),'rematerialization blocked');q.unlink()
 kind,row=res.maps[name];target=row.get('target') or row.get('base') or row.get('source');q=t/target
 while target in res.maps:
  _,row=res.maps[target];target=row.get('target') or row.get('base') or row.get('source');q=t/target
 orig=q.read_bytes();q.unlink();q.write_bytes(orig+b' ');blocked(lambda:Resolver(t).resolve(name,'engineering-evidence'),'tampered canonical receipt blocked');blocked(lambda:check(t),'tampered history blocked');q.unlink();os.link(root/target,q)
 q=t/'new-large-file';q.write_bytes(b'x'*(result['payload_bytes']-inventory(root)['payload_bytes']+100));blocked(lambda:check(t),'growth blocked');q.unlink();ck(check(t)==result,'restored temporary fixture passes')
ck(before==snapshot(root),'original root unchanged by tests');print('PASS',count,'retention checks; resolved',len(res.maps),'historical locators; exact source comparison',bool(parent))
