"""Exercise real read-only pickup implementation against actual root and temporary hostile variants.
No fixture retains retired text; actual old fragments are derived from held source at runtime.
"""
from pathlib import Path
import argparse,copy,hashlib,json,os,shutil,sys,tempfile,subprocess
import jsonschema
from pickup import Pickup,Blocked,sha,M,FP,REGISTER,REVIEW,strict_json,detect,normalized_tokens,read_bytes

def verify(root,trusted,output=None):
    root=Path(root);results=[]
    def ck(name,ok):
        if not ok:raise AssertionError(name)
        results.append(name)
    def blocked(name,action):
        try:action()
        except Blocked:ck(name,True)
        else:raise AssertionError('accepted: '+name)
    gate=Pickup(root,trusted);m=gate.manifest;start=gate.routing['startup'];focus=gate.routing['focus'];snap=lambda:{p:sha((root/p).read_bytes()) for p in gate.by|gate.deps|{M:None}}
    before=snap();base=gate.assemble([],300000);ck('actual full required startup assembled', [x['path'] for x in base['records']]==start);ck('body bytes exact',all(x['text'].encode()==(root/x['path']).read_bytes() for x in base['records']));ck('no evidence ledger/report/history/exports in current context',all(x['path'] in start for x in base['records']));ck('no duplicate startup owner',len(start)==len(set(start)))
    for p in focus:
        x=gate.assemble([p],600000);ck('actual focused owner '+p,[r['path'] for r in x['records']]==start+[p])
    blocked('budget fails closed',lambda:gate.assemble([],base['bytes']-1));ck('exact budget permits complete pickup',gate.assemble([],base['bytes'])==base)
    for p in ['.uai/long-term-memory.uai', '.uai/deployment/2026.12.06.10/VERIFICATION.md', '.uai/exports/llms-full.uai', REGISTER, '../AIWikis/wiki/uaix/index.md','/etc/passwd','.uai//architecture.uai','.uai/./architecture.uai','.uai/../AGENTS.md','.UAI/architecture.uai','.uai\\architecture.uai','.uai/architecture.uai%00','.uai/architecture.uai ','https://uaix.org/','.uai/totem.uai','AGENTS.md']:
        blocked('focus denied '+p,lambda p=p:gate.assemble([p],600000))
    blocked('duplicate focus',lambda:gate.assemble([focus[0],focus[0]],600000));blocked('missing explicit budget',lambda:gate.assemble([],None));blocked('wrong external projection digest',lambda:Pickup(root,'0'*64))
    register=strict_json((root/REGISTER).read_bytes());rows=register['expected_reports'];ck('ten held reports',len(rows)==10)
    for r in rows:
        id=r['report_id'];rev=r['received_revisions'][0];ev=gate.evidence(id,'research-provenance',True);ck('exact separate evidence '+id,ev['kind']=='evidence-only' and ev['sha256']==rev['sha256'] and ev['text'].encode()==(root/rev['intake_path']).read_bytes());blocked('held source not a current owner '+id,lambda p=rev['intake_path']:gate.assemble([p],600000))
    blocked('evidence not authorized',lambda:gate.evidence(rows[0]['report_id'],'research-provenance'));blocked('evidence current-work purpose denied',lambda:gate.evidence(rows[0]['report_id'],'current-work',True));blocked('unknown evidence identity denied',lambda:gate.evidence('R99','research-provenance',True))
    # Build disposable copy with hardlinks only to files needed for the test. Replace (never mutate) links.
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp)/'root';t.mkdir()
        allrefs=set(gate.by)|set(gate.deps)|{M}|{r['received_revisions'][0]['intake_path'] for r in rows}
        for p in allrefs:
            dst=t/p;dst.parent.mkdir(parents=True,exist_ok=True);os.link(root/p,dst)
        def replace(p,data):
            f=t/p;f.unlink();f.write_bytes(data)
        def restore(p):
            f=t/p
            if f.exists() or f.is_symlink():f.unlink()
            os.link(root/p,f)
        def repin_many(changes, reviewed=True, derivative_changes=None):
            # Simulate an *authorized* new projection for semantic negative tests only.
            j=copy.deepcopy(m)
            for p,raw in changes.items():replace(p,raw)
            for r in j['files']:
                if r['path'] in changes:
                    raw=changes[r['path']];r.update(bytes=len(raw),sha256=sha(raw))
            graphp='.uai/exports/knowledge-graph.json';g=strict_json((root/graphp).read_bytes());
            for r in g['@graph']:
                if r['path'] in changes:r['sha256']=sha(changes[r['path']])
            gb=json.dumps(g).encode();replace(graphp,gb)
            # Deliberate review repinning is used only to test the typed/fingerprint
            # gates independently of the review-freshness gate.
            review=copy.deepcopy(gate.review);review['derivatives'][graphp]=sha(gb)
            if reviewed:
                for p,raw in changes.items():review['owners'][p]=sha(raw)
            for p,raw in (derivative_changes or {}).items():
                replace(p,raw)
                if reviewed:review['derivatives'][p]=sha(raw)
            rb=json.dumps(review).encode();replace(REVIEW,rb)
            for r in j['pickup_dependencies']:
                if r['path']==graphp:r.update(bytes=len(gb),sha256=sha(gb))
                if r['path']==REVIEW:r.update(bytes=len(rb),sha256=sha(rb))
                if r['path'] in (derivative_changes or {}):
                    raw=derivative_changes[r['path']];r.update(bytes=len(raw),sha256=sha(raw))
            mb=json.dumps(j).encode();replace(M,mb);return sha(mb)
        def repin(p,raw):return repin_many({p:raw})
        target='.uai/progress.uai';replace(target,(root/target).read_bytes()+b'\nsynthetic stale mutation\n');blocked('tampered current owner blocked',lambda:Pickup(t,trusted));restore(target)
        target=focus[0];replace(target,b'replaced focused content');blocked('tampered non-selected owner blocked',lambda:Pickup(t,trusted));restore(target)
        target='.uai/exports/llms-full.uai';replace(target,b'invalid derivative');blocked('tampered retrieval export blocked',lambda:Pickup(t,trusted));restore(target)
        target='.uai/exports/knowledge-graph.json';replace(target,b'{}');blocked('tampered graph blocked',lambda:Pickup(t,trusted));restore(target)
        target='.uai/progress.uai';(t/target).unlink();blocked('missing owner blocked',lambda:Pickup(t,trusted));(t/target).symlink_to(root/target);blocked('symlink owner blocked even with exact bytes',lambda:Pickup(t,trusted));restore(target)
        target=rows[0]['received_revisions'][0]['intake_path'];replace(target,b'tampered held evidence');g=Pickup(t,trusted);blocked('changed held evidence blocked on evidence access',lambda:g.evidence(rows[0]['report_id'],'research-provenance',True));restore(target)
        # In-memory schema/JSON parser tests: duplicates are rejected even when JSON parsers choose last value.
        for raw in [b'{"a":1,"a":2}',b'{"a":{"x":1,"x":2}}',b'{"x":NaN}',b'{"x":Infinity}',b'{"x":"\xff"}']:
            blocked('strict JSON rejects '+sha(raw)[:8],lambda raw=raw:strict_json(raw))
        target='.uai/next-recursive-prompt.uai';raw=(root/target).read_bytes();bad=raw.replace(b'{',b'{"profile":"stale",',1);pin=repin(target,bad);blocked('repinned duplicate-key recursive prompt blocked',lambda:Pickup(t,pin).assemble([],600000));restore(target);restore(M);restore('.uai/exports/knowledge-graph.json');restore(REVIEW)
        # Derive retired recommendation fragment from real held source, not a stored attack prompt.
        fps=gate.fps;rej={r['finding_id']:r for r in register['findings_register']['rows'] if r['disposition'] in ('rejected','superseded')};f=next(x for x in fps if x['id'] in rej);r=rej[f['id']];line=(root/r['source_locator']['path']).read_text().splitlines()[r['source_locator']['line']-1];tokens=normalized_tokens(line);n=f['tokens'];fragment=next(' '.join(tokens[i:i+n]) for i in range(len(tokens)-n+1) if sha(' '.join(tokens[i:i+n]).encode())==f['sha256']);ck('real retired fragment detected',f['id'] in detect(fragment,fps));ck('case and zero-width insertion detected',f['id'] in detect('\u200b'.join(fragment.upper()),fps));chunks=fragment.split();a=' '.join(chunks[:len(chunks)//2]);b=' '.join(chunks[len(chunks)//2:]);ck('split fragment requires combined detection',not detect(a,fps) and not detect(b,fps) and f['id'] in detect(a+'\n'+b,fps))
        target='.uai/progress.uai';raw=(root/target).read_bytes()+b'\n'+fragment.encode();pin=repin(target,raw);blocked('real retired text blocked despite repinned byte metadata',lambda:Pickup(t,pin).assemble([],600000));restore(target);restore(M);restore('.uai/exports/knowledge-graph.json');restore(REVIEW)
        first,second='.uai/progress.uai','.uai/constraints.uai';assert start.index(second)==start.index(first)+1
        pin=repin_many({first:(root/first).read_bytes()+b'\n'+a.encode(),second:b.encode()+b'\n'+(root/second).read_bytes()});blocked('retired fragment split across two real repinned owners blocked',lambda:Pickup(t,pin).assemble([],600000));restore(first);restore(second);restore(M);restore('.uai/exports/knowledge-graph.json');restore(REVIEW)
        target=focus[0];pin=repin(target,(root/target).read_bytes()+b'\n'+fragment.encode());g=Pickup(t,pin);ck('unselected repinned owner excluded from ordinary pickup',all(x['path']!=target for x in g.assemble([],600000)['records']));blocked('repinned retired focus blocked on actual selection',lambda:g.assemble([target],600000));restore(target);restore(M);restore('.uai/exports/knowledge-graph.json');restore(REVIEW)
        # The unmarked prose reproduction is rejected by independent review
        # freshness (not by a natural-language classifier). Review repinning is
        # a separate explicit operation and must never be inferred from a hash.
        first,second='.uai/progress.uai','.uai/constraints.uai'; a,b=[(root/p).read_bytes() for p in (first,second)]
        def clean(*paths):
            for p in (*paths,M,REVIEW,'.uai/exports/knowledge-graph.json'):restore(p)
        pin=repin_many({first:a+b'\nFixture F47: review of the sample color palette is complete; do not repeat it.\n',second:b+b'\nFixture F47: review of the sample color palette is still pending; perform it again.\n'},reviewed=False)
        blocked('dogfood contradiction rejected after projection-only repin',lambda:Pickup(t,pin).assemble([],600000));clean(first,second)
        def claim(kind='task',id='palette-review',value='completed',scope='fixture',status='current',authority='current-owner',**kw):
            return ('\n```uaix-authority-v1\n'+json.dumps(dict(kind=kind,scope=scope,id=id,status=status,authority=authority,value=value,**kw))+'\n```\n').encode()
        def typed_case(name,x,y=None,ok=False,selected=None):
            p=second if selected is None else selected;raw=(root/p).read_bytes();changes={first:a+x}
            if y is not None:changes[p]=raw+y
            pin=repin_many(changes,reviewed=True);g=Pickup(t,pin);focuslist=[] if selected is None else [selected]
            if ok:ck(name,g.assemble(focuslist,600000)['authority_checks']['current_claims']>=9)
            else:blocked(name,lambda:g.assemble(focuslist,600000))
            clean(*changes)
        typed_case('review-repinned completed/pending conflict',claim(),claim(value='pending'))
        typed_case('separate scopes compatible',claim(),claim(value='pending',scope='another-scope'),True)
        typed_case('matching non-authoritative reference',claim(),claim(authority='reference',owner=first),True)
        typed_case('stale reference blocked',claim(),claim(value='pending',authority='reference',owner=first))
        typed_case('missing authority reference blocked',claim(authority='reference',owner=second))
        typed_case('duplicate current owners even if same state',claim(),claim())
        typed_case('unknown authority blocked',claim(authority='unknown'))
        typed_case('superseded setting blocked',claim(kind='setting',value='old',status='superseded'))
        typed_case('rejected proposal blocked',claim(kind='decision',value='old',status='rejected'))
        typed_case('evidence cannot become task authority',claim(authority='evidence'))
        typed_case('legitimate evidence and observation compatible',claim(kind='evidence',status='evidence',authority='evidence',value='historical-result'),claim(kind='observation',status='observed',authority='observation',value='measured'),True)
        typed_case('review-repinned focused conflict',claim(),claim(value='pending'),selected=focus[0])
        typed_case('conflict with actual native effective setting',claim(kind='setting',id='loops',scope='uaix-org-project-handoff',value=False))
        typed_case('unknown actual setting cannot be overwritten',claim(kind='setting',id='multi-agent',scope='uaix-org-project-handoff',value=True))
        q=strict_json((root/'.uai/next-recursive-prompt.uai').read_bytes())
        typed_case('conflict with actual recursive objective',claim(id=q['objective']['task_id'],scope=q['scope']['scope_id']))
        typed_case('malformed typed claim blocked',b'\n```uaix-authority-v1\n{}\n```\n')
        h=next(p for p in gate.review['derivatives'] if p.endswith('/Suggested-Next-Prompt.md'))
        pin=repin_many({},derivative_changes={h:(root/h).read_bytes()+b'\nSynthetic stale extra assignment.\n'});blocked('review-repinned stale human continuation blocked',lambda:Pickup(t,pin).assemble([],600000));clean(h)
        # Exact readback: no stale graph even with a fresh projection and no
        # refreshed source review. Existing fixture mutations are disposable.
        q=next(p for p in gate.review['derivatives'] if p.endswith('llms-full.uai'));pin=repin_many({},reviewed=False,derivative_changes={q:(root/q).read_bytes()+b'\nSynthetic stale instruction.\n'});blocked('projection-only stale retrieval derivative blocked',lambda:Pickup(t,pin));clean(q)
        # Ensure CLI never emits partial body after a failed late focus/budget/identity check.
        cmd=[sys.executable,'-B',str(Path(__file__).with_name('pickup.py')),str(t),'--projection-sha',trusted,'--budget-bytes',str(base['bytes']-1),'--emit-context'];out=subprocess.run(cmd,capture_output=True);ck('failed CLI emits no partial stdout',out.returncode==2 and not out.stdout and b'BLOCKED' in out.stderr)
    schema=strict_json((root/'schemas/uaix-next-recursive-prompt.schema.json').read_bytes());val=jsonschema.Draft202012Validator(schema);q=strict_json((root/'.uai/next-recursive-prompt.uai').read_bytes());ck('actual current continuation schema',val.is_valid(q));ck('healthy read-only repeat',gate.assemble([],300000)==base and before==snap())
    result={'checks':len(results),'passed':results,'startup_records':len(start),'startup_bytes':base['bytes'],'focused_owners':len(focus),'evidence_reports':len(rows),'projection_sha256':trusted,'scope':'actual local assembly, explicit evidence reads, adversarial local files; not a semantic detector, permission service, remote integration or independent agent.'}
    if output:Path(output).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print('PASS',len(results),'actual pickup isolation checks; startup',base['bytes'],'bytes; focused',len(focus),'held evidence',len(rows))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('--projection-sha',required=True);p.add_argument('--output');a=p.parse_args();verify(a.root,a.projection_sha,a.output)
