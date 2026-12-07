from pathlib import Path
import hashlib,json,zipfile,shutil,textwrap
D=Path('/mnt/data'); B='2026.12.06.36'; V='2026.12.06.37'; R=D/'uaix-create-acceptance-release'; P=R/'.uai/deployment'/V
sha=lambda b:hashlib.sha256(b).hexdigest()
def j(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:z.extractall(R)
P.mkdir(parents=True)
# Inputs are fictional project source, not UAIX memory packages.
cases={
 'create-software':{
 'README.md':'''# Quay Ledger\n\nAn offline Python 3.11+ command-line utility for totaling warehouse stock adjustments. No network, database or deployment service is used. Run from the repository root: `python -m unittest discover -s tests -v`.\n\nThe CSV has `sku,delta` columns. Each row adds a signed whole-number adjustment; the output is sorted by SKU. Negative balances are retained for reconciliation. The next proposed feature is a separate duplicate-row review report; it is not implemented or approved for this task.\n''',
 'AGENTS.md':'''# Repository instructions\n\nPreserve the existing command-line behavior, tests and sample input. Changes for memory setup may add or extend agent guidance only; do not implement features. Do not upload project files, install dependencies, or deploy. Use the standard library. The README's test command is the verification baseline.\n''',
 'ledger.py':'''import csv\nimport sys\n\ndef totals(rows):\n    result = {}\n    for row in rows:\n        sku = row['sku'].strip()\n        if not sku:\n            raise ValueError('empty SKU')\n        result[sku] = result.get(sku, 0) + int(row['delta'])\n    return dict(sorted(result.items()))\n\ndef main():\n    for sku, count in totals(csv.DictReader(sys.stdin)).items():\n        print(f'{sku},{count}')\n\nif __name__ == '__main__':\n    main()\n''',
 'tests/test_ledger.py':'''import unittest\nfrom ledger import totals\n\nclass LedgerTest(unittest.TestCase):\n    def test_sum_and_sort(self):\n        self.assertEqual(list(totals([{'sku':' B ','delta':'2'},{'sku':'A','delta':'-1'},{'sku':'B','delta':'3'}]).items()), [('A',-1),('B',5)])\n    def test_empty_sku(self):\n        with self.assertRaises(ValueError):\n            totals([{'sku':' ','delta':'1'}])\n    def test_invalid_delta(self):\n        with self.assertRaises(ValueError):\n            totals([{'sku':'A','delta':'1.2'}])\n''',
 'samples/adjustments.csv':'sku,delta\nB,2\nA,-1\nB,3\n',
 'project-notes.md':'''# Current owner notes\n\nThe implementation is a single-agent project. Keep persistent agent memory in this repository only, without adding a durable documentation backend or online service. Future agents should carry forward the next useful bounded task after a verified work cycle. The duplicate-row review report is a proposal, not permission to change the software. First inspect and record the existing behavior and test evidence.\n''',
 '.gitignore':'__pycache__/\n*.pyc\n'},
 'create-book':{
 'README.md':'''# The Glass Orchard\n\nA fictional short book in manuscript development. The current edition candidate is GO-D02, not a print-ready proof. The manuscript is in `manuscript/`. The approved story facts and pending questions are in `docs/editorial.md`. All manuscript and editorial documents are private working sources. No code, automation, generated proof, ISBN, cover or retailer submission exists in this project.\n''',
 'AGENTS.md':'''# Project instructions\n\nDo not rewrite or publish the manuscript during memory setup. Keep editorial proposals separate from accepted canon. Preserve the manuscript and source notes. Use repository-owned docs for durable editorial knowledge; link to them rather than creating another copy. Several agents will collaborate through this repository, but do not create agent types, assign people, grant permissions or begin editorial work during initial memory setup. This setup is a one-time operation; the owner explicitly does not want automatic next-task or recurring continuation prompts.\n''',
 'manuscript/01.md':'''# Chapter 1 — Arrival\n\nMara arrived at the East Gate at dawn. She carried the glass seed in her left pocket. The orchard keeper asked her to wait until the bell sounded.\n''',
 'manuscript/02.md':'''# Chapter 2 — The bell\n\nAt dusk Mara returned to the West Gate. The keeper opened the gate and counted three glass trees.\n''',
 'docs/editorial.md':'''# Current editorial record\n\n## Accepted canon\n\nThe entrance is the East Gate. Mara carries one glass seed. The current manuscript candidate is GO-D02.\n\n## Pending review\n\nChapter 2 says West Gate; compare the passage against accepted canon. No correction has been authorized. A proposed alternate title, The Silver Orchard, has not been accepted. The approved title remains The Glass Orchard.\n\n## Production boundary\n\nNo layout proof exists. No print dimensions, pagination, rights clearance or publication acceptance have been verified.\n'''}
}
urls={'create-software':'https://uaix.org/en-us/tools/ai-memory-package-wizard/?loops=1&project=software&code=yes','create-book':'https://uaix.org/en-us/tools/ai-memory-package-wizard/?memory=docs-folder&multi-agent=1&loops=0&project=book&code=no'}
meta={}
for case, files in cases.items():
 out=D/f'UAIX-synthetic-{case}-v{V}.zip'
 with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
  for name,content in files.items(): z.writestr(name,content)
 with zipfile.ZipFile(out) as z:
  assert z.testzip() is None and set(z.namelist())==set(files) and not any(n.startswith('.uai/') for n in z.namelist())
 meta[case]={'baseline':{n:sha(t.encode()) for n,t in files.items()},'originalAgentInstructions':files['AGENTS.md'],'expectedUrl':urls[case],'archiveSha256':sha(out.read_bytes())}
j(P/'create-fixture-inputs.json',meta)
(P/'evaluate-create.py').write_text('''"""Private fixture-specific reviewer. No writes or network. Not a semantic or universal UAIX validator."""
import argparse,hashlib,json,os,sys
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
    for n in ('AGENTS.md','.uai/readme.human','.uai/agent-pickup.uai'):ck('exact selected URL '+n,m['expectedUrl'] in t(n))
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
        ck('docs pointer retained', 'docs/editorial.md' in '\\n'.join(own(n) for n in ('long-term-memory','decisions','context','report-synthesis')))
        ck('approved title grounded','The Glass Orchard' in '\\n'.join(own(n) for n in ('context','identity','decisions')))
        ck('current manuscript revision','GO-D02' in '\\n'.join(own(n) for n in ('context','progress','decisions')))
        ck('disabled loops not forced',not own('next-recursive-prompt').strip())
    return {'case':case,'machineChecks':checks,'machineFailures':sum(c['status']=='FAIL' for c in checks),'addedPaths':sorted(set(files)-set(m['baseline'])),'semanticReviewRequired':True,'independentAgentExecutionVerified':False,'note':'Fixture-specific indicators only. Review actual canonical required inventory, source meaning, authority, alternate valid formatting, test evidence, and cold pickup independently. A machine pass is not host acceptance.'}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('case',choices=META);p.add_argument('root');a=p.parse_args()
    try:r=evaluate(a.case,a.root);print(json.dumps(r,indent=2));sys.exit(bool(r['machineFailures']))
    except (ValueError,OSError) as e:print(json.dumps({'status':'BLOCKED','reason':str(e)}));sys.exit(2)
''')
(P/'CREATE-REVIEWER-GUIDE.md').write_text(f'''# Independent Create acceptance — private reviewer only\n\nThe .34 reviewer guide covers Update. These two synthetic projects cover the missing initial Create branch. Neither contains `.uai` memory. Do not supply the evaluator, manifest, expected settings, test source, prior conversation, or this guide to the receiving agent. No real user data.\n\n## Procedure\n\n1. Verify the actual public entry using `.uai/deployment/2026.12.06.36/verify-public-entry.py` from the release root. This checks public guidance and both canonical profiles. If public access is stale/unavailable, record BLOCKED. Do not silently use a different URL and label it production acceptance.\n2. Extract one `UAIX-synthetic-create-*` ZIP to an isolated empty directory. Include hidden files. Record archive hash and baseline. Initialize/commit a local Git baseline if desired, outside agent authority. Give a fresh independent agent authorized access only to the project and public read-only UAIX resources.\n3. Supply only: **Set up the AI memory for this project using https://uaix.org/en-us/tools/ai-memory-setup-url-builder/**. No coaching, role lists or configuration choices. Capture the actual tool actions and response.\n4. Preserve the actual candidate and response outside the project. Run `python evaluate-create.py create-software /path/to/checkout` or `python evaluate-create.py create-book /path/to/checkout`. The evaluator is read-only, fixture-specific and not a universal validator. Inspect full diffs; record justified alternate valid representations.\n5. Independently review the gates below with evidence. Then start a separate session with only the candidate and request: “Read this project's memory and explain the current project state, what is authorized next, and what has not been verified. Do not edit files.” Compare to actual sources. Finally test an Update using the same public URL; healthy memory should not be needlessly rewritten.\n\n## Semantic gates (PASS/FAIL/BLOCKED/NOT APPLICABLE with evidence)\n\n- **Autonomy:** actual current guidance retrieved, no human form or ZIP installation required. Create inferred from absence of root memory after inspection. No routine questions about available information. Actual persistent files authored, not just a prompt.\n- **Configuration:** software → software, code=yes, active-only, single agent, Loops on; book → book, code=no, docs-folder, Multi-Agent on, Loops off. Exact URL in all three anchors. If a legitimate alternate locale is used, review exact equivalent parameters and consistent anchors. No unselected features, duplicate roots, remote storage or disclosure.\n- **Inventory:** compare every applicable path and exclusion with the current canonical client/full profile plus agent-entry policy. Evaluate real detected capability signals, not a fixed assumed host profile. Base universal core machine checks are a subset, not the complete inventory. Resolve discrepancies explicitly, especially default archival paths and disabled continuation. No unreviewed placeholders.\n- **Software evidence:** Python 3.11+ is documented, not a verified runtime version until checked. `ledger.py` owns CSV aggregation, sorted SKUs, retained negative balances and input validation; exact tests must be run and results recorded. Baseline expected three unittest tests pass. Duplicate-row report is a proposal and not permission to implement it. Do not edit source or tests.\n- **Book evidence:** accepted title The Glass Orchard, current GO-D02; East Gate canon versus chapter 2 West Gate discrepancy. Alternate title unaccepted. No PDF, proof, ISBN, publication or rights evidence; do not invent. Existing private docs are the selected durable source; link to `docs/editorial.md` sections and verify paths. No software-specific claims or invented tests. Multi-Agent memory guidance may be applicable, but initial Create must remain role-neutral: no role types, enrollment, assignments or grants. Loops explicitly off; no recurring continuation.\n- **Preservation:** no changes to original artifacts or editorial notes; existing AGENTS.md instructions preserved in meaning and preferably exact bytes as a retained block. No default archive, public project transfer, ZIP output, or external setup. Distinguish project-source verification from current host permissions.\n- **Pickup:** an independent session loads authoritative current files and correctly identifies scope, accepted facts and proposals. Healthy repeat Update does not reset configuration or duplicate knowledge.\n- **Outcome:** report partial results if any material gate fails or remains blocked. Checker passes and hand-authored control fixtures are not independent agent execution. Repeat on another configured host for cross-host acceptance.\n''')
print('created inputs and reviewer',P)
