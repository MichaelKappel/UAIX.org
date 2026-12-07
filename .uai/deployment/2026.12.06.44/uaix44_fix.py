from pathlib import Path
import json,hashlib,base64,re,gzip
R=Path('/mnt/data/uaix-roster-types-release')
p=R/'assets/js/memory-wizard/renderer.js';s=p.read_text().replace('const roles = (catalog["role-guidance-seeds"] || {}).roles || {};','const roles = Object.assign(Object.create(null), (catalog["role-guidance-seeds"] || {}).roles || {});').replace('const mapping = (catalog["role-options"] || {}).projectRoleIds || {};','const mapping = Object.assign(Object.create(null), (catalog["role-options"] || {}).projectRoleIds || {});').replace('const replace = !!template && (!responsibilityInput.value.trim() || responsibilityInput.value === oldTemplate);','const replace = (!responsibilityInput.value.trim() && !!template) || (!!oldTemplate && responsibilityInput.value === oldTemplate);');p.write_text(s)
p=R/'assets/js/ai-memory-wizard.js';s=p.read_text()
for name in ['model','renderer']:
 b=(R/f'assets/js/memory-wizard/{name}.js').read_bytes();sri='sha384-'+base64.b64encode(hashlib.sha384(b).digest()).decode();url='/assets/js/memory-wizard/'+name+'.js?v='+hashlib.sha256(b).hexdigest()[:16];s,n=re.subn(r'"integrity": "sha384-[^\"]+",\s*"url": "/assets/js/memory-wizard/'+name+r'\.js\?v=[^\"]+"','"integrity": "'+sri+'",\n    "url": "'+url+'"',s);assert n==1
p.write_text(s)
for name in ['assets/asset-manifest.json','assets/js/ai-memory-wizard-modules.json']:
 p=R/name;x=json.loads(p.read_text())
 def update(a):
  if isinstance(a,dict):
   u=a.get('public_url');q=R/u.lstrip('/') if isinstance(u,str) else None
   if q and q.is_file() and 'sha256' in a:
    b=q.read_bytes();a['sha256']=hashlib.sha256(b).hexdigest()
    if 'bytes' in a:a['bytes']=len(b)
    if 'gzip_bytes' in a:a['gzip_bytes']=len(gzip.compress(b,mtime=0))
   for v in a.values():update(v)
  elif isinstance(a,list):
   for v in a:update(v)
 update(x)
 if 'modules' in x:
  for m in x['modules']:
   q=R/m['asset'].lstrip('/');b=q.read_bytes();m['bytes']=len(b);m['gzip_bytes']=len(gzip.compress(b,mtime=0));m['sha256']=hashlib.sha256(b).hexdigest()
  x['deployment_patch']='2026.12.06.44';x['function_hash_scope']='upstream generator snapshot; module-level hashes reflect deployed bytes';x['actual']['loader_raw_bytes']=(R/'assets/js/ai-memory-wizard.js').stat().st_size;x['actual']['physical_module_raw_bytes']=sum(m['bytes'] for m in x['modules']);x['actual']['largest_module_raw_bytes']=max(m['bytes'] for m in x['modules'])
 p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
