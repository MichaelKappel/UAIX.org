from pathlib import Path
import re, json, hashlib, copy, sys, html as stdhtml, collections
from lxml import html
R=Path(sys.argv[1]); D=Path(sys.argv[2]); mode=sys.argv[3]; P=R/'.uaix-runtime/content'; Q=P/'runtime'; L=['en-US','zh-CN','fr-FR','es-ES']; sha=lambda b:hashlib.sha256(b).hexdigest();sf=lambda p:sha(p.read_bytes());load=lambda p:json.loads(p.read_text());compact=lambda j:json.dumps(j,ensure_ascii=False,separators=(',',':')).encode();cb=lambda j:compact(j)+b'\n';write=lambda p,j:p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n');meta=lambda p:{'sha256':sf(p),'bytes':p.stat().st_size}
base={r['title']:r for r in load(P/'en-US/content.json')['records'] if r['id'].startswith('page:ai-memory/uai-files/')}; S=load(P/'locales/record-status.json'); common={l:{} for l in L[1:]}; fields=[]
for line in (D/'common.tsv').read_text().splitlines():
 a=line.split('\t');assert len(a)==4,a
 for l,txt in zip(['fr-FR','es-ES','zh-CN'],a[1:]):assert a[0] not in common[l];common[l][a[0]]=txt
for line in (D/'fields.tsv').read_text().splitlines():
 a=line.split('\t');assert len(a)==8,a;fields.append(a)
assert len(fields)==66 and len({(a[0],a[1]) for a in fields})==66

def signature(b):
 d=html.fragment_fromstring(b,create_parent='div');return [(x.tag,dict(x.attrib)) for x in d.iterdescendants()],d.xpath('.//a/@href'),d.xpath('.//code/text()'),d.xpath('.//script/text()'),[str(x) for x in d.xpath('.//text()[not(ancestor::script) and not(ancestor::code)]') if str(x).lstrip().startswith('{')],len(d.xpath('.//p|.//h2|.//li|.//th|.//td'))

def material(f,l,purpose,required,reader,update,human,noop):
 r=base[f];rid=r['id'];assert S['records'][rid][l]['status']=='availability_notice'
 d=html.fragment_fromstring(r['html'],create_parent='div');td=[x.text_content() for x in d.xpath('.//tr/td')];assert len(td)==7 and td[0].split('/')[-1]==f;origpurpose=d.xpath('.//p')[0].text_content();origreq=td[2];orig=[origpurpose,*td[2:]];trans=[purpose,required,reader,update,human,noop];mapping=dict(common[l]);mapping.update(dict(zip(orig,trans)))
 end=lambda s:s.rstrip('.。')+('。' if l=='zh-CN' else '.')
 mapping[origreq+'.']=end(required)
 intro=f+' is a bounded UAIX memory record. It is meant to be read before action, compared against related package files, and updated only through a reviewed package-memory change.'
 mapping[intro]={'fr-FR':f+' est un enregistrement de mémoire UAIX délimité. Il doit être lu avant toute action, comparé aux fichiers associés du paquet et mis à jour uniquement dans le cadre d’une modification révisée de la mémoire du paquet.','es-ES':f+' es un registro de memoria UAIX de alcance delimitado. Debe leerse antes de actuar, compararse con los archivos relacionados del paquete y actualizarse únicamente mediante un cambio revisado de la memoria del paquete.','zh-CN':f+' 是一个范围明确的 UAIX 记忆记录。应在行动之前阅读，将其与软件包的相关文件比较，并且仅通过经过审查的软件包记忆变更进行更新。'}[l]
 assert r['excerpt']==origpurpose+' '+origreq+'.',(f,r['excerpt'],origpurpose+' '+origreq+'.')
 # Exact token preservation: copy original markup, scripts, example code, and raw digest as-is; translate each complete human-facing text segment, fail closed for any unknown segment.
 out=[];protected=[];pairs=[];raw_digest=False
 for tok in re.split(r'(<[^>]+>)',r['html']):
  if tok.startswith('<'):
   m=re.match(r'<(/?)(\w+)\b',tok)
   if m:
    if m[2] in ('code','script'):
     if m[1]:assert protected.pop()==m[2]
     else:protected.append(m[2])
   out.append(tok);continue
  if protected or not tok.strip():out.append(tok);continue
  x=stdhtml.unescape(tok)
  if x.lstrip().startswith('{'):
   assert f in ['current-state.uai','short-term-memory.uai'];json.loads(x);out.append(tok);raw_digest=True;continue
  if x not in mapping:raise AssertionError((f,l,'unmapped human segment',repr(x)))
  t=mapping[x];assert t.strip() and '\ufffd' not in t and t!=x,(f,l,x,t);out.append(stdhtml.escape(t,quote=False));pairs.append({'source':x,'translation':t})
 assert not protected
 body=''.join(out);sig=signature(body);assert sig==signature(r['html']),(f,l,'structural signature');assert len(pairs)>60
 title={'fr-FR':'Guide du fichier '+f,'es-ES':'Guía del archivo '+f,'zh-CN':f+' 文件说明'}[l];excerpt=purpose+('' if l=='zh-CN' else ' ')+end(required)
 rec={'type':'page','title':title,'excerpt':excerpt,'content':body,'uri':r['path']}
 review={'id':rid,'locale':l,'source_record_sha256':sha(compact(r)),'source_body_sha256':sha(r['html'].encode()),'reviewed_record_sha256':sha(compact(rec)),'reviewed_title':title,'reviewed_excerpt':excerpt,'reviewed_body_sha256':sha(body.encode()),'body_blocks':sig[-1],'anchors':len(sig[1]),'code_literals':len(sig[2]),'translated_text_nodes':len(pairs),'machine_digest_preserved':True,'raw_digest_in_source':raw_digest,'field_comparison':dict(zip(['purpose','required_status','main_reader','update_frequency','human_review_requirement','no_op_trigger_type'],[{'source':a,'translation':b} for a,b in zip(orig,trans)])),'segment_comparisons':pairs,'status':'reviewed','reviewer':'same assistant, owner-authorized contextual quality review','independent_approval':False,'publication_authorized':False}
 return rec,review
entries=[material(*a) for a in fields]
if mode=='draft':
 write(D/'draft-comparison.json',{'records':[e for _,e in entries]});print('DRAFTS',len(entries),'nodes',sum(e['translated_text_nodes'] for _,e in entries),'links',sum(e['anchors'] for _,e in entries),'code',sum(e['code_literals'] for _,e in entries));sys.exit()
assert mode=='approve'
# The draft comparison was reviewed separately; approval is only for the exact source/draft record hashes in that reviewed comparison.
assert load(D/'draft-comparison.json')['records']==[e for _,e in entries]
M=load(Q/'manifest.json');assert M['managed_file_count']==len(M['files'])==922 and all(meta(Q/p)==v for p,v in M['files'].items()); sp=P/'locales/record-status.json'; oldS=copy.deepcopy(S); packs={l:load(P/'locales'/f'{l}.json') for l in L};indices={l:load(Q/'locales'/l/'index.json') for l in L};assert all(sha(compact(v['payload']))==v['payload_sha256'] for v in indices.values());assert all(indices[l]['payload']['source']['sha256']==sf(P/'locales'/f'{l}.json') and indices[l]['payload']['source']['status_sha256']==sf(sp) for l in L)
review=[];newshards=[]
for rec,e in entries:
 rid,l=e['id'],e['locale'];a=indices[l]['payload'];assert a['records'][rid]=={'status':'availability_notice'} and rid not in packs[l]['content'];packs[l]['content'][rid]=rec;b=cb({'id':rid,'record':rec});h=sha(b);rel=f'locales/{l}/records/{h}.json';assert not (Q/rel).exists();(Q/rel).write_bytes(b);M['files'][rel]=meta(Q/rel);a['records'][rid]={'status':'reviewed','file':rel,**M['files'][rel]};newshards.append(rel);e['runtime_shard']=rel;e['runtime_sha256']=h;review.append(e);S['records'][rid][l]={'status':'reviewed','source':'locale-pack','review':'owner-authorized assistant contextual quality review 4.52.32; not independent linguistic approval'}
for l in L:S['counts'][l]={k:sum(v[l]['status']==k for v in S['records'].values()) for k in ['authoritative','reviewed','availability_notice']}
S['local_review_4_52_32']={'authority':'Owner-authorized assistant contextual quality review; no independent reviewer or deployment claimed.','scope':'32 individual .uai file reference guides, 66 translated variants; exact receipts in private campaign checks/localization-4.52.32/quality-review.json','status_changes':66,'unreviewed_records_unchanged':True};write(sp,S);M['source']['record_status'].update(**meta(sp))
for l in L:
 p=P/'locales'/f'{l}.json';ip=Q/'locales'/l/'index.json';ix=indices[l];a=ix['payload'];assert load(Q/a['pack']['file'])=={k:v for k,v in packs[l].items() if k!='content'}
 if l!='en-US':write(p,packs[l]);M['source']['locales'][l].update(**meta(p))
 a['source'].update(**meta(p),status_sha256=sf(sp),status_bytes=sp.stat().st_size);a['content_record_count']=sum('file' in x for x in a['records'].values());ix['payload_sha256']=sha(compact(a));ip.write_bytes(cb(ix));M['files'][ip.relative_to(Q).as_posix()]=meta(ip)
M['managed_file_count']=len(M['files']);M['files']=dict(sorted(M['files'].items()));(Q/'manifest.json').write_bytes(cb(M));assert M['managed_file_count']==988;assert set(M['files'])=={p.relative_to(Q).as_posix() for p in Q.rglob('*.json') if p!=Q/'manifest.json'};assert all(meta(Q/p)==e for p,e in M['files'].items());approved={(e['id'],e['locale']) for e in review};assert len(approved)==66 and all(S['records'][rid][l]==oldS['records'][rid][l] for rid in S['records'] for l in L if (rid,l) not in approved)
write(D/'quality-review.json',{'reviewed':66,'source_guides':32,'review_type':'Owner-authorized same-assistant contextual comparison of complete shared text and file-specific fields, exact source and machine-data preservation; no independent human review or deployment.','records':review,'new_runtime_shards':sorted(newshards),'replaced_runtime_shards':[],'ledger_counts':S['counts'],'source_status_sha256':sf(sp)});print('APPROVED',len(review),S['counts'])
