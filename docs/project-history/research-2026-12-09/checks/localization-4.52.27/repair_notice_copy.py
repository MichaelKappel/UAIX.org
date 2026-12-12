from pathlib import Path
import json,hashlib,sys,re
R=Path(sys.argv[1]);S=Path(sys.argv[2]);O=Path(sys.argv[3]);P=R/'.uaix-runtime/content';Q=P/'runtime';L=['zh-CN','fr-FR','es-ES'];sha=lambda b:hashlib.sha256(b).hexdigest();sf=lambda p:sha(p.read_bytes());read=lambda p:json.loads(p.read_text());compact=lambda j:json.dumps(j,ensure_ascii=False,separators=(',',':')).encode();cb=lambda j:compact(j)+b'\n';pretty=lambda p,j:p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
M=read(Q/'manifest.json');assert M['managed_file_count']==len(M['files'])==856;assert all(sf(Q/p)==e['sha256'] and (Q/p).stat().st_size==e['bytes'] for p,e in M['files'].items());keys=read(P/'locales/en-US.json')['sourceText'];rows=[line.split('\t') for line in S.read_text().splitlines()];assert len(rows)==4 and all(len(x)==4 and x[0] in keys for x in rows);changes=[]
for i,l in enumerate(L):
 p=P/'locales'/f'{l}.json';s=read(p);ip=Q/'locales'/l/'index.json';ix=read(ip);a=ix['payload'];assert sha(compact(a))==ix['payload_sha256'] and a['source']['sha256']==sf(p)==M['source']['locales'][l]['sha256'];old=Q/a['pack']['file'];assert read(old)=={k:v for k,v in s.items() if k!='content'} and set(s['sourceText'])==set(keys)
 for k,*values in rows:
  oldv=s['sourceText'][k];new=values[i];assert re.findall(r'%\d+\$s',oldv)==re.findall(r'%\d+\$s',new);s['sourceText'][k]=new
  if oldv!=new:changes.append({'locale':l,'key':k,'before':oldv,'after':new})
 pretty(p,s);blob=cb({k:v for k,v in s.items() if k!='content'});h=sha(blob);np=old.parent/(h+'.json');np.write_bytes(blob);rel=np.relative_to(Q).as_posix();entry={'sha256':h,'bytes':len(blob)};M['files'][rel]=entry
 if np!=old: M['files'].pop(old.relative_to(Q).as_posix());old.unlink()
 a['pack']={'file':rel,**entry};a['source'].update(sha256=sf(p),bytes=p.stat().st_size);ix['payload_sha256']=sha(compact(a));ip.write_bytes(cb(ix));M['files'][ip.relative_to(Q).as_posix()]={'sha256':sf(ip),'bytes':ip.stat().st_size};M['source']['locales'][l].update(sha256=sf(p),bytes=p.stat().st_size)
M['files']=dict(sorted(M['files'].items()));(Q/'manifest.json').write_bytes(cb(M));assert len(M['files'])==856 and set(M['files'])=={p.relative_to(Q).as_posix() for p in Q.rglob('*.json') if p!=Q/'manifest.json'} and all(sf(Q/p)==e['sha256'] and (Q/p).stat().st_size==e['bytes'] for p,e in M['files'].items());pretty(O,changes);print('corrected',len(changes),'dictionary values; all 4110 keys and placeholder parity preserved')
