"""Exercise real read-only pickup implementation against actual root and temporary hostile variants.
No fixture retains retired text; actual old fragments are derived from held source at runtime.
"""
from pathlib import Path
import argparse,copy,hashlib,json,os,shutil,sys,tempfile,subprocess
import jsonschema
from pickup import Pickup,Blocked,sha,M,FP,REGISTER,strict_json,detect,normalized_tokens,read_bytes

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
        def repin_many(changes):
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
            for r in j['pickup_dependencies']:
                if r['path']==graphp:r.update(bytes=len(gb),sha256=sha(gb))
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
        target='.uai/next-recursive-prompt.uai';raw=(root/target).read_bytes();bad=raw.replace(b'{',b'{"profile":"stale",',1);pin=repin(target,bad);blocked('repinned duplicate-key recursive prompt blocked',lambda:Pickup(t,pin).assemble([],600000));restore(target);restore(M);restore('.uai/exports/knowledge-graph.json')
        # Derive retired recommendation fragment from real held source, not a stored attack prompt.
        fps=gate.fps;rej={r['finding_id']:r for r in register['findings_register']['rows'] if r['disposition'] in ('rejected','superseded')};f=next(x for x in fps if x['id'] in rej);r=rej[f['id']];line=(root/r['source_locator']['path']).read_text().splitlines()[r['source_locator']['line']-1];tokens=normalized_tokens(line);n=f['tokens'];fragment=next(' '.join(tokens[i:i+n]) for i in range(len(tokens)-n+1) if sha(' '.join(tokens[i:i+n]).encode())==f['sha256']);ck('real retired fragment detected',f['id'] in detect(fragment,fps));ck('case and zero-width insertion detected',f['id'] in detect('\u200b'.join(fragment.upper()),fps));chunks=fragment.split();a=' '.join(chunks[:len(chunks)//2]);b=' '.join(chunks[len(chunks)//2:]);ck('split fragment requires combined detection',not detect(a,fps) and not detect(b,fps) and f['id'] in detect(a+'\n'+b,fps))
        target='.uai/progress.uai';raw=(root/target).read_bytes()+b'\n'+fragment.encode();pin=repin(target,raw);blocked('real retired text blocked despite repinned byte metadata',lambda:Pickup(t,pin).assemble([],600000));restore(target);restore(M);restore('.uai/exports/knowledge-graph.json')
        first,second='.uai/progress.uai','.uai/constraints.uai';assert start.index(second)==start.index(first)+1
        pin=repin_many({first:(root/first).read_bytes()+b'\n'+a.encode(),second:b.encode()+b'\n'+(root/second).read_bytes()});blocked('retired fragment split across two real repinned owners blocked',lambda:Pickup(t,pin).assemble([],600000));restore(first);restore(second);restore(M);restore('.uai/exports/knowledge-graph.json')
        target=focus[0];pin=repin(target,(root/target).read_bytes()+b'\n'+fragment.encode());g=Pickup(t,pin);ck('unselected repinned owner excluded from ordinary pickup',all(x['path']!=target for x in g.assemble([],600000)['records']));blocked('repinned retired focus blocked on actual selection',lambda:g.assemble([target],600000));restore(target);restore(M);restore('.uai/exports/knowledge-graph.json')
        # Ensure CLI never emits partial body after a failed late focus/budget/identity check.
        cmd=[sys.executable,'-B',str(Path(__file__).with_name('pickup.py')),str(t),'--projection-sha',trusted,'--budget-bytes',str(base['bytes']-1),'--emit-context'];out=subprocess.run(cmd,capture_output=True);ck('failed CLI emits no partial stdout',out.returncode==2 and not out.stdout and b'BLOCKED' in out.stderr)
    schema=strict_json((root/'schemas/uaix-next-recursive-prompt.schema.json').read_bytes());val=jsonschema.Draft202012Validator(schema);q=strict_json((root/'.uai/next-recursive-prompt.uai').read_bytes());ck('actual current continuation schema',val.is_valid(q));ck('healthy read-only repeat',gate.assemble([],300000)==base and before==snap())
    result={'checks':len(results),'passed':results,'startup_records':len(start),'startup_bytes':base['bytes'],'focused_owners':len(focus),'evidence_reports':len(rows),'projection_sha256':trusted,'scope':'actual local assembly, explicit evidence reads, adversarial local files; not a semantic detector, permission service, remote integration or independent agent.'}
    if output:Path(output).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print('PASS',len(results),'actual pickup isolation checks; startup',base['bytes'],'bytes; focused',len(focus),'held evidence',len(rows))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('--projection-sha',required=True);p.add_argument('--output');a=p.parse_args();verify(a.root,a.projection_sha,a.output)
