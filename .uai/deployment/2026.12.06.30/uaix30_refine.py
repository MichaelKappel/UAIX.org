from pathlib import Path
import json,re,hashlib
R=Path('/mnt/data/uaix-autonomous-setup-release');V='2026.12.06.30'; P=R/'.uai/deployment'/V
U='https://uaix.org'; folder=R/'assets/agent-setup-guidance';folder.mkdir(exist_ok=True)
p=R/'agent-setup.txt';s=p.read_text();
# Extract the detailed source-derived sections, keeping the direct entry small and actionable.
a=s.index('4. PUBLIC PROJECT CATALOG');b=s.index('5. RESOLVE THE EXACT SETUP URL');project=s[a:b];ids=[l[2:].split(':',1)[0] for l in project.splitlines() if l.startswith('- ')]
s=s[:a]+ '4. PUBLIC PROJECT TYPES\nUse the public catalog at '+U+'/assets/project-types/project-types.json for the selected type’s expected artifacts and checks. Exact recognized IDs in canonical order: '+', '.join(ids)+'.\nFor a book, inspect actual manuscripts, outline, library catalog, volumes, chapters, canon, terminology, continuity, editions, rights, evidence and publication QA as applicable. For software, inspect real source, runtime, tests and deployment only where present. For all other types, load just their applicable artifact and verification guidance from the same catalog.\n\n'+s[b:]
a=s.index('Per-file authoring guidance');b=s.index('7. SELECTED LONG-TERM MEMORY AND FEATURES');files=s[a:b];(folder/'files.txt').write_text('UAIX agent-authored file guidance — apply current agent-setup.txt policy first.\n\n'+files)
s=s[:a]+'For detailed per-file Create/Update instructions, read '+U+'/assets/agent-setup-guidance/files.txt. Use selected-profile required-file rules, actual project evidence, one root, and preserve existing files.\n\n'+s[b:]
a=s.index('7. SELECTED LONG-TERM MEMORY AND FEATURES');b=s.index('8. COMPLETION AND HANDOFF');details=s[a:b];# sections start with ID followed by colon; no inline descriptions start at column zero
parts=re.split(r'(?m)^([a-z][a-z0-9-]*):\n', details)
keys=[]
for key,val in zip(parts[1::2],parts[2::2]):
 assert re.fullmatch('[a-z0-9-]+',key); (folder/(key+'.txt')).write_text('UAIX selected setup guidance: '+key+'\nApply current agent-setup.txt decision policy first. Use only when actually selected or required to preserve existing reviewed configuration. Agent authors actual files locally. No default archive, no generated UAIX user package.\n\n'+val.strip()+'\n'); keys.append(key)
s=s[:a]+'7. SELECTED LONG-TERM MEMORY AND FEATURES — retrieve only the selected choices\n'+ '\n'.join('- '+key+': '+U+'/assets/agent-setup-guidance/'+key+'.txt' for key in keys)+'\nFor Loops disabled use the disabled instruction in loops.txt. For Advanced Persona, load its selected guidance and the canonical Advanced Persona contract in the Wizard client; do not populate unsupported persona facts. Preserve existing review state and source bytes.\n\n'+s[b:]
# Make inline examples syntax literal, note no secrets in URL or metadata.
s=s.replace('exact public IDs below','exact public IDs in section 4').replace('secondary IDs follow the catalog order above','secondary IDs follow the catalog order in section 4')
p.write_text(s)
c=R/'memory-setup-contract.json';x=json.loads(c.read_text());x['agentEntry']['fileGuidanceUrl']=U+'/assets/agent-setup-guidance/files.txt';x['agentEntry']['selectedGuidanceUrls']={k:U+'/assets/agent-setup-guidance/'+k+'.txt' for k in keys};x['agentEntry']['instructionSha256']=hashlib.sha256(p.read_bytes()).hexdigest();c.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
# Add a digest for actual text, and link the existing public page's lede above the navigation/form where possible.
print('entry chars',len(s),'selected files',len(keys),'file guidance chars',len(files)); print([(k,(folder/(k+'.txt')).stat().st_size) for k in keys])
