from pathlib import Path
import json,hashlib,zipfile,shutil
D=Path('/mnt/data');R=D/'uaix-additive-agent-types-release';B='2026.12.06.38';V='2026.12.06.39';P=R/'.uai/deployment'/V
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def j(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
for n in ['uaix-release.json','visitor-ai-digest.json','llms.txt','llms-full.txt']:
 p=R/n;p.write_text(p.read_text().replace(B,V))
for n in ['llms.txt','llms-full.txt']:
 p=R/n;p.write_text(p.read_text()+'\nAdd Agent Type extends one existing agent by one approved type at a time, preserving its other types. Each individual work prompt selects the one active type for its assignment; no setup-time activation or permission union. See https://uaix.org/assets/agent-setup-guidance/add-agent-type.txt.\n')
p=R/'assets/asset-manifest.json';x=json.loads(p.read_text());changed=0
for e in x['entries']:
 for o in e.get('outputs',[]):
  if o.get('public_url')=='/assets/project-types/role-work.js':
   q=R/'assets/project-types/role-work.js';o['bytes']=q.stat().st_size;o['sha256']=sha(q);o['transformation']='reviewed additive type lifecycle update';changed+=1
if changed:j(p,x)
# update expected release metadata digest after final version correction
p=P/'public-entry-expected.json';e=json.loads(p.read_text());
for n in e['static']:
 q=R/n.lstrip('/');e['static'][n]={'bytes':q.stat().st_size,'sha256':sha(q)}
j(p,e)
