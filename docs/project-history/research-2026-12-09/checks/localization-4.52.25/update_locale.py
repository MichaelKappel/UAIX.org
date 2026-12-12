from pathlib import Path
import json,hashlib,collections,sys
from datetime import datetime,timezone
R=Path(sys.argv[1]); P=R/'.uaix-runtime/content'; Q=P/'runtime'; D=Path(sys.argv[2]); sha=lambda b:hashlib.sha256(b).hexdigest(); compact=lambda j:json.dumps(j,ensure_ascii=False,separators=(',',':')).encode(); cb=lambda j:compact(j)+b'\n'; read=lambda p:json.loads(p.read_text()); write=lambda p,j:p.write_bytes(cb(j)); stamp='2026-12-10T00:00:00Z'
# Use a complete, verified local source projection; no upstream source/materialization claims are changed.
M=read(Q/'manifest.json'); assert M['managed_file_count']==len(M['files']); assert all((Q/p).is_file() and sha((Q/p).read_bytes())==e['sha256'] and (Q/p).stat().st_size==e['bytes'] for p,e in M['files'].items()); assert set(M['files'])=={p.relative_to(Q).as_posix() for p in Q.rglob('*.json') if p!=Q/'manifest.json'}
locales=['en-US','zh-CN','fr-FR','es-ES']; sources={l:read(P/'locales'/f'{l}.json') for l in locales}; oldkeys={l:set(sources[l]['sourceText']) for l in locales};assert all(oldkeys[l]==oldkeys['en-US'] for l in locales)
rows={}
for ln in D.read_text().splitlines():
 if not ln or ln.startswith('#'):continue
 k,*v=ln.split('\t');assert len(v)==3 and k not in rows and all(v); rows[k]=v
# Exact dictionary keys and bounded known corrupt terms in authored translated prose; don't alter identifiers/links.
terms={'zh-CN':{'特工安全带指南':'智能体运行框架指南','研究线束':'研究运行框架','编码剂指南':'编程智能体指南','领养套件':'采用工具包'},'fr-FR':{'r?ponse':'réponse','g?n?ratifs':'génératifs'},'es-ES':{'Optimizaci?n':'Optimización'}}
report={'translation_map_rows':len(rows),'locales':{},'source_terms':terms,'preserved_record_status_sha256':sha((P/'locales/record-status.json').read_bytes())}
for n,l in enumerate(locales):
 s=sources[l]; sp=P/'locales'/f'{l}.json'; ip=Q/'locales'/l/'index.json'; index=read(ip); a=index['payload']; assert sha(compact(a))==index['payload_sha256']; assert a['source']['sha256']==M['source']['locales'][l]['sha256']==sha(sp.read_bytes()); oldpack=Q/a['pack']['file']; pack=read(oldpack); assert pack=={k:v for k,v in s.items() if k!='content'}; assert all(read(Q/e['file'])=={'id':id,'record':s['content'][id]} for id,e in a['records'].items() if 'file' in e)
 changed={}; added=[]; repaired=[]
 for key,values in rows.items():
  d=s['sourceText']; value=(d.get(key,key) if n==0 else values[n-1]); prev=d.get(key)
  if prev!=value:
   changed[key]={'before':prev,'after':value}; d[key]=value
   if prev is None:added.append(key)
 # Only replace unambiguous known corrupted phrases. For HTML preserve markup, code and all attribute bytes.
 import re
 def replace_text(text):
  for old,new in terms.get(l,{}).items():text=text.replace(old,new)
  return text
 def replace_html(text):
  parts=re.split(r'(<[^>]+>)',text); protected=0
  for i,v in enumerate(parts):
   if i%2:
    if re.match(r'<(?:pre|code|script|style)\b',v,re.I):protected+=1
    if re.match(r'</(?:pre|code|script|style)\b',v,re.I):protected=max(0,protected-1)
   elif not protected:parts[i]=replace_text(v)
  return ''.join(parts)
 for k,v in list(s['sourceText'].items()):
  if isinstance(v,str):
   new=replace_html(v) if '<' in v else replace_text(v)
   if new!=v:
    changed[k]={'before':changed.get(k,{}).get('before',v),'after':new};s['sourceText'][k]=new
 for k,v in list(s['homepageMods'].items()):
  if k.endswith('_url') or k=='sample_exchange' or not isinstance(v,str):continue
  s['homepageMods'][k]=replace_text(v)
 for id,rec in s['content'].items():
  prev=dict(rec)
  for field in ('title','excerpt','content'):
   if isinstance(rec.get(field),str):rec[field]=replace_html(rec[field]) if field=='content' else replace_text(rec[field])
  if rec!=prev:
   # ensure only textual fields differ, and only actual canonical records are modified.
   repaired.append({'id':id,'fields':[k for k in rec if rec[k]!=prev[k]]})
 # keep historical materialization provenance and status ledger unchanged; coverage metadata must not claim reviewed linguistic completeness.
 s['coverage']['status']='key-parity-only'
 s['coverage']['scope']='Shared locale keys; linguistic and record review status are separate. The record-status ledger remains authoritative for reviewed publication eligibility.'
 s['coverage']['source']='Local candidate targeted contextual localization; no blanket translation approval.'
 # deterministic source order; preserve all old keys and statuses
 sp.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
 def update_file(p,b):
  rel=p.relative_to(Q).as_posix();p.write_bytes(b);M['files'][rel]={'sha256':sha(b),'bytes':len(b)}
 def entry_for(p):return {'file':p.relative_to(Q).as_posix(),'sha256':sha(p.read_bytes()),'bytes':p.stat().st_size}
 def replace_shard(old,blob,folder):
  p=folder/(sha(blob)+'.json');update_file(p,blob)
  if p!=old:
   M['files'].pop(old.relative_to(Q).as_posix());old.unlink()
  return entry_for(p)
 newpack=cb({k:v for k,v in s.items() if k!='content'});a['pack']=replace_shard(oldpack,newpack,oldpack.parent)
 for rid,e in a['records'].items():
  if 'file' not in e:continue
  p=Q/e['file']; data=cb({'id':rid,'record':s['content'][rid]})
  if data!=p.read_bytes():a['records'][rid]={'status':e['status'],**replace_shard(p,data,p.parent)}
 a['source']['sha256']=sha(sp.read_bytes());a['source']['bytes']=sp.stat().st_size;index['payload_sha256']=sha(compact(a));update_file(ip,cb(index));M['source']['locales'][l]['sha256']=sha(sp.read_bytes());M['source']['locales'][l]['bytes']=sp.stat().st_size
 report['locales'][l]={'changed_dictionary_values':len(changed),'new_keys':len(added),'dictionary_changes':changed,'record_repairs':repaired,'key_count':len(s['sourceText']),'pack_sha256':a['pack']['sha256'],'source_sha256':a['source']['sha256']}
assert all(set(s['sourceText'])==set(sources['en-US']['sourceText']) for s in sources.values()); M['files']=dict(sorted(M['files'].items())); M['managed_file_count']=len(M['files']);write(Q/'manifest.json',M)
assert set(M['files'])=={p.relative_to(Q).as_posix() for p in Q.rglob('*.json') if p!=Q/'manifest.json'};assert all(sha((Q/p).read_bytes())==e['sha256'] and (Q/p).stat().st_size==e['bytes'] for p,e in M['files'].items());assert sha((P/'locales/record-status.json').read_bytes())==report['preserved_record_status_sha256']
print(json.dumps({l:{k:v for k,v in x.items() if k not in ['dictionary_changes','record_repairs']}|{'repaired_records':len(x['record_repairs'])} for l,x in report['locales'].items()},ensure_ascii=False,indent=2));Path(sys.argv[3]).write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
