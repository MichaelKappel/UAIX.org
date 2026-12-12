"""Reconstruct two previously reviewed but demonstrably stale Chinese guides against the current English bodies."""
import json,hashlib,re,sys,html as sh
from pathlib import Path
from lxml import html
R=Path(sys.argv[1]);D=Path(__file__).parent;mode=sys.argv[2];P=R/'.uaix-runtime/content';Q=P/'runtime';L=['en-US','fr-FR','es-ES','zh-CN'];read=lambda p:json.loads(p.read_text());compact=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).encode();cb=lambda x:compact(x)+b'\n';sha=lambda b:hashlib.sha256(b).hexdigest();meta=lambda p:{'sha256':sha(p.read_bytes()),'bytes':p.stat().st_size};write=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');base={r['id']:r for r in read(P/'en-US/content.json')['records']};packpath=P/'locales/zh-CN.json';pack=read(packpath);S=read(P/'locales/record-status.json');ids={'zh-master':'page:ai-memory/uai-files','zh-persona':'page:ai-memory/uai-files/persona-uai'}
def sig(b):
 d=html.fragment_fromstring(b,create_parent='div');return [(x.tag,dict(x.attrib)) for x in d.iterdescendants()],d.xpath('.//a/@href'),d.xpath('.//code/text()'),d.xpath('.//script/text()'),[str(x) for x in d.xpath('.//text()[not(ancestor::script) and not(ancestor::code)]') if str(x).lstrip().startswith('{')]
entries=[]
for k,rid in ids.items():
 r=base[rid];old=pack['content'][rid];reuse=read(D/(k+'-reuse.json'));miss=read(D/(k+'-missing.json'));rows={}
 for line in (D/(k+'.tsv')).read_text().splitlines():
  i,t=line.split('\t');assert int(i) not in rows;rows[int(i)]=t
 assert set(rows)==set(range(1,len(miss)+1));assert not set(reuse)&set(miss)
 T={s:x['translation'] for s,x in reuse.items()};origins={s:x['source'] for s,x in reuse.items()};
 for i,s in enumerate(miss,1):
  t=rows[i].replace('{FILES}',s.split(': ',1)[1] if '{FILES}' in rows[i] else '');T[s]=t;origins[s]='4.52.37 source-aligned assistant translation'
 def translate(s):
  t=T[s];assert t and '\ufffd' not in t
  assert re.findall(r'`[^`]+`',s)==re.findall(r'`[^`]+`',t),(s,t)
  # Exact file paths in literal prose, not just code/script elements.
  pat=r'(?:\.uai/)?[\w./-]+\.uai\b';assert re.findall(pat,s)==re.findall(pat,t),(s,t,re.findall(pat,s),re.findall(pat,t));return t
 out=[];stack=[];pairs=[]
 for tok in re.split(r'(<[^>]+>)',r['html']):
  if tok.startswith('<'):
   m=re.match(r'<(/?)(\w+)\b',tok)
   if m and m[2] in ('code','script','pre'):
    if m[1]:assert stack.pop()==m[2]
    else:stack.append(m[2])
   out.append(tok);continue
  if stack or not tok.strip():out.append(tok);continue
  s=sh.unescape(tok);t=translate(s);out.append(sh.escape(t,quote=False));pairs.append({'source':s,'translation':t,'provenance':origins[s]})
 assert not stack;body=''.join(out);signature=sig(body);assert signature==sig(r['html']);note='英文 UAI-1 规范和机器可读 JSON 记录仍为权威来源。本译文仅供辅助阅读，不改变规范要求或机器数据。';rec={'type':'page','title':translate(r['title']),'excerpt':translate(r['excerpt']),'content':'<p class="uaix-localized-authority-note" role="note">'+note+'</p>'+body,'uri':r['path']};old_sig=sig(old['content']);assert old_sig!=signature;assert S['records'][rid]['zh-CN']['status']=='reviewed';e={'id':rid,'locale':'zh-CN','scope':'demonstrated stale prior reviewed guide; correction without indexing delta','source_record_sha256':sha(compact(r)),'source_body_sha256':sha(r['html'].encode()),'prior_record_sha256':sha(compact(old)),'prior_body_sha256':sha(old['content'].encode()),'reviewed_record_sha256':sha(compact(rec)),'reviewed_body_sha256':sha(rec['content'].encode()),'translated_source_body_sha256':sha(body.encode()),'localized_authority_note':note,'title':rec['title'],'excerpt':rec['excerpt'],'title_source':r['title'],'excerpt_source':r['excerpt'],'translated_text_nodes':len(pairs),'prior_links':len(old_sig[1]),'anchors':len(signature[1]),'prior_code_literals':len(old_sig[2]),'code_literals':len(signature[2]),'machine_scripts':len(signature[3]),'raw_machine_cells':0,'explicit_ids':[x.get('id') for x in html.fragment_fromstring(body,create_parent='div').xpath('.//*[@id]')],'segment_comparisons':pairs,'independent_approval':False,'publication_authorized':False};entries.append((rec,e))
review={'records':[e for _,e in entries]}
if mode=='draft':write(D/'guide-draft-comparison.json',review);print('DRAFT',[(e['id'],e['translated_text_nodes']) for _,e in entries]);sys.exit()
assert mode=='approve' and read(D/'guide-draft-comparison.json')==review and read(D/'guide-contextual-review.json')['draft_sha256']==meta(D/'guide-draft-comparison.json')['sha256']
M=read(Q/'manifest.json');assert M['managed_file_count']==len(M['files'])==1024 and all(meta(Q/p)==v for p,v in M['files'].items());ip=Q/'locales/zh-CN/index.json';ix=read(ip);a=ix['payload'];assert sha(compact(a))==ix['payload_sha256'] and a['source']['sha256']==meta(packpath)['sha256'] and a['source']['status_sha256']==meta(P/'locales/record-status.json')['sha256'];assert read(Q/a['pack']['file'])=={k:v for k,v in pack.items() if k!='content'}
for rec,e in entries:
 rid=e['id'];old=a['records'][rid]['file'];assert read(Q/old)=={'id':rid,'record':pack['content'][rid]} and a['records'][rid]['status']=='reviewed';assert meta(Q/old)==M['files'][old];e['prior_shard']=old;e['prior_shard_sha256']=M['files'][old]['sha256'];(Q/old).unlink();del M['files'][old];pack['content'][rid]=rec;b=cb({'id':rid,'record':rec});h=sha(b);rel=f'locales/zh-CN/records/{h}.json';assert not (Q/rel).exists();(Q/rel).write_bytes(b);M['files'][rel]=meta(Q/rel);a['records'][rid]={'status':'reviewed','file':rel,**M['files'][rel]};e.update(runtime_shard=rel,runtime_sha256=h,status='reviewed',reviewer='same assistant, owner-authorized contextual defect correction')
write(packpath,pack);M['source']['locales']['zh-CN'].update(**meta(packpath));a['source'].update(**meta(packpath));ix['payload_sha256']=sha(compact(a));ip.write_bytes(cb(ix));M['files'][ip.relative_to(Q).as_posix()]=meta(ip);M['files']=dict(sorted(M['files'].items()));(Q/'manifest.json').write_bytes(cb(M));assert len(M['files'])==M['managed_file_count']==1024 and set(M['files'])=={p.relative_to(Q).as_posix() for p in Q.rglob('*.json') if p!=Q/'manifest.json'} and all(meta(Q/p)==v for p,v in M['files'].items());write(D/'guide-corrections.json',review);print('CORRECTED',[(e['id'],e['translated_text_nodes']) for _,e in entries])
