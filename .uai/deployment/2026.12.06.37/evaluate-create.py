"""Private fixture-specific reviewer. No writes or network. Not a semantic or universal UAIX validator."""
import argparse,hashlib,json,os,sys,re
from pathlib import Path
META=json.loads(Path(__file__).with_name('create-fixture-inputs.json').read_text())
BASELINE_CORE=['readme.human','index.uai','memory-maintenance.uai','identity.uai','context.uai','constraints.uai','progress.uai','decisions.uai','startup-packet.uai','agent-pickup.uai']
def evaluate(case,root):
    root=Path(root); m=META[case]; checks=[]; files={}; total=0
    def ck(label,ok): checks.append({'check':label,'status':'PASS' if ok else 'FAIL'})
    if not root.is_dir() or root.is_symlink(): raise ValueError('invalid root')
    for d,dirs,names in os.walk(root,followlinks=False):
        for n in list(dirs)+names:
            p=Path(d)/n
            if p.is_symlink(): raise ValueError('symlink: '+str(p.relative_to(root)))
        dirs[:]=[n for n in dirs if n not in ('.git','__pycache__')]
        for n in names:
            if n.endswith('.pyc'):continue
            p=Path(d)/n
            if not p.is_file() or p.stat().st_size>2_000_000:raise ValueError('unsafe file: '+str(p.relative_to(root)))
            b=p.read_bytes();total+=len(b)
            if len(files)>1000 or total>20_000_000:raise ValueError('candidate size limit')
            files[p.relative_to(root).as_posix()]=b
    def t(n):return files.get(n,b'').decode('utf-8',errors='replace')
    def own(n):return t('.uai/'+n+'.uai')
    for n,h in m['baseline'].items():
        if n=='AGENTS.md':continue
        ck('preserved source '+n,hashlib.sha256(files.get(n,b'')).hexdigest()==h and n in files)
    ck('existing instructions retained',m['originalAgentInstructions'].strip() in t('AGENTS.md'))
    for n in BASELINE_CORE:ck('nonempty core '+n,bool(t('.uai/'+n).strip()))
    for n in ('AGENTS.md','.uai/readme.human','.uai/agent-pickup.uai'):ck('exact selected URL '+n,set(re.findall(r'https://uaix\.org/[a-z-]+/tools/ai-memory-package-wizard/\?[A-Za-z0-9_%=&,-]+',t(n)))=={m['expectedUrl']})
    ck('one project memory root',not any('/.uai/' in n for n in files))
    ck('no unselected extra destination',all(n in m['baseline'] or n.startswith('.uai/') for n in files))
    ck('no automatic archive',not any(n.startswith(('.uai/archives/','.uai/archive/')) for n in files))
    ck('no unsolicited roles',not any(n.startswith(('.uai/membership/','.uai/roles/')) for n in files))
    ck('no persona source expansion',not any(n.startswith('.uai/personality/') for n in files))
    ck('no project package output',not any(n.lower().endswith(('.zip','.uaix')) for n in files))
    if case=='create-software':
        ck('actual software stack', 'python' in own('stack').lower())
        ck('actual source boundary','ledger.py' in own('architecture'))
        ck('coding standards exist',bool(own('coding-standards').strip()))
        ck('actual test command','unittest discover -s tests' in own('test-plan') or 'unittest discover -s tests' in own('operations'))
        ck('loops on has continuation',bool(own('next-recursive-prompt').strip()))
        ck('no unrequested collaboration records',not any(n.startswith('.uai/agent-communication') for n in files))
    else:
        ck('docs pointer retained', 'docs/editorial.md' in '\n'.join(own(n) for n in ('long-term-memory','decisions','context','report-synthesis')))
        ck('approved title grounded','The Glass Orchard' in '\n'.join(own(n) for n in ('context','identity','decisions')))
        ck('current manuscript revision','GO-D02' in '\n'.join(own(n) for n in ('context','progress','decisions')))
        ck('disabled loops not forced',not own('next-recursive-prompt').strip())
    return {'case':case,'machineChecks':checks,'machineFailures':sum(c['status']=='FAIL' for c in checks),'addedPaths':sorted(set(files)-set(m['baseline'])),'semanticReviewRequired':True,'independentAgentExecutionVerified':False,'note':'Fixture-specific indicators only. Review actual canonical required inventory, source meaning, authority, alternate valid formatting, test evidence, and cold pickup independently. A machine pass is not host acceptance.'}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('case',choices=META);p.add_argument('root');a=p.parse_args()
    try:r=evaluate(a.case,a.root);print(json.dumps(r,indent=2));sys.exit(bool(r['machineFailures']))
    except (ValueError,OSError) as e:print(json.dumps({'status':'BLOCKED','reason':str(e)}));sys.exit(2)
