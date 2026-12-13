"""Actual owner changes/readback on isolated full project fixtures; not autonomous agent acceptance."""
from pathlib import Path
import sys,tempfile,copy,zipfile,json
from scoped_ingest import execute
from memory_patch import raw,baseline,M,SNAP
from report_workflow import sha,Blocked
R=Path(sys.argv[1]).resolve(); pp=sha(raw(R,M));sp=sha(raw(R,SNAP));baseline(R,pp,sp);n=0
A='.uai/architecture.uai'; P='.uai/progress.uai'; O='.uai/operations.uai'; C='.uai/context.uai'; T='.uai/totem.uai'; S='.uai/startup-packet.uai'
observed={x:True for x in ('source-pin','exact-locator','source-version','retrieval-date','verification-method','artifact-identity','applicability','owner-authority','independent-review')}
def ck(ok,msg):
 global n
 assert ok,msg;n+=1
def fail(fn,msg):
 try:fn()
 except (ValueError,KeyError,OSError):ck(True,msg)
 else:raise AssertionError(msg)
with tempfile.TemporaryDirectory() as td:
 d=Path(td); evidence=d/'evidence';evidence.mkdir(); reports=[]
 for i in range(8):
  p=evidence/f'report-{i+1}.md';p.write_text('\n'.join(f'Finding {j:02}: synthetic reviewed material' for j in range(i*5+1,i*5+6))+'\n');reports.append(p)
 def auth(root,**changes):
  a={'rootVerified':True,'reviewAuthorized':True,'policyInspected':True,'requiresExactPatchApproval':False,'currentAuthorizedExecution':True,'sourceRoots':[str(evidence)],'globalStartup':['AGENTS.md'],'reviewedStartup':{x:sha(raw(root,x)) for x in ('AGENTS.md',S)},'owners':{x:{'writeAuthorized':True,'restrictedLocal':True,'reviewedSha256':sha(raw(root,x)),'kinds':['fact','proposal','unresolved'],'startup':[S] if x==O else []} for x in (A,P,O,C)}};a.update(changes);return a
 def row(i,owner=A,kind='fact',**changes):
  src=reports[(i-1)//5];f={'id':f'F{i:02}','owner':owner,'kind':kind,'text':f'Synthetic reviewed scoped fact {i:02}.','sourcePath':str(src),'sourceSha256':sha(src.read_bytes()),'sourceLocator':f'Finding {i:02}: synthetic reviewed material','localRightsVerified':True,'reviewedOwnerText':True,'observed':dict(observed)};f.update(changes);return f
 # 8 reports, 40 material findings, 19 overlaps. Unverified claims and workstream conflicts local only.
 exact=raw(R,A).decode().splitlines()[8];assert exact.strip()
 rows=[row(i,existingExactText=exact,equivalenceVerified=True) for i in range(1,20)]
 rows += [row(20),row(21,P),row(22,O),row(23,C),row(24,P,kind='proposal',text='Synthetic proposed mechanism, not approved.'),row(25,P,kind='unresolved',text='Synthetic unresolved source question.'),row(26,A,observed={**observed,'source-pin':False}),row(27,A,observed={**observed,'conflict':True}),row(28,T),row(29,A,observed={**observed,'unsafe':True}),row(30,P,unresolvedDependencies=['F27']),row(31,A,localRightsVerified=False),row(32,P,sourceSha256='0'*64),row(33,A,sourceLocator='not in source'),row(34,P,kind='proposal',text='Synthetic second proposal.'),row(35,O),row(36,C),row(37,A),row(38,P),row(39,A),row(40,P)]
 args=dict(projection_pin=pp,snapshot_pin=sp,authority=auth(R),findings=rows,formal_guidance='unavailable')
 b=execute(R,mode='review-only',**args);ck(b['status']=='reviewed-no-writes' and not b['artifactReturned'] and not b['ownerReadback'],'review no writes')
 b=execute(R,mode='prepare-patch',**args);ck(b['status']=='patch-prepared-not-applied' and b['patch'] and not b['ownerReadback'],'prepare no activation')
 out=d/'returned'; b=execute(R,mode='integrate-accepted',output=out,**args);q=out/'checkout';ck(b['status']=='integrated-returned-artifact' and b['artifactReturned'] and b['partial'],'integration actually returns partial artifact');ck(b['formalCompletion']=='partial' and b['formalGuidance']=='unavailable','guidance unavailable separate');ck(len(b['findings'])==40 and len([v for v in b['findings'].values() if v['status']=='already-represented'])==19,'eight/forty/19 overlaps');ck(set(b['ownerReadback'])=={A,P,O,C},'actual owners updated');ck(all(sha(raw(q,p))==h and raw(q,p)!=raw(R,p) for p,h in b['ownerReadback'].items()),'actual owner bytes read back');ck('recorded-proposal' in raw(q,P).decode() and 'recorded-unresolved' in raw(q,P).decode(),'proposal and unresolved not enacted');ck(b['findings']['F26']['status']=='blocked' and b['findings']['F27']['status']=='blocked' and b['findings']['F29']['status']=='rejected' and b['findings']['F30']['status']=='blocked','localized claim/dependency blockers');ck(b['findings']['F28']['status']=='blocked' and raw(q,T)==raw(R,T),'protected unchanged');ck(b['findings']['F31']['status']=='blocked' and b['findings']['F32']['status']=='blocked' and b['findings']['F33']['status']=='blocked','custody, pin, locator');ck(all(raw(q,p)==raw(R,p) for p in ['.uai/taboo.uai','.uai/talisman.uai','.uai/system-profile.uai','uaix-release.json','.uai/interoperability-program.uai']),'protected and version preservation');ck(not b['activeRemotePersistence'] and not b['publication'] and not b['deployment'] and not b['softwareVersionChanged'],'no expanded authority');ck(sha((out/'baseline-snapshot.json').read_bytes())==sp,'original receipt preserved');baseline(q,b['resultProjectionSha256'],b['resultSnapshotSha256']);ck(True,'new exact memory snapshot');baseline(R,pp,sp);ck(True,'source baseline unchanged');ck(all(sha(p.read_bytes())==rows[(i)*5]['sourceSha256'] for i,p in enumerate(reports)),'original reports unchanged')
 # Reingest same inputs against returned artifact, after actual new owner review. No duplicate entries or timestamp changes.
 before={p:(q/p).stat().st_mtime_ns for p in b['ownerReadback']};rep=execute(q,mode='integrate-accepted',projection_pin=b['resultProjectionSha256'],snapshot_pin=b['resultSnapshotSha256'],authority=auth(q),findings=list(reversed(rows)),output=d/'repeat',formal_guidance='fallback-verified');ck(rep['status']=='no-owner-changes' and not (d/'repeat').exists() and before=={p:(q/p).stat().st_mtime_ns for p in before},'idempotent reingest against returned artifact')
 # One owner dependency unread, unrelated optional persona missing; independent owners still written.
 au=auth(R);del au['reviewedStartup'][S];au['optionalPersonaUnavailable']=True
 v=execute(R,mode='integrate-accepted',projection_pin=pp,snapshot_pin=sp,authority=au,findings=[row(20,A),row(22,O)],output=d/'local-block');ck(v['status']=='integrated-returned-artifact' and O in v['readCoverage'] and S in v['readCoverage'] and v['findings']['F22']['status']=='blocked' and set(v['ownerReadback'])=={A},'applicable startup read then local block; unrelated persona not global')
 # Established extra approval remains real, not invented. Exact approval binds bytes.
 au=auth(R,requiresExactPatchApproval=True);v=execute(R,mode='integrate-accepted',projection_pin=pp,snapshot_pin=sp,authority=au,findings=[row(20)],output=d/'policy-block');ck(v['status']=='blocked-by-established-patch-policy' and not (d/'policy-block').exists(),'actual additional approval policy honored')
 vv=execute(R,mode='integrate-accepted',projection_pin=pp,snapshot_pin=sp,authority=au,findings=[row(20)],output=d/'policy-approved',approved_patch_pin=v['patchSha256']);ck(vv['artifactReturned'],'actual policy approved exact digest')
 fail(lambda:execute(R,mode='integrate-accepted',projection_pin=pp,snapshot_pin=sp,authority=auth(R,currentAuthorizedExecution=False),findings=[row(20)],output=d/'global-block'),'global authorization missing');ck(not (d/'global-block').exists(),'no global unauthorized writes')
 fail(lambda:execute(R,mode='integrate-accepted',projection_pin='0'*64,snapshot_pin=sp,authority=auth(R),findings=[row(20)],output=d/'integrity-block'),'global integrity fails');ck(not (d/'integrity-block').exists(),'no unsafe integrity writes')
 # Same ID conflicting revisions block only that finding, exact duplicate rows no multiplication.
 f=row(20);v=execute(R,mode='review-only',projection_pin=pp,snapshot_pin=sp,authority=auth(R),findings=[f,{**f,'text':'Conflicting revised claim'},row(21,P),row(21,P)]);ck(v['findings']['F20']['status']=='blocked' and v['findings']['F21']['status']=='review-integrated-fact' and len(v['findings'])==2,'duplicate/conflicting finding identities scoped')
 # Reuse review-phase input bytes only within this invocation, not semantic authority.
 ck(b['reviewInputReuse']=={'uniqueRootRecords':6,'uniqueReportSources':8,'sourceRechecks':7,'invalidatedSources':0,'semanticReviewInferred':False},'eight reviewed sources, seven relied-on source rechecks, six root records; no semantic inference')
 # Group real exceptions, not additional questions about already authorized work.
 v=execute(R,mode='review-only',projection_pin=pp,snapshot_pin=sp,authority=auth(R),findings=[row(20,observed={**observed,'source-pin':False}),row(21,A,observed={**observed,'source-pin':False}),row(22,O)])
 ck(len(v['exceptionGroups'])==1 and v['exceptionGroups'][0]['findings']==['F20','F21'] and v['findings']['F22']['status']=='review-integrated-fact','shared blocker consolidated after independent work')
 ck('requiredApproval' not in b and 'requiredApproval' in execute(R,mode='integrate-accepted',projection_pin=pp,snapshot_pin=sp,authority=auth(R,requiresExactPatchApproval=True),findings=[row(20)],output=d/'explicit-policy-block'),'only actual approval policy produces approval request')
 # Same source changes between review and finalization. Other source still integrates.
 from unittest.mock import patch
 real_read=Path.read_bytes; change_src=reports[3]; counts={}
 def source_race(path):
  if path==change_src:
   counts[path]=counts.get(path,0)+1
   if counts[path]>=2:return real_read(path)+b'changed'
  return real_read(path)
 race_rows=[row(20,A),row(21,P)]
 with patch.object(Path,'read_bytes',source_race):
  v=execute(R,mode='integrate-accepted',projection_pin=pp,snapshot_pin=sp,authority=auth(R),findings=race_rows,output=d/'changed-source')
 ck(v['artifactReturned'] and v['reviewInputReuse']['invalidatedSources']==1 and v['findings']['F20']['status']=='blocked' and set(v['ownerReadback'])=={P},'changed source invalidates dependent observations only')
 # Changed material owner identity cannot inherit prior semantic coverage.
 au=auth(R);au['owners'][A]['reviewedSha256']='0'*64
 v=execute(R,mode='integrate-accepted',projection_pin=pp,snapshot_pin=sp,authority=au,findings=[row(20,A),row(21,P)],output=d/'stale-review')
 ck(v['findings']['F20']['status']=='blocked' and set(v['ownerReadback'])=={P},'same-session bytes cannot waive semantic identity check')
 # No review/prepare/actual integration has a fictional promotion state.
 ck('promotion' not in json.dumps(b),'no invented promotion state')
print('PASS',n,'execution-level checks; actual isolated owner updates and readback; no independent agent claim')
