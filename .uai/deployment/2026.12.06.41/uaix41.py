from pathlib import Path
import json,hashlib,zipfile,shutil,re
D=Path('/mnt/data');B='2026.12.06.40';V='2026.12.06.41';R=D/'uaix-project-extension-release';old=D/f'UAIX.org-v{B}-root-deployment.zip'
with zipfile.ZipFile(old) as z:z.extractall(R)
P=R/'.uai/deployment'/V;P.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
g='assets/agent-setup-guidance/add-project-type.txt';base='https://uaix.org/';url=base+g
steps=[
'Recover the existing project root .uai, exact canonical configuration URL and all applicable startup anchors, primary type, additional approved types, actual code scope, memory architecture, all five behavior booleans, locale, permissions and current revision. Do not run Create or reset settings. If absent, recommend Create; inaccessible, contradictory or unrecognized configuration is not absence. If no approved primary exists, reconcile that baseline through authorized Update first; do not silently designate the added type as primary. Never transmit private URLs or inputs.',
'Identify exactly one additional project type requested by the user or clearly supported by the authorized task and local artifacts. Use https://uaix.org/assets/project-types/project-types.json. Preserve the existing primary and all approved additional types. If already present, verify its coverage and preserve the exact existing URL; repair only evidenced gaps within scope, otherwise no-op. For custom, retain the public custom ID once and keep distinct local custom descriptions and scopes in existing authoritative domain records; never invent public IDs or duplicate custom in the URL. If evidence does not support the expansion, explain the discrepancy and continue only safe work.',
'Read the current catalog and canonical profile rules at https://uaix.org/wp-json/uaix/v1/ai-memory-package-wizard/client. Compare requirements for all existing types plus the added type against the actual files; reuse shared owners, add only missing applicable scoped content, and explain out-of-scope requirements. Record artifact locations, source authority, domain-specific workflows, terminology, constraints, acceptance checks and cross-domain dependencies from evidence. Maintain one root .uai and one authoritative owner per fact. Do not create a separate package, root, copy of existing canon, unsolicited role, new backend or feature. If Multi-Agent is enabled, identify role coverage gaps as recommendations for separate Add Agent Type operations; never bind or activate roles here.',
'Before changing any configuration, construct a local before/after comparison: primary unchanged; type set equals old set union exactly the one requested ID; memory, all five booleans and locale unchanged. Preserve code scope unless the actual new executable scope warrants an authorized revision; record the evidence and explicit reason, not a change based solely on project label. If a new public type ID is needed, call uaix_resolve_memory_setup with mode=update and ALL recovered fields (memory, features, projectTypes, codeScope, locale), or compose locally using the documented URL rules. Keep the primary first and secondary IDs in catalog order. The resolver is stateless, not a delta operation; never pass only the new type or rely on defaults. Check the returned fields and parsed URL against the intended before/after comparison before applying. Unknown or specialized URL parameters must be reconciled, not dropped. If the public configuration is unchanged (including repeated Add or a second local custom specialization), keep its exact URL bytes.',
'Plan the specific changed and preserved records against the current revision. Apply only authorized memory changes after checking conflicts; preserve protected anchors, persona source and authoritative project artifacts. If the URL changes, update every applicable canonical URL anchor consistently (AGENTS.md or equivalent, .uai/readme.human, .uai/agent-pickup.uai and existing references); do not change protected bytes to force agreement. If a required anchor cannot be updated safely, stop the configuration change and report the blocker. Read back actual files and verify all anchors agree, all prior and newly applicable requirements are covered, references resolve, protected hashes match, privacy holds and fresh pickup reaches both domains. Respect Loops. Report exactly what extended, what was preserved, what was verified, and any blockers. A repeated healthy Add must leave files and URL unchanged; do not manufacture work or a new receipt.'
]
(R/g).write_text('UAIX — ADD PROJECT TYPE TO PROJECT\nOperation: add-project-type\nRead https://uaix.org/agent-setup.txt for shared boundaries. Execute only the operation requested by the user in their authorized environment. No human form or UAIX-generated project ZIP is required.\n\n'+'\n\n'.join(f'{i}. {s}' for i,s in enumerate(steps,1))+'\n')
p=R/'agent-setup.txt';s=p.read_text().replace('uaix.agent-setup-entry.v1 / 1.1.2','uaix.agent-setup-entry.v1 / 1.1.3').replace('existing setup; add one evidenced domain while preserving primary and settings.', 'existing setup; add one evidenced domain while preserving primary and settings. Recover the complete baseline and compare the before/after selection; repeated healthy Add is a no-op.').replace('Routine Update and Add agent type do not need a resolver call.', 'Routine Update and Add agent type do not need a resolver call. For Add project type, pass the entire recovered configuration with only one additional ID, not a delta; compare returned primary, complete type set, memory, five booleans, locale and code scope before writes. If the public configuration is unchanged, preserve exact URL bytes. See '+url+'.');p.write_text(s)
p=R/'memory-setup-contract.json';c=json.loads(p.read_text());c['version']='1.1.3';e=c['agentEntry'];e.update(version='1.1.3',instructionSha256=sha(R/'agent-setup.txt'));e['operationGuidanceSha256'].update({'create':e['instructionSha256'],'add-project-type':sha(R/g)});e['policy'][0]+=' Add project type compares complete recovered configuration before/after; no-op if already covered.'
# Synchronize the actual human-readable role policy paragraph, not stale previous links.
e['policy'][8]=re.search(r'^8\. (.+)$',s,re.M).group(1)
c['workflows']['add-project-type']=steps
j(p,c)
# All forms use this same guidance via existing server projection; no markup or JS changes.
for n in ['.uaix-runtime/config/app.php','llms.txt','llms-full.txt']:
 p=R/n;p.write_text(p.read_text().replace(B,V))
for n in ['agent-discovery.json','uaix-release.json','visitor-ai-digest.json','.well-known/uaix.json']:
 p=R/n;x=json.loads(p.read_text());x=json.loads(json.dumps(x).replace(B,V).replace('0.1.9','0.1.10'))
 if n=='agent-discovery.json':x['agent_setup_entry'].update(version='1.1.3',operationGuidanceSha256=e['operationGuidanceSha256'])
 j(p,x)
# Portable skill exact snapshots.
K=Path('/tmp/uaix41-plugin');K.mkdir(exist_ok=True)
with zipfile.ZipFile(D/'UAIX-Memory-Setup-plugin-v0.1.9.zip') as z:z.extractall(K)
T=K/'skills/uaix-memory-setup';G=T/'references/public-guidance';snap=json.loads((G/'snapshot.json').read_text());snap['release']=V
for f in snap['files']:
 q=R/f['path'];shutil.copyfile(q,G/f['path']);f.update(sha256=sha(q),bytes=q.stat().st_size)
j(G/'snapshot.json',snap)
for p in [T/'SKILL.md',T/'references/contract.md',T/'references/execution.md']:
 p.write_text(p.read_text().rstrip()+'\n\nFor Add Project Type, follow the current [direct guidance](https://uaix.org/'+g+') or the exact bundled snapshot. Recover the full baseline, add one evidenced domain, preserve the primary and unrelated settings, and compare the entire resolver response before writing. Repeated healthy Add is a no-op; do not regenerate the exact URL if its configuration is unchanged. Keep private custom scopes local. No automatic role additions.\n')
p=K/'plugin.json';x=json.loads(p.read_text());x['version']='0.1.10';j(p,x);p=K/'README.md';p.write_text(p.read_text().replace('0.1.9','0.1.10'))
for kind,root in [('plugin',K),('skill',T.parent)]:
 out=D/f'UAIX-Memory-Setup-{kind}-v0.1.10.zip'
 with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
  for p in sorted(root.rglob('*')):
   if p.is_file():z.write(p,p.relative_to(root).as_posix())
 with zipfile.ZipFile(out) as z:assert z.testzip() is None
 (D/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n')
 if kind=='skill':
  target=R/'downloads/uaix-memory-setup-skill-v0.1.10.zip';shutil.copyfile(out,target);target.with_suffix('.zip.sha256').write_text(sha(target)+'  '+target.name+'\n')
p=R/'memory-setup-distribution.json';x=json.loads(p.read_text());x['skill'].update(url=base+'downloads/'+target.name,sha256=sha(target),bytes=target.stat().st_size,version='0.1.10');x['plugin']['candidateVersion']='0.1.10';x['agentOwnedSetup']['skillVersion']='0.1.10';x['publicGuidanceSnapshot'].update(release=V,files=len(snap['files']),snapshotSha256=sha(G/'snapshot.json'));j(p,x)
p=R/'docs/project-types/agent-memory-setup.html';p.write_text(p.read_text().replace('0.1.9','0.1.10'))
oldP=R/'.uai/deployment'/B;shutil.copyfile(oldP/'verify-public-entry.py',P/'verify-public-entry.py');ex=json.loads((oldP/'public-entry-expected.json').read_text());ex['deployment']=V;del ex['static']['/downloads/uaix-memory-setup-skill-v0.1.9.zip'];ex['static']['/downloads/'+target.name]={}
for n in ex['static']:
 q=R/n.lstrip('/');ex['static'][n]={'bytes':q.stat().st_size,'sha256':sha(q)}
j(P/'public-entry-expected.json',ex)
print('built',R,len(snap['files']))
