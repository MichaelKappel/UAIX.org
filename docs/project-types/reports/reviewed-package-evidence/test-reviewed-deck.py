import sys, pathlib, tempfile, subprocess, json, zipfile, hashlib, stat, io, shutil, warnings
R=pathlib.Path(__file__).resolve().parents[4]; plugin=pathlib.Path(sys.argv[1]);sys.path.insert(0,str(plugin/'skills/uaix-memory-setup/scripts'));import reviewed_deck as m
n=0
def ok(label,cond):
 global n
 assert cond,label;n+=1;print('PASS',label)
def rejected(label,f):
 try:f()
 except (ValueError,OSError,KeyError,TypeError,zipfile.BadZipFile):ok(label,True)
 else:raise AssertionError(label)
def put(root,path,b):
 p=root/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
url='https://uaix.org/en-us/tools/ai-memory-package-wizard/?loops=1&project=book&code=no'
with tempfile.TemporaryDirectory() as tmp:
 t=pathlib.Path(tmp);dest=t/'repo';dest.mkdir();subprocess.run(['git','init','-q',str(dest)],check=True)
 # Real canonical public shard bytes for universal records; synthetic reviewed project-specific population.
 shard=json.loads((R/'.uaix-runtime/data/api/prebuilt/ai-memory-package-wizard.bundle.project-ai-memory.json').read_text());source={f['path']:f['content'] for f in shard['files']}
 d={p:source.get(p,'Synthetic evidence-grounded fixture: '+p+'\n').encode() for p in m.UNIVERSAL}
 for p in m.URL_ANCHORS:d[p]=('Synthetic reviewed pickup.\n'+url+'\n').encode()
 for p in ('.uai/system-profile.uai','.uai/receiver-brief.uai','.uai/context.uai','.uai/constraints.uai','.uai/index.uai','.uai/operations.uai','.uai/test-plan.uai','.uai/coding-standards.uai','.uai/architecture.uai','.uai/next-recursive-prompt.uai'):
  d[p]=('Synthetic book project reviewed file: '+p+'\n').encode()
 d['.uai/context.uai']=b'Canonical manuscript: local manuscript.md. No code declared.\n'
 paths=sorted([*d,m.MANIFEST]);manifest={'schema':'uaix.memory_package.manifest.v2','wizard_version':'uai-ai-memory-wizard@3','bundle_id':'project-ai-memory','universal_required_files':sorted(m.UNIVERSAL),'generated_files':paths,'required_files_effective':paths,'advanced_persona_profile':{'enabled':False}}
 d[m.MANIFEST]=json.dumps(manifest).encode()
 z=t/'candidate.zip';review=t/'review.json'
 # Use production Wizard's actual ZIP writer on explicitly synthetic manifest/file deck, no browser or remote dependency.
 js="""const fs=require('fs');global.window={TextEncoder,TextDecoder,Blob};require(process.argv[1]);let x=JSON.parse(fs.readFileSync(0,'utf8'));const files=Object.entries(x).map(([path,b64])=>({path,bytes:Uint8Array.from(Buffer.from(b64,'base64'))}));let manifest=Buffer.from(x['.uai/exports/manifest.json'],'base64').toString();window.__uaixMemoryWizardPackageModule.createZipBlob(files,{manifestPath:'.uai/exports/manifest.json',expectedManifestContent:manifest,expectedGeneratedPaths:JSON.parse(manifest).generated_files,bundleId:'project-ai-memory'}).arrayBuffer().then(b=>fs.writeFileSync(process.argv[2],Buffer.from(b)));"""
 import base64
 def make_zip(data,production=False):
  if production:subprocess.run(['node','-e',js,str(R/'assets/js/ai-memory-wizard-package.js'),str(z)],input=json.dumps({k:base64.b64encode(v).decode() for k,v in data.items()}),text=True,check=True)
  else:
   with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as a:
    for k,v in data.items():a.writestr(k,v)
 def rev(mode='create',preserve=(),approved=None,expected=url):
  review.write_text(json.dumps({'mode':mode,'archiveSha256':m.digest(z.read_bytes()),'expectedSetupUrl':expected,'approvedFiles':list(approved if approved is not None else d),'preserveExisting':list(preserve)}))
 def plan():return m.preview(dest,z,review)
 def apply(token):return m.apply(dest,z,review,token)
 make_zip(d,True);rev();p,h,_=plan();ok('actual Wizard ZIP writer full synthetic deck inventory',len(p['files'])==len(d)==len(paths));ok('preview no project writes',not (dest/'.uai').exists());rejected('wrong confirmation',lambda:apply('0'*64));r=apply(h);ok('Create exclusive write/readback',len(r['created'])==len(d) and not r['installationClaim']);ok('all exact bytes read back',all((dest/k).read_bytes()==v for k,v in d.items()));rejected('Create over existing memory',plan)
 # Actual source control transfer, not merely copy simulation.
 subprocess.run(['git','-C',str(dest),'add','--all'],check=True);subprocess.run(['git','-C',str(dest),'-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit','-qm','Synthetic reviewed memory'],check=True);clone=t/'clone';subprocess.run(['git','clone','-q',str(dest),str(clone)],check=True);ok('Git clone exact full reviewed deck',all((clone/k).read_bytes()==v for k,v in d.items()))
 rev('update');p,h,_=plan();r=apply(h);ok('repeated Update is no-op',not r['created'] and len(r['unchanged'])==len(d))
 # Preserve a user-authored context, a protected anchor and pre-existing unrelated memory. Add new record with already-declared manifest inventory unchanged.
 put(dest,'.uai/context.uai',b'User reviewed knowledge, do not overwrite.');put(dest,'.uai/taboo.uai',b'Original user approved protected anchor.');put(dest,'.uai/local-note.uai',b'Unrelated user knowledge.');(dest/'.uai/operations.uai').unlink();rev('update');rejected('protected conflict must be explicitly preserved',plan)
 rev('update',['.uai/taboo.uai']);p,h,_=plan();rejected('ordinary conflict cannot be silently overwritten',lambda:apply(h));rev('update',['.uai/taboo.uai','.uai/context.uai']);p,h,_=plan();r=apply(h);ok('reviewed preservation + missing record addition',r['created']==['.uai/operations.uai'] and set(r['preserved'])=={'.uai/taboo.uai','.uai/context.uai'});ok('protected and unrelated knowledge preserved',(dest/'.uai/taboo.uai').read_bytes()==b'Original user approved protected anchor.' and (dest/'.uai/local-note.uai').read_bytes()==b'Unrelated user knowledge.')
 (dest/'.uai/operations.uai').unlink();p,h,_=plan();put(dest,'.uai/operations.uai',b'concurrent edit');rejected('stale base token blocked',lambda:apply(h));ok('concurrent bytes preserved',(dest/'.uai/operations.uai').read_bytes()==b'concurrent edit');(dest/'.uai/operations.uai').unlink()
 # Two additions and simulated second-link failure; rollback only new exact bytes.
 (dest/'.uai/system-profile.uai').unlink();p,h,_=plan();orig=m.os.link;calls=[0]
 def fault(*a,**kw):
  calls[0]+=1
  if calls[0]==2:raise OSError('synthetic failure')
  return orig(*a,**kw)
 m.os.link=fault
 try:rejected('partial write failure',lambda:apply(h))
 finally:m.os.link=orig
 ok('partial write rollback',not (dest/'.uai/operations.uai').exists() and not (dest/'.uai/system-profile.uai').exists() and not list(dest.rglob('.uaix-stage-*')))
 # Wrong archive hash / incomplete approval / changed URL / legacy starter.
 saved=z.read_bytes();pres=['.uai/taboo.uai','.uai/context.uai'];rev('update',pres,approved=list(d)[:-1]);rejected('exact archive inventory approval required',plan);rev('update',pres);z.write_bytes(saved+b'changed');rejected('stale archive bytes rejected',plan);z.write_bytes(saved)
 rev('update',pres,expected=url.replace('code=no','code=yes'));rejected('mismatched update URL',plan)
 legacy=R/'.uaix-runtime/data/wizard/packages/ai-memory/uai-project-handoff-starter.zip';rejected('legacy raw starter not admitted',lambda:m.manifest_paths(m.archive(legacy,m.digest(legacy.read_bytes()))))
 for name in ['../escape','.git/config','.uai/archives/old.uai','.uai/membership/roles.uai','.uai/CON.txt','.uai/bad?.uai']:
  make_zip({**d,name:b'x'});rejected('unsafe/out-of-scope '+name,lambda:m.archive(z,m.digest(z.read_bytes())))
 for names in [('.uai/Case/a.uai','.uai/case/b.uai'),('.uai/a','.uai/a/b.uai'),('.uai/INDEX.uai','.uai/index.uai')]:
  make_zip({**d,names[0]:b'x',names[1]:b'y'});rejected('case or hierarchy conflict '+names[0],lambda:m.archive(z,m.digest(z.read_bytes())))
 with zipfile.ZipFile(z,'w') as a:
  info=zipfile.ZipInfo('.uai/link.uai');info.create_system=3;info.external_attr=(stat.S_IFLNK|0o777)<<16;a.writestr(info,b'outside')
 rejected('ZIP symlink rejected',lambda:m.archive(z,m.digest(z.read_bytes())))
 with warnings.catch_warnings():
  warnings.simplefilter('ignore')
  with zipfile.ZipFile(z,'w') as a:a.writestr('.uai/dup.uai',b'a');a.writestr('.uai/dup.uai',b'b')
 rejected('duplicate ZIP member rejected',lambda:m.archive(z,m.digest(z.read_bytes())))
 dd=dict(d);dd.pop('.uai/system-profile.uai');make_zip(dd);rev('update',pres,approved=dd);rejected('manifest missing declared path',plan)
 dd=dict(d);dd['docs/private.md']=b'not selected';make_zip(dd);rev('update',pres,approved=dd);rejected('unselected docs target',plan)
 dd=dict(d);dd['.uai/persona.uai']=b'not reviewed';make_zip(dd);rev('update',pres,approved=dd);rejected('persona deck routed to separate review',plan)
 make_zip(d);rev('update',pres);(dest/'.uai/operations.uai').symlink_to(dest/'.uai/local-note.uai');rejected('destination symlink rejected',plan);(dest/'.uai/operations.uai').unlink()
 # Actual CLI read-only preview result.
 c=subprocess.run([sys.executable,str(pathlib.Path(m.__file__)),'preview',str(dest),str(z),str(review)],capture_output=True,text=True,check=True);ok('CLI preview returns review token',len(json.loads(c.stdout)['confirmToken'])==64)
print('TOTAL',n)
