"""Source-bound full-record translations. Separate draft/readback/approval; no independent approval."""
import copy,hashlib,html as sh,json,re,sys
from pathlib import Path
from lxml import html
R=Path(sys.argv[1]);D=Path(__file__).parent;mode=sys.argv[2];P=R/'.uaix-runtime/content';Q=P/'runtime';L=['en-US','fr-FR','es-ES','zh-CN'];read=lambda p:json.loads(p.read_text(encoding='utf-8'));compact=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).encode();cb=lambda x:compact(x)+b'\n';sha=lambda b:hashlib.sha256(b).hexdigest();meta=lambda p:{'sha256':sha(p.read_bytes()),'bytes':p.stat().st_size};write=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
repos={k:read(P/k/'content.json') for k in ['en-US','hmc-1','governance-history']};base={r['id']:r for q in repos.values() for r in q['records']};ids={'developer':'native:hmc-1:developer-integration','history':'native:governance:cognitive-liberty-charter-history-2026-06-15','principles':'native:hmc-1:principles','charter':'page:governance/cognitive-liberty-charter','personality':'page:ai-memory/uai-files/persona-uai/personality-packs'};sp=P/'locales/record-status.json';S=read(sp);packs={l:read(P/'locales'/f'{l}.json') for l in L}
def segments(r):
 out=[r['title'],r['excerpt']];stack=[]
 for tok in re.split(r'(<[^>]+>)',r['html']):
  if tok.startswith('<'):
   m=re.match(r'<(/?)(\w+)\b',tok)
   if m and m[2] in ('code','script','pre'):
    if m[1]:assert stack.pop()==m[2]
    else:stack.append(m[2])
  elif tok.strip() and not stack:out.append(sh.unescape(tok))
 assert not stack;return out
src={k:segments(base[rid]) for k,rid in ids.items()};T={}
for k in ids:
 T[k]={}
 for line in (D/(k+'.tsv')).read_text().splitlines():
  a=line.split('\t');assert len(a)==4 and int(a[0]) not in T[k];T[k][int(a[0])]=a[1:]
for i,s in enumerate(src['charter'],1):
 if i not in T['charter'] or T['charter'][i][0].startswith('@history:'):
  j=int(T['charter'][i][0].split(':')[1]) if i in T['charter'] else next(j for j,a in enumerate(src['history'],1) if a==s)
  assert src['history'][j-1]==s,(i,j);T['charter'][i]=T['history'][j]
roles={'configuration_specific_required','manifest','human_explanation','universal_required','ai_instruction','profile_required','evidence','export'};connect={', ':[',',',','、'],', or ':['ou','o','或'],'.':['.','.','。'],', and ':['et','y','及']}
for i,s in enumerate(src['personality'],1):
 if i in T['personality']:continue
 if 92<=i<=193:assert s in roles;T['personality'][i]=[s]*3
 elif s in connect:T['personality'][i]=connect[s]
 elif i==89:assert s==src['personality'][66];T['personality'][i]=T['personality'][67]
 else:raise ValueError((i,s))
for k in ids:assert set(T[k])==set(range(1,len(src[k])+1))
# Only these raw machine cells are deliberately untranslated, as are markup, code, and scripts.
notes={
 'fr-FR':{'charter':'Le texte anglais de la Charte, projet v0.2, reste la source faisant autorité. Cette traduction facilite la lecture ; elle ne constitue ni une nouvelle version ni une ratification.','history':'Le texte anglais de ce projet historique reste la source faisant autorité pour cette version. Cette traduction facilite la lecture ; il ne s’agit pas du projet actuel ni d’une ratification.','hmc':'Le texte anglais de HMC-1 Draft 0.1 reste la source faisant autorité pour cette proposition. Cette traduction facilite la lecture ; elle ne constitue ni une norme adoptée ni une certification.','personality':'Le texte anglais et les données JSON lisibles par machine restent les sources faisant autorité. Cette traduction facilite la lecture ; elle ne modifie ni le contrat normatif ni les valeurs machine.'},
 'es-ES':{'charter':'El texto en inglés de la Carta, borrador v0.2, sigue siendo la fuente de autoridad. Esta traducción facilita la lectura; no constituye una nueva versión ni una ratificación.','history':'El texto en inglés de este borrador histórico sigue siendo la fuente de autoridad para esta versión. Esta traducción facilita la lectura; no es el borrador actual ni una ratificación.','hmc':'El texto en inglés de HMC-1 Draft 0.1 sigue siendo la fuente de autoridad de esta propuesta. Esta traducción facilita la lectura; no constituye una norma adoptada ni una certificación.','personality':'El texto en inglés y los datos JSON legibles por máquina siguen siendo las fuentes de autoridad. Esta traducción facilita la lectura; no modifica el contrato normativo ni los valores de máquina.'},
 'zh-CN':{'charter':'宪章 v0.2 草案的英文原文仍为权威来源。本译文仅供辅助阅读，不构成新版本或批准。','history':'本历史草案的英文原文仍是该版本的权威来源。本译文仅供辅助阅读，并非当前草案，也不构成批准。','hmc':'HMC-1 Draft 0.1 英文原文仍是本提案的权威来源。本译文仅供辅助阅读，不构成已通过的标准或认证。','personality':'英文原文和机器可读 JSON 数据仍为权威来源。本译文仅供辅助阅读，不改变规范性契约或机器值。'}}
def sig(b):
 d=html.fragment_fromstring(b,create_parent='div');return ([(x.tag,dict(x.attrib)) for x in d.iterdescendants()],d.xpath('.//a/@href'),d.xpath('.//code/text()'),d.xpath('.//script/text()'),re.findall(r'\[uaix_[^\]]+\]',b))
def translated(k,i,l,s):
 t=T[k][i][L[1:].index(l)];assert '\ufffd' not in t
 if not t or l=='zh-CN':return t
 # Preserve boundaries except punctuation and target-language elisions.
 lead=s[:len(s)-len(s.lstrip())];trail=s[len(s.rstrip()):]
 if t[0] in '.,;:!?':lead=''
 if t.endswith(('’',"'")):trail=''
 if k=='personality' and s in [', or ',', and ']:lead=' ';trail=' '
 return lead+t+trail
entries=[]
for k,rid in ids.items():
 r=base[rid]
 for l in L[1:]:
  out=[];stack=[];pairs=[];i=2
  for tok in re.split(r'(<[^>]+>)',r['html']):
   if tok.startswith('<'):
    m=re.match(r'<(/?)(\w+)\b',tok)
    if m and m[2] in ('code','script','pre'):
     if m[1]:assert stack.pop()==m[2]
     else:stack.append(m[2])
    out.append(tok);continue
   if stack or not tok.strip():out.append(tok);continue
   i+=1;s=sh.unescape(tok);assert s==src[k][i-1];t=translated(k,i,l,s)
   if k=='principles':assert re.findall(r'\b(?:MUST NOT|SHOULD NOT|MUST|SHOULD|MAY)\b',s)==re.findall(r'\b(?:MUST NOT|SHOULD NOT|MUST|SHOULD|MAY)\b',t),(i,l,s,t)
   machine=k=='personality' and 92<=i<=193
   if machine:assert s==t
   out.append(tok if machine else sh.escape(t,quote=False));pairs.append({'segment':i,'source':s,'translation':t,'machine':machine})
  assert not stack and i==len(src[k]);body=''.join(out);signature=sig(body);assert signature==sig(r['html']),(k,l);note=notes[l]['hmc' if k in ('developer','principles') else k];rec={'type':'page','title':translated(k,1,l,r['title']),'excerpt':translated(k,2,l,r['excerpt']),'content':'<p class="uaix-localized-authority-note" role="note">'+sh.escape(note,quote=False)+'</p>'+body,'uri':r['path']};prior=r.get('metadata',{}).get('native_locale_summaries',{}).get(l);e={'id':rid,'locale':l,'source_record_sha256':sha(compact(r)),'source_body_sha256':sha(r['html'].encode()),'reviewed_record_sha256':sha(compact(rec)),'reviewed_body_sha256':sha(rec['content'].encode()),'translated_source_body_sha256':sha(body.encode()),'localized_authority_note':note,'title':rec['title'],'excerpt':rec['excerpt'],'title_source':r['title'],'excerpt_source':r['excerpt'],'translated_text_nodes':sum(not a['machine'] for a in pairs),'raw_machine_cells':sum(a['machine'] for a in pairs),'anchors':len(signature[1]),'code_literals':len(signature[2]),'machine_scripts':len(signature[3]),'shortcodes':signature[4],'explicit_ids':[x.get('id') for x in html.fragment_fromstring(body,create_parent='div').xpath('.//*[@id]')],'segment_comparisons':pairs,'prior_native_notice_sha256':sha(compact(prior)) if prior else None,'prior_ledger_status':S['records'].get(rid,{}).get(l,{}).get('status'),'independent_approval':False,'publication_authorized':False};entries.append((rec,e))
review={'records':[e for _,e in entries]}
if mode=='draft':write(D/'draft-comparison.json',review);print('DRAFT',len(entries));sys.exit()
assert mode=='approve' and read(D/'draft-comparison.json')==review and read(D/'contextual-review.json')['draft_sha256']==meta(D/'draft-comparison.json')['sha256']
M=read(Q/'manifest.json');assert M['managed_file_count']==len(M['files'])==1008 and all(meta(Q/p)==v for p,v in M['files'].items());oldS=copy.deepcopy(S);indices={l:read(Q/'locales'/l/'index.json') for l in L};assert all(sha(compact(v['payload']))==v['payload_sha256'] for v in indices.values());assert all(indices[l]['payload']['source']['sha256']==meta(P/'locales'/f'{l}.json')['sha256'] and indices[l]['payload']['source']['status_sha256']==meta(sp)['sha256'] for l in L)
for l in L:
 a=indices[l]['payload'];assert read(Q/a['pack']['file'])=={k:v for k,v in packs[l].items() if k!='content'}
newshards=[];removed=[]
def shard(prefix,obj,old=None):
 b=cb(obj);h=sha(b);rel=f'{prefix}/{h}.json';assert rel!=old and not (Q/rel).exists();(Q/rel).write_bytes(b);M['files'][rel]=meta(Q/rel);newshards.append(rel)
 if old:
  assert meta(Q/old)==M['files'][old];(Q/old).unlink();del M['files'][old];removed.append(old)
 return {'file':rel,**M['files'][rel]}
for k,rid in ids.items():
 r=base[rid];prior=r.get('metadata',{}).get('native_locale_summaries')
 if prior:
  assert set(prior)==set(L[1:]) and all('uaix-locale-availability-notice' in a['html'] for a in prior.values());del r['metadata']['native_locale_summaries']
 if rid not in S['records']:S['records'][rid]={'en-US':{'status':'authoritative','source':'native-hmc-1' if k!='history' else 'native-governance-history'}}
 l='en-US';a=indices[l]['payload'];old=a['records'].get(rid,{}).get('file')
 if old:assert read(Q/old)=={'id':rid,'record':packs[l]['content'][rid]}
 rec={'type':'page','title':r['title'],'excerpt':r['excerpt'],'content':r['html'],'uri':r['path']}
 if packs[l]['content'].get(rid)!=rec:
  packs[l]['content'][rid]=rec;a['records'][rid]={'status':'authoritative',**shard('locales/en-US/records',{'id':rid,'record':rec},old)}
for k,q in repos.items():write(P/k/'content.json',q)
# Only the current charter's base source metadata changed; English source HTML remains exact.
basepath=P/'en-US/content.json';ip=Q/'content/index.json';ix=read(ip);a=ix['payload'];assert sha(compact(a))==ix['payload_sha256'];r=base[ids['charter']];old=a['records'][r['path']]['file'];prior=read(Q/old)['record'];assert prior['html']==r['html'] and prior['title']==r['title'];a['records'][r['path']]={'id':r['id'],**shard('content/records',{'id':r['id'],'record':r},old)};a['source'].update(**meta(basepath));ix['payload_sha256']=sha(compact(a));ip.write_bytes(cb(ix));M['files']['content/index.json']=meta(ip);M['source']['content'].update(**meta(basepath))
for rec,e in entries:
 rid,l=e['id'],e['locale'];a=indices[l]['payload'];old=a['records'].get(rid,{}).get('file')
 if old:
  assert read(Q/old)=={'id':rid,'record':packs[l]['content'][rid]};e['prior_shard']=old;e['prior_shard_sha256']=M['files'][old]['sha256']
 packs[l]['content'][rid]=rec;entry=shard(f'locales/{l}/records',{'id':rid,'record':rec},old);a['records'][rid]={'status':'reviewed',**entry};e.update(runtime_shard=entry['file'],runtime_sha256=entry['sha256'],status='reviewed',reviewer='same assistant, owner-authorized contextual quality review');S['records'][rid][l]={'status':'reviewed','source':'locale-pack','review':'owner-authorized assistant contextual quality review 4.52.37; not independent linguistic approval'}
for l in L:S['counts'][l]={k:sum(v[l]['status']==k for v in S['records'].values()) for k in ['authoritative','reviewed','availability_notice']}
S['local_review_4_52_37']={'authority':'Owner-authorized assistant contextual quality review; no independent reviewer or deployment claimed.','scope':'All 15 remaining notice variants: current charter, advanced persona, two HMC pages, historical charter. Supplemental repositories remain authoritative; native availability overrides removed only on completed records.','status_changes':15,'unreviewed_records_unchanged':True};write(sp,S);M['source']['record_status'].update(**meta(sp))
for l in L:
 p=P/'locales'/f'{l}.json';ip=Q/'locales'/l/'index.json';ix=indices[l];a=ix['payload'];assert read(Q/a['pack']['file'])=={k:v for k,v in packs[l].items() if k!='content'}
 write(p,packs[l]);M['source']['locales'][l].update(**meta(p));a['source'].update(**meta(p),status_sha256=meta(sp)['sha256'],status_bytes=sp.stat().st_size);a['record_count']=len(a['records']);a['content_record_count']=sum('file' in x for x in a['records'].values());ix['payload_sha256']=sha(compact(a));ip.write_bytes(cb(ix));M['files'][ip.relative_to(Q).as_posix()]=meta(ip)
M['managed_file_count']=len(M['files']);M['files']=dict(sorted(M['files'].items()));(Q/'manifest.json').write_bytes(cb(M));assert set(M['files'])=={p.relative_to(Q).as_posix() for p in Q.rglob('*.json') if p!=Q/'manifest.json'};assert all(meta(Q/p)==e for p,e in M['files'].items());approved={(e['id'],e['locale']) for _,e in entries};assert len(approved)==15 and all(S['records'][rid][l]==oldS['records'][rid][l] for rid in oldS['records'] for l in L if (rid,l) not in approved)
write(D/'quality-review.json',{'reviewed':15,'source_pages':5,'review_type':'Owner-authorized same-assistant contextual comparison; no independent approval or deployment.','records':[e for _,e in entries],'new_runtime_shards':sorted(newshards),'replaced_runtime_shards':sorted(removed),'ledger_counts':S['counts'],'source_status_sha256':meta(sp)['sha256'],'source_en_sha256':meta(basepath)['sha256'],'source_hmc_sha256':meta(P/'hmc-1/content.json')['sha256'],'source_history_sha256':meta(P/'governance-history/content.json')['sha256']});print('APPROVED',len(entries),S['counts'],M['managed_file_count'])
