import sys,pathlib,tempfile,json,copy,zipfile,subprocess,hashlib,base64,os
R=pathlib.Path(__file__).resolve().parents[4]; S=pathlib.Path(sys.argv[1])/'skills/uaix-memory-setup/scripts';sys.path.insert(0,str(S));import validate_local as v
count=0
def ok(name,c):
 global count
 assert c,name;count+=1;print('PASS',name)
def reject(name,f):
 try:f()
 except (ValueError,OSError,TypeError,KeyError,zipfile.BadZipFile):ok(name,True)
 else:raise AssertionError(name)
url='https://uaix.org/en-us/tools/ai-memory-package-wizard/?loops=1'
with tempfile.TemporaryDirectory() as tmp:
 t=pathlib.Path(tmp);p=t/'project';p.mkdir()
 def put(n,b):q=p/n;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
 for n in v.UNIVERSAL:put(n,b'synthetic reviewed evidence')
 for n in v.URL_ANCHORS:put(n,('Setup URL: '+url+'\n').encode())
 put('docs/reference.md',b'synthetic source')
 plan={'mode':'create','expectedSetupUrl':url,'requiredFiles':['.uai/identity.uai'],'protectedBase':{},'references':[{'from':'.uai/identity.uai','target':'docs/reference.md'}]}
 ok('read-only Create structural checks',v.audit(p,plan)['status']=='local_checks_passed')
 ok('semantic validation explicitly not run',v.audit(p,plan)['canonicalSemanticValidation']=='not_run')
 update=copy.deepcopy(plan);update['mode']='update';update['protectedBase']={n:v.digest((p/n).read_bytes()) for n in v.ANCHORS}
 ok('Update protected digests match',v.audit(p,update)['status']=='local_checks_passed')
 put('.uai/taboo.uai',b'changed');ok('changed protected anchor blocked',v.audit(p,update)['status']=='blocked');put('.uai/taboo.uai',b'synthetic reviewed evidence')
 put('AGENTS.md',(url+'&extra=1').encode());ok('URL prefix not accepted',v.audit(p,plan)['status']=='blocked');put('AGENTS.md',url.encode())
 put('.uai/agent-pickup.uai',(url+'\n'+url+'&extra=1').encode());ok('conflicting URL blocked',v.audit(p,plan)['status']=='blocked');put('.uai/agent-pickup.uai',url.encode())
 (p/'docs/reference.md').unlink();ok('missing declared link blocked',v.audit(p,plan)['status']=='blocked');put('docs/reference.md',b'synthetic source')
 put('.uai/progress.uai',b'ghp_'+b'A'*36);r=v.audit(p,plan);ok('obvious synthetic credential pattern blocked',r['status']=='blocked' and 'ghp_' not in json.dumps(r));put('.uai/progress.uai',b'ordinary')
 (p/'.uai/progress.uai').unlink();(p/'.uai/progress.uai').symlink_to(p/'AGENTS.md');ok('symlink rejected',v.audit(p,plan)['status']=='blocked');(p/'.uai/progress.uai').unlink();put('.uai/progress.uai',b'ordinary')
 q=copy.deepcopy(plan);q['requiredFiles']=['../escape'];reject('traversal rejected',lambda:v.audit(p,q))
 q=copy.deepcopy(plan);q['requiredFiles']=['.uai/Identity.uai'];reject('case conflict rejected',lambda:v.audit(p,q))
 q=copy.deepcopy(plan);q['expectedSetupUrl']=url+'&mode=create';reject('mode not permitted in URL',lambda:v.audit(p,q))
 q=copy.deepcopy(update);q['protectedBase']={};reject('missing update baseline',lambda:v.audit(p,q))
 canonical=R/'.uaix-runtime/data/wizard/packages/advanced-persona/uaix-advanced-persona-profile-package.zip';apurl='https://uaix.org/en-us/tools/ai-memory-package-wizard/?advanced-persona=1&loops=1'
 a=v.persona_zip(canonical,apurl);ok('actual shipped persona template has 36 canonical paths',a['presentCanonicalFileCount']==a['expectedCanonicalFileCount']==36);ok('shipped template does not falsely pass activation',a['readinessState']=='activation_blocked' and not a['valid'])
 # Independently invoke unchanged native browser validator directly, compare projected diagnostic sequence.
 with zipfile.ZipFile(canonical) as z:entries=[{'path':n,'base64':base64.b64encode(z.read(n)).decode()} for n in z.namelist() if not n.endswith('/')]
 code='const v=require(process.argv[1]),c=require(process.argv[2]),d=JSON.parse(require("fs").readFileSync(0,"utf8"));const r=v.validateEntries(d.entries.map(e=>({path:e.path,bytes:Buffer.from(e.base64,"base64")})),c,{expectedRoute:d.expectedRoute});console.log(JSON.stringify({status:r.status,diagnostics:r.diagnostics.map(x=>({code:x.code,severity:x.severity})),readinessState:r.readiness.state??r.readiness.status}));'
 b=json.loads(subprocess.check_output(['node','-e',code,str(R/'assets/js/advanced-persona-validator.js'),str(R/'.uaix-runtime/data/api/uai-1/advanced-persona-contract.json')],input=json.dumps({'entries':entries,'expectedRoute':apurl}),text=True));ok('native validator result parity',all(a[k]==b[k] for k in b))
 bad=t/'bad.zip'
 with zipfile.ZipFile(bad,'w') as z:z.writestr('../escape',b'x')
 reject('unsafe persona archive path rejected',lambda:v.persona_zip(bad,apurl))
 with zipfile.ZipFile(bad,'w') as z:z.writestr('.uai/a',b'x');z.writestr('.uai/A',b'x')
 reject('case-colliding archive rejected',lambda:v.persona_zip(bad,apurl))
 reject('overlay route not silently accepted',lambda:v.persona_zip(canonical,apurl+'&persona-safety-overlay=1'))
 ok('pinned validator exact native bytes',(S/'vendor/advanced-persona-validator.cjs').read_bytes()==(R/'assets/js/advanced-persona-validator.js').read_bytes())
 ok('pinned contract exact native bytes',(S/'vendor/advanced-persona-contract.json').read_bytes()==(R/'.uaix-runtime/data/api/uai-1/advanced-persona-contract.json').read_bytes())
print('TOTAL',count)
