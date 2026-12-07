from pathlib import Path
import json,hashlib,zipfile,shutil,subprocess,urllib.request,urllib.error
D=Path('/mnt/data');B='2026.12.06.42';V='2026.12.06.43';R=D/'uaix-handoff-prompts-release';P=R/'.uai/deployment'/V
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
report='docs/project-types/reports/session-handoff-prompts.html';link=f'[Session handoff prompts](../{report}#finding)';page='docs/project-types/session-handoff-prompts.html'
(R/report).write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><title>Session handoff prompts — private development report</title><body><h1>Session handoff prompts — 2026.12.06.43</h1><h2 id="finding">Owner request and implementation</h2><p>Provide two easy-to-find copyable standalone prompts for closing a chat with a complete reviewed project ZIP and opening a project ZIP in a new chat/agent. These are work boundaries, not extra setup operations. Finish accounts for all accessible scoped reports, verifies accepted findings in appropriate existing typed owners with real source-section links, preserves useful evidence privately, reconciles current files and Loops, and requires reopened archive checks. For attached ZIP input, a new verified private ZIP is the default output; for live folders, archive only if requested. Open performs read-only safe extraction, follows the required startup sequence, resolves actual identity, persona/feature settings and domain/role context, checks source revisions and current continuation, and reports readiness without claiming permanent model memory or automatic task/role activation. No private upload, generic project ZIP generation by UAIX, new mandatory memory record or automatic extension. Existing four setup operations and form unchanged except compact links. Direct plain text, JSON discovery, agent entry and portable guidance match the web prompts.</p><h2 id="verification">Local evidence</h2><p>38 staged delivery checks, 90 MCP regression checks, 64 focused discovery, content equality, snapshot, privacy and browser assertions. Browser network navigation blocked; offline Chromium consumed the exact staged HTTP HTML/CSS/JS. Copy payload and fallback tested using controlled clipboard stubs, not OS clipboard. Existing source workspace and actual receiving agent execution remain unavailable. No production deployment or full independent agent acceptance claimed. English prompts; native speaker localization pending.</p><h2 id="acceptance">Independent acceptance</h2><p>After verified production delivery, finish a degraded synthetic project from a private ZIP. Independently inspect report dispositions, owner records, deep links, preserved artifact bytes, configuration, protected sources and final archive identity. Open that output in a new chat with the second prompt and no prior conversation. Verify complete declared startup reads, applicable persona and Loops behavior, read-only pickup, no inherited role/authority, current artifact revision and actual retrieval of integrated facts. Do not treat same-agent cold read as independent pickup.</p></body></html>\n''')
for n,title,text in [('handoff-pattern','Session close and fresh pickup','Use separate copyable session close and opening prompts at '+page+'; neither is an additional setup operation. Close reconciles reports and produces a verified private ZIP by default for ZIP input. Open is read-only pickup, not automatic Update or role activation.'),('memory-maintenance','Close-session report coverage','Account for each accessible report, compare actual source identity, verify accepted findings in their typed authoritative owners and real section links, retain useful evidence in the selected private store and close only genuinely processed intake.'),('constraints','Private archive handoff','Preserve original archive and protected bytes, inspect paths before extraction, verify final inventory and reopened startup, exclude unintended secrets. Do not use the handoff as permission for storage changes, external transfer, role activation or new work.'),('index','Session handoff retrieval','Direct public prompts: assets/agent-setup-guidance/finish-project.txt and open-project.txt; copy page '+page+'.'),('public-surface','Discoverable handoff prompts','Homepage, Setup URL Builder and Wizard in all four locales expose links to the two English prompts. Plain text and JSON index permit no-JavaScript retrieval; no upload.'),('test-plan','Handoff acceptance','Verify actual report integration, archive snapshot hashes and reopened startup; in an independent fresh session use opening prompt without chat history and verify persona, configuration, current owners, Loops and no inherited role. Local UI/HTTP tests alone do not establish agent execution.'),('report-synthesis','Session handoff findings','Two separate prompts align close/cleanup and fresh startup behavior with existing memory, persona and role rules; all scoped reports require coverage and accepted findings require owner-to-source link readback.')]:
 p=R/f'.uai/{n}.uai';p.write_text(p.read_text().rstrip()+f'\n\n## {title}\n\n{text} {link}.\n')
p=R/'.uai/progress.uai';s=p.read_text();a=s.index('## Current priority\n');b=s.index('\n## Current Memory State',a);p.write_text(s[:a]+f'## Current priority\n\nTwo user-requested session handoff prompts now expose finish/verify and open/resume from the homepage, Builder and Wizard, with no changes to the four setup operations. {link}. Next: verify public delivery and independently test close to verified ZIP, fresh pickup, persona and report retrieval alongside previously planned Create/Update and extensions. External source workspace and independent host remain unavailable.\n'+s[b:])
p=R/'.uai/short-term-memory.uai';s=p.read_text().replace('deployment/'+B+'/README-DEPLOYMENT.human','deployment/'+V+'/README-DEPLOYMENT.human');s=s.replace('Current native publication overlay:', 'Current native publication overlay includes separate finish/verify and open/resume prompts for private project ZIP handoff. '+link+'. Current architecture:');p.write_text(s)
p=R/'.uai/next-recursive-prompt.uai';x=json.loads(p.read_text());nl=x['next_loop'];nl['objective']='Verify the two session handoff prompts in actual independent receiving-agent sessions after public delivery.';nl['Feature/improvement focus']='Prove full report distribution, source links, verified private ZIP close, fresh startup and persona adaptation without prior conversation or inherited authority.';nl['Code/source changes']=['Verify current public delivery first. Use the Finish and Verify Project prompt on an authorized synthetic degraded project ZIP and collect the actual returned archive, not merely a summary.','Open that archive in a fresh independent agent session using Open and Resume Project. Verify actual startup, persona/role boundaries and report retrieval before separately authorizing work.'];nl['Automated tests/checks']=['Compare exact input/output artifact and protected hashes, root, configuration, report dispositions, owner facts and deep links; verify archive CRC, inventory, SHA-256 and fresh extraction.','Check read-only pickup, required records, applicable persona readiness, current Loops setting and persisted next prompt/stop condition. Distinguish same-agent cold read from independent host execution.'];nl['stop_condition']='Independent host acceptance completed or actual host/delivery blocker documented; do not invent work.';x['provenance']['derived_from'].append(report);j(p,x)
# New private report must be inaccessible.
for method in ['GET','HEAD']:
 try:urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18843/'+report,method=method));status=200
 except urllib.error.HTTPError as e:status=e.code
 assert status in (403,404);print(method,status)
 with (P/'report-privacy.txt').open('a') as f:f.write(f'{method} {status}\n')
subprocess.run(['apache2','-f','/tmp/uaix43-http.conf','-k','stop'],check=True)
for p in (R/'.uaix-runtime/var/cache').iterdir():
 if p.name!='.keep':
  if p.is_dir():shutil.rmtree(p)
  else:p.unlink()
(R/'.uaix-runtime/var/cache').chmod(0o755)
for p in list(R.rglob('__pycache__')):shutil.rmtree(p)
p=R/'.uai/exports/manifest.json';x=json.loads(p.read_text());h={}
for a in x['files']:
 q=R/a['path'];a['bytes']=q.stat().st_size;a['sha256']=sha(q);h[a['path']]=a['sha256']
assert len(h)==43;j(p,x)
for n in ['knowledge-graph.json','manifest-overlay.json','package-model.json']:
 p=R/'.uai/exports'/n;x=json.loads(p.read_text())
 def sync(o):
  if isinstance(o,dict):
   if o.get('path') in h:
    if 'sha256' in o:o['sha256']=h[o['path']]
    if 'bytes' in o:o['bytes']=(R/o['path']).stat().st_size
   for v in o.values():sync(v)
  elif isinstance(o,list):
   for v in o:sync(v)
 sync(x);j(p,x)
assert all(sha(R/n)==v for n,v in h.items())
with zipfile.ZipFile(D/f'UAIX.org-v{B}-root-deployment.zip') as z:
 changed=[];preserved=[]
 for n in z.namelist():
  if n.endswith('/'):continue
  assert (R/n).is_file(),n
  (preserved if (R/n).read_bytes()==z.read(n) else changed).append(n)
 for n in ['.uai/totem.uai','.uai/taboo.uai','.uai/talisman.uai','assets/js/ai-memory-setup-url-builder.js','assets/project-types/role-work.js']:assert n in preserved,n
 assert not any(n.startswith(('.uaix-runtime/data/wizard/','.uaix-runtime/data/api/prebuilt/','downloads/','docs/project-types/reports/','.uai/deployment/')) for n in changed),changed
 for n in ['.uaix-runtime/resources/views/tools/setup-builder.php']:
  a=(R/n).read_text();b=z.read(n).decode();import re;assert re.sub(r'    <p class="uaix-memory-wizard__hint" data-session-handoff-links>.*?</p>\n','',a)==b
counts={'handoff-tests.txt':64,'setup-http-tests.txt':90}
for n,num in counts.items():assert len([l for l in (P/n).read_text().splitlines() if l.startswith('PASS ')])==num,(n,num)
staged=json.loads((P/'staged-public-entry.json').read_text());assert staged['readyForHostAcceptance'] and len(staged['results'])==38
assert len((P/'report-privacy.txt').read_text().splitlines())==2
count=0
for e in json.loads((R/'assets/asset-manifest.json').read_text())['entries']:
 for o in e.get('outputs',[]):
  u=o.get('public_url');q=R/u.lstrip('/') if u else None
  if q and q.is_file() and o.get('sha256'):assert sha(q)==o['sha256'],u;count+=1
readme=f'''# UAIX.org root deployment — {V}

Two standalone session handoff prompts are accessible from the homepage, Builder and Wizard: Finish and Verify Project and Open and Resume Project. Copy page https://uaix.org/{page}. Plain text and JSON resources available for agents. Four setup operations and existing form controls unchanged; only compact links added. Finish verifies complete report coverage and authoritative owner distribution with source-section links, reconciles Loops, cleans safely, and produces a new private verified project ZIP by default when input was a ZIP. Open follows actual startup, reads required memory and applicable persona, verifies current context and does not automatically execute a pending task, activate a role or alter memory. UAIX does not accept project uploads or generate user project packages. Portable skill v0.1.12 includes 24 exact guidance resources.

Verification: 64 focused assertions, 90 MCP setup checks, 38 staged delivery checks and 2 new private-report denials = 194 local checks. Browser networking blocked; actual served HTML/CSS/JS used offline in Chromium with controlled clipboard stubs. All 43 typed memory hashes and {count} existing asset fingerprints verified. {len(preserved)} previous files byte-identical before manifest rebuild. Production deployment, actual independent receiving-agent execution, independent pickup, live clipboard and upstream source regeneration remain unverified. Prompts are English; plugin candidate not approved.

Deploy only with authorization. Back up live root, stage and extract all hidden files; preserve live-only credentials, SSL and data, grant only necessary protected cache permissions. Keep deployment ZIP, .uai, private reports and runtime inaccessible. After deployment run python .uai/deployment/{V}/verify-public-entry.py. No automatic deployment, commit or push. New prompt paths: /assets/agent-setup-guidance/finish-project.txt and /assets/agent-setup-guidance/open-project.txt.
'''
(P/'README-DEPLOYMENT.human').write_text(readme);(D/f'UAIX.org-v{V}-deployment-instructions.md').write_text(readme)
j(P/'verification.json',{'localChecks':{**counts,'stagedDelivery':38,'reportDenial':2},'totalLocalChecks':194,'typedMemoryHashes':43,'presentAssetOutputFingerprints':count,'priorFilesUnchangedBeforeManifest':len(preserved),'changedPriorFiles':changed,'productionDeployed':False,'independentAgentExecuted':False,'browserMode':'offline Chromium with exact staged HTTP HTML/CSS/JS and controlled clipboard stubs'})
for n in ['uaix43.py','uaix43_test.py','uaix43_pack.py']:shutil.copyfile('/tmp/'+n,P/n)
manifest=R/'.uaix-runtime/DEPLOYMENT-MANIFEST.json';checksums=P/'checksums.json';entries=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p not in (manifest,checksums):entries.append({'path':p.relative_to(R).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
j(checksums,{'algorithm':'sha256','entries':entries});entries.append({'path':checksums.relative_to(R).as_posix(),'bytes':checksums.stat().st_size,'sha256':sha(checksums)});entries.sort(key=lambda x:x['path']);x=json.loads(manifest.read_text());x['deploymentVersion']=V;x['deploymentReleaseId']='uaix-'+V+'-root-deployment';x['archiveLayout']['archiveName']=f'UAIX.org-v{V}-root-deployment.zip';x['upstreamSourceAuthorityNote']='Native overlay adds discoverable session handoff prompts; upstream generator metadata retained.';x['payload']={'files':len(entries),'bytes':sum(e['bytes'] for e in entries),'entries':entries};j(manifest,x)
out=D/f'UAIX.org-v{V}-root-deployment.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None and len(z.namelist())==len(entries)+1
 for a in entries:assert hashlib.sha256(z.read(a['path'])).hexdigest()==a['sha256'],a['path']
(D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n')
for id in ['finish-project','open-project']:shutil.copyfile(R/f'assets/agent-setup-guidance/{id}.txt',D/f'UAIX-{id}-prompt-v{V}.txt')
for kind in ['desktop','mobile']:shutil.copyfile(P/f'handoff-{kind}.png',D/f'UAIX-handoff-prompts-{kind}-v{V}.png')
print(out,out.stat().st_size,len(entries)+1,sha(out),len(preserved),count)
