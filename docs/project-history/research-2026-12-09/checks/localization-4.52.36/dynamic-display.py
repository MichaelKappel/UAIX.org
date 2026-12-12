from pathlib import Path
import json,hashlib,sys
R=Path(sys.argv[1]);D=Path(__file__).parent;P=R/'.uaix-runtime/content';Q=P/'runtime';L=['en-US','fr-FR','es-ES','zh-CN'];load=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest();compact=lambda j:json.dumps(j,ensure_ascii=False,separators=(',',':')).encode();cb=lambda j:compact(j)+b'\n';meta=lambda p:{'sha256':sha(p.read_bytes()),'bytes':p.stat().st_size};keys=load(D/'dynamic-keys.json');rows={int(a):[b,c,d] for a,b,c,d in (x.split('\t') for x in (D/'dynamic.tsv').read_text().splitlines())};assert set(rows)==set(range(88))-{3,8,12,16,20,24,52,53};M=load(Q/'manifest.json');assert all(meta(Q/p)==v for p,v in M['files'].items());receipt=[]
for j,l in enumerate(L):
 p=P/'locales'/f'{l}.json';pack=load(p);ip=Q/'locales'/l/'index.json';ix=load(ip);a=ix['payload'];old=a['pack']['file'];assert load(Q/old)=={k:v for k,v in pack.items() if k!='content'};assert a['source']['sha256']==meta(p)['sha256'];changes={}
 for i,vs in rows.items():
  key=keys[i].removeprefix(': ');v=key if j==0 else vs[j-1];prior=pack['sourceText'].get(key);pack['sourceText'][key]=v
  if prior!=v:changes[key]={'before':prior,'after':v}
 pack['sourceText']=dict(sorted(pack['sourceText'].items()));p.write_text(json.dumps(pack,ensure_ascii=False,indent=2)+'\n');b=cb({k:v for k,v in pack.items() if k!='content'});rel=f'locales/{l}/packs/{sha(b)}.json';(Q/rel).write_bytes(b);M['files'][rel]=meta(Q/rel)
 if rel!=old:(Q/old).unlink();del M['files'][old]
 a['pack']={'file':rel,**meta(Q/rel)};a['source'].update(meta(p));M['source']['locales'][l].update(meta(p));ix['payload_sha256']=sha(compact(a));ip.write_bytes(cb(ix));M['files'][ip.relative_to(Q).as_posix()]=meta(ip);receipt.append({'locale':l,'changes':changes,'reviewed_keys':len(rows)})
M['files']=dict(sorted(M['files'].items()));(Q/'manifest.json').write_bytes(cb(M));assert M['managed_file_count']==len(M['files'])==1008 and all(meta(Q/p)==v for p,v in M['files'].items());(D/'dynamic-review.json').write_text(json.dumps({'scope':'Human display labels only; literal identifiers, media types and registry records unchanged. Same-assistant contextual review.','locales':receipt},ensure_ascii=False,indent=2)+'\n');print('Display keys reviewed:',len(rows), 'changed:',sum(len(r['changes']) for r in receipt))
