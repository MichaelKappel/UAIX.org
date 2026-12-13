"""Bounded actual contract and synthetic lifecycle negative/positive cases."""
from pathlib import Path
import copy,json,sys,zipfile,tempfile,subprocess,hashlib
import jsonschema
from report_workflow import *
from memory_patch import prepare,apply_staged,pretty,SNAP,M,ALLOWED
R=Path(sys.argv[1]).resolve(); parent=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else None
C=(R/'memory-setup-contract.json').read_bytes();c=strict_json(C);P=sha(C);n=0

def ck(v,msg):
 global n
 assert v,msg;n+=1

def fail(f,msg):
 try:f()
 except (ValueError,KeyError,TypeError,OSError,AssertionError,jsonschema.ValidationError):ck(True,msg)
 else:raise AssertionError('accepted '+msg)
for op in OPS:
 p=c['guidanceFallback']['operationPaths'][op];pin=c['agentEntry']['operationGuidanceSha256'][op];actual=(R/p).read_bytes();u=f'https://uaix.org/en-us/tools/ai-memory-setup-url-builder/?operation={op}'
 args=dict(contract_pin=P,operation=op,guide_pin=pin,requested_url=u,authorized_source=True)
 r=recover_guidance(C,**args);ck(r['guidance']==actual and r['live-guidance']=='unavailable' and r['selection']=='unresolved' and r['completion']=='partial' and r['authority']=='not-established',op+' fallback')
 ck(recover_guidance(C,**args,live_bytes=actual,selection_verified=True)['guidance-source']=='live',op+' live')
 for field,value in [('contract_pin','0'*64),('guide_pin','0'*64),('authorized_source',False),('requested_url',u+'&operation='+op)]:fail(lambda field=field,value=value:recover_guidance(C,**{**args,field:value}),op+' '+field)
 fail(lambda:recover_guidance(C,**args,live_bytes=actual+b' '),op+' mismatch')
 if parent:
  with zipfile.ZipFile(parent) as z:fail(lambda:recover_guidance(z.read('memory-setup-contract.json'),**args),op+' stale parent')
 for loc in c['locales']:ck(recover_guidance(C,**{**args,'requested_url':u.replace('/en-us/','/'+loc+'/')})['guidance']==actual,'locale '+loc)
for p,row in c['guidanceFallback']['records'].items():ck(verify_record(row,row['sha256'])==(R/p).read_bytes(),p+' exact bytes')
raw=b'\xef\xbb\xbfLine\r\n\r\n'; row={'text':raw.decode('utf-8'),'bytes':len(raw),'sha256':sha(raw),'textEncoding':'UTF-8','encoding':'json-string'};ck(verify_record(strict_json(pretty(row)),sha(raw))==raw,'BOM and CRLF exact JSON round trip');fail(lambda:verify_record({**row,'text':row['text'].strip()},sha(raw)),'trimmed guidance')
a,ids=assignment_ids(6);b,ids2=assignment_ids(6,existing=[a]);ck(a!=b and not set(ids)&set(ids2) and len(ids)==6,'unique assignment batches');fail(lambda:assignment_ids(6,existing=[a],batch=a),'batch collision')
r1=report_identity(b'```md\r\n# Report\r\n```\r\n',ids[0],strip_wrapper=True);r2=report_identity(b'# Report\n',ids[0]);r3=report_identity(b'# Second\n',ids[1]);rendered=report_identity(b'only rendered text',ids[2],original_available=False)
ck(r1['original-sha256']!=r2['original-sha256'] and r1['normalized']==b'# Report' and r1['custody']=='restricted-local-review' and r1['publication-rights']=='unknown','raw derivative separation and rights hold');ck(rendered['original-sha256'] is None,'rendered-only honest')
x=reconcile_reports(ids[:2],[r1,r3,r1]);ck(x['complete'] and x['duplicates']=={ids[0]:1},'duplicate upload');ck(x==reconcile_reports(ids[:2],[r3,r1,r1]),'arbitrary order');ck(reconcile_reports(ids,[r1,r2,rendered])['conflicts']==[ids[0]],'revision conflict');ck(len(reconcile_reports(ids,[r1,rendered])['missing'])==5,'missing assignments');ck(not reconcile_reports(ids,[r1,rendered])['complete'],'rendered report not exact input')
obs={x:True for x in ('source-pin','exact-locator','source-version','retrieval-date','verification-method','artifact-identity','applicability','owner-authority','independent-review')};claim={'kind':'fact','researchers-agree':True}
ck(adjudicate_claim(claim,obs)=='verified-fact','fixture claim evidence');ck(adjudicate_claim(claim,{**obs,'unsafe':True})=='rejected','unanimous unsafe proposal rejected');ck(adjudicate_claim(claim,{**obs,'contradicted':True})=='rejected','incorrect symbol/interface claim');ck(adjudicate_claim(claim,{**obs,'conflict':True})=='blocked','conflicting workstreams');ck(adjudicate_claim({'kind':'recommendation'},obs)=='proposed','proposal not decision')
for field in obs:ck(adjudicate_claim(claim,{**obs,field:False})=='unknown','unknown '+field)
artifact='1'*64;seen={'task':'install','artifact':artifact,'verified':True,'owner-reconciled':True,'state':'completed'}
ck(reconcile_tasks(['install','review'],[seen],artifact)=={'pending':['review'],'completed':['install'],'blocked':[]},'completed not replayed');ck(reconcile_tasks(['install'],[{**seen,'artifact':'2'*64}],artifact)['pending']==['install'],'stale evidence cannot suppress');ck(reconcile_tasks(['install'],[seen,{**seen,'state':'blocked'}],artifact)['blocked']==['install'],'conflict not repeated');ck(reconcile_tasks(['install'],[{**seen,'verified':False}],artifact)['pending']==['install'],'unverified observation')
g=verification_gates({'identity':{'status':'verified','reason':'digest match','evidence':['fixture hash']}});vs=strict_json((R/'schemas/uaix-report-verification-v1.json').read_bytes());jsonschema.validate(g,vs);ck(g['overall']=='partial' and g['gates']['claim-evidence']['status']=='not-run' and g['gates']['authority']['status']=='not-run','independent gates');fail(lambda:jsonschema.validate({**g,'overall':'verified-within-declared-gates'},vs),'false overall success');fail(lambda:verification_gates({'identity':{'status':'verified','reason':'claimed','evidence':[]}}),'no evidence')
print('PASS',n,'guidance and report lifecycle checks',flush=True)
# Exact real-root stage exercise; changes are synthetic, kept outside input root.
projection=sha((R/M).read_bytes());snapshot=sha((R/SNAP).read_bytes());owner='.uai/progress.uai';before=(R/owner).read_bytes();replacement=before+b'\n## Synthetic memory patch fixture\n\nStaged example only.\n';refs={owner:['synthetic fixture, exact scoped test; not operational evidence']};patch=prepare(R,projection,snapshot,{owner:replacement},refs);schema=strict_json((R/'schemas/uaix-memory-patch-v1.json').read_bytes());jsonschema.validate(strict_json(patch),schema);ck(True,'patch schema')
fail(lambda:prepare(R,projection,snapshot,{'.uai/totem.uai':b'bad'},{'.uai/totem.uai':['fixture']}),'protected prepare');fail(lambda:prepare(R,'0'*64,snapshot,{owner:replacement},refs),'stale baseline')
with tempfile.TemporaryDirectory() as td:
 out=Path(td)/'stage';args=dict(approved_patch_pin=sha(patch),projection_pin=projection,snapshot_pin=snapshot,output=out,authorized=True,local_rights_verified=True)
 fail(lambda:apply_staged(R,patch,**{**args,'authorized':False}),'unauthorized apply');fail(lambda:apply_staged(R,patch,**{**args,'local_rights_verified':False}),'unknown rights');fail(lambda:apply_staged(R,patch,**{**args,'approved_patch_pin':'0'*64}),'wrong approved pin');fail(lambda:apply_staged(R,patch,**{**args,'projection_pin':'0'*64}),'stale apply')
 malicious=strict_json(patch);malicious['changes'][0]['path']='.uai/system-profile.uai';bad=pretty(malicious);fail(lambda:apply_staged(R,bad,**{**args,'approved_patch_pin':sha(bad)}),'protected settings path')
 def interruption():raise ValueError('fixture interrupted before atomic publication')
 fail(lambda:apply_staged(R,patch,**args,interrupt=interruption),'interrupted stage');ck(not out.exists() and not list(Path(td).iterdir()) and (R/owner).read_bytes()==before,'recovered unchanged source')
 res=apply_staged(R,patch,**args);ck(res['status']=='staged-verified' and res['activePersistence'] is False and res['softwareVersionChanged'] is False and (out/'checkout'/owner).read_bytes()==replacement and (R/owner).read_bytes()==before,'stage readback not activation');ck((out/'checkout'/'uaix-release.json').read_bytes()==(R/'uaix-release.json').read_bytes(),'software release unchanged');ck((out/'checkout'/SNAP).read_bytes()==(R/SNAP).read_bytes(),'original sealed snapshot receipt preserved')
 mtime=(out/'checkout'/owner).stat().st_mtime_ns;ck(apply_staged(R,patch,**args)==res and (out/'checkout'/owner).stat().st_mtime_ns==mtime,'idempotent repeat no writes');(out/'checkout'/owner).write_bytes(b'tampered');fail(lambda:apply_staged(R,patch,**args),'independent readback detects change')
print('PASS',n,'total report workflow and memory patch checks')
