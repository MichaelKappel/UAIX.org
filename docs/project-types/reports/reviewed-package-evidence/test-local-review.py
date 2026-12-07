import pathlib, tempfile, importlib.util, hashlib, json, os, sys, zipfile, shutil, subprocess
from jsonschema import Draft202012Validator
R=pathlib.Path(__file__).resolve().parents[4]; plugin=pathlib.Path(sys.argv[1]); source=plugin/'skills/uaix-memory-setup/scripts/local_review.py'; spec=importlib.util.spec_from_file_location('local_review',source); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m); count=0
def ok(n,c):
 global count
 assert c,n;count+=1;print('PASS',n)
def rejected(n,f):
 try:f()
 except (ValueError,OSError,KeyError,TypeError):ok(n,True)
 else:raise AssertionError(n)
def put(root,n,b):
 p=root/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
with tempfile.TemporaryDirectory() as t:
 root=pathlib.Path(t); dest=root/'dest';cand=root/'candidate';dest.mkdir();cand.mkdir()
 for n in m.UNIVERSAL:put(cand,n,('synthetic '+n).encode())
 put(cand,'AGENTS.md',b'synthetic startup');plan,h=m.preview(dest,cand,'create');ok('create preview no writes',not list(dest.iterdir()) and len(plan['files'])==9)
 rejected('wrong review token',lambda:m.apply(dest,cand,'create','wrong'))
 r=m.apply(dest,cand,'create',h);ok('reviewed Create additions read back',len(r['created'])==9 and r['semanticValidation']=='not_run');rejected('existing Create blocked',lambda:m.preview(dest,cand,'create'))
 plan,h=m.preview(dest,cand,'update');r=m.apply(dest,cand,'update',h);ok('repeat update no changes',not r['created'] and len(r['unchanged'])==9)
 put(dest,'.uai/custom.uai',b'user-owned knowledge');put(cand,'.uai/new.uai',b'reviewed new record');plan,h=m.preview(dest,cand,'update');r=m.apply(dest,cand,'update',h);ok('additive Update preserves user knowledge',r['created']==['.uai/new.uai'] and (dest/'.uai/custom.uai').read_bytes()==b'user-owned knowledge')
 put(cand,'.uai/identity.uai',b'generic replacement');plan,h=m.preview(dest,cand,'update');rejected('user-authored conflict blocked',lambda:m.apply(dest,cand,'update',h));ok('identity unchanged',(dest/'.uai/identity.uai').read_bytes()!=b'generic replacement');shutil.copy2(dest/'.uai/identity.uai',cand/'.uai/identity.uai')
 put(cand,'.uai/taboo.uai',b'changed anchor');plan,h=m.preview(dest,cand,'update');rejected('protected change refused',lambda:m.apply(dest,cand,'update',h));shutil.copy2(dest/'.uai/taboo.uai',cand/'.uai/taboo.uai')
 put(cand,'.uai/stale.uai',b'first');plan,h=m.preview(dest,cand,'update');put(cand,'.uai/stale.uai',b'changed');rejected('stale candidate refused',lambda:m.apply(dest,cand,'update',h));(cand/'.uai/stale.uai').unlink()
 put(cand,'.uai/target.uai',b'new');plan,h=m.preview(dest,cand,'update');put(dest,'.uai/target.uai',b'concurrent user');rejected('concurrent destination refused',lambda:m.apply(dest,cand,'update',h));ok('concurrent bytes preserved',(dest/'.uai/target.uai').read_bytes()==b'concurrent user');(cand/'.uai/target.uai').unlink()
 (cand/'.uai/symlink.uai').symlink_to(dest/'.uai/custom.uai');rejected('candidate symlink refused',lambda:m.preview(dest,cand,'update'));(cand/'.uai/symlink.uai').unlink()
 put(cand,'.uai/CASE.uai',b'x');put(dest,'.uai/case.uai',b'y');rejected('case collision refused',lambda:m.preview(dest,cand,'update'));(cand/'.uai/CASE.uai').unlink()
 put(cand,'.git/config',b'x');rejected('unapproved .git path refused',lambda:m.preview(dest,cand,'update'));shutil.rmtree(cand/'.git')
 for name in ('../x','/x','C:/x','a\\b','a//b','a/CON.txt','a/b.'):rejected('unsafe path '+name,lambda name=name:m.path_ok(name))
 # Test failed second addition rollback without touching prior destination.
 put(cand,'.uai/aaa-new.uai',b'new1');put(cand,'.uai/zzz-new.uai',b'new2');plan,h=m.preview(dest,cand,'update');orig=m.os.link;calls=[0]
 def fault(*a,**kw):
  calls[0]+=1
  if calls[0]==2:raise OSError('synthetic failure')
  return orig(*a,**kw)
 m.os.link=fault
 try:rejected('simulated partial failure',lambda:m.apply(dest,cand,'update',h))
 finally:m.os.link=orig
 ok('rollback verified additions',not (dest/'.uai/aaa-new.uai').exists() and not (dest/'.uai/zzz-new.uai').exists() and not list((dest/'.uai').glob('.uaix-stage-*')))
 shard=R/'.uaix-runtime/data/api/prebuilt/ai-memory-package-wizard.bundle.project-ai-memory.json';p=root/'shard.json';p.write_bytes(shard.read_bytes());ok('canonical shard integrity',m.verify_shard(p,m.digest(p.read_bytes()))['files']==30);rejected('bad shard digest',lambda:m.verify_shard(p,'0'*64));d=json.loads(p.read_text());d['files'][0]['path']='../unsafe';p.write_text(json.dumps(d));rejected('shard traversal rejected',lambda:m.verify_shard(p,m.digest(p.read_bytes())))
 for pth in ('plugin.json','mcp.json'):
  v=json.loads((plugin/pth).read_text());ok('manifest parse '+pth,'$schema' in v)
 ok('skill required frontmatter',(plugin/'skills/uaix-memory-setup/SKILL.md').read_text().startswith('---\nname: uaix-memory-setup\ndescription:'))
 ok('plugin endpoint is setup-only',json.loads((plugin/'mcp.json').read_text())['mcpServers']['uaix-memory-setup']['url']=='https://uaix.org/api/mcp/setup')
print('TOTAL',count)
