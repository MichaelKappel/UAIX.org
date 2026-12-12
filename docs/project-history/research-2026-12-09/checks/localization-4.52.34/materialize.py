"""Local full-record translation promotion; draft then exact approved receipt readback.
Supplemental HMC English records remain in the native supplemental repository;
only their three availability overrides are removed and their locale records
join the same integrity-bound reviewed locale path as base records.
"""
import copy, hashlib, html as sh, json, re, sys
from pathlib import Path
from lxml import html
R=Path(sys.argv[1]);D=Path(__file__).parent;mode=sys.argv[2];P=R/'.uaix-runtime/content';Q=P/'runtime'; L=['en-US','fr-FR','es-ES','zh-CN'];
read=lambda p:json.loads(p.read_text(encoding='utf-8'));compact=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).encode();cb=lambda x:compact(x)+b'\n';sha=lambda b:hashlib.sha256(b).hexdigest();meta=lambda p:{'sha256':sha(p.read_bytes()),'bytes':p.stat().st_size};write=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
basepath=P/'en-US/content.json';hmcpath=P/'hmc-1/content.json';B=read(basepath);H=read(hmcpath);base={r['id']:r for r in B['records']+H['records']};ids=['page:about/mission','native:hmc-1:overview','native:hmc-1:communication-guide','native:hmc-1:feedback-guide'];sp=P/'locales/record-status.json';S=read(sp);packs={l:read(P/'locales'/f'{l}.json') for l in L};source=read(D/'source-segments.json');lookup={s:i for i,s in enumerate(source,1)};T={}
for line in (D/'translations.tsv').read_text().splitlines():
 a=line.split('\t');assert len(a)==4 and int(a[0]) not in T;T[int(a[0])]=a[1:]
assert set(T)==set(range(1,len(source)+1));assert len(source)==len(lookup)
# Inline-boundary corrections from contextual review. A translated word is never
# substituted in protected markup, code, link href, ID, or script.
def translate(s,l):
 t=T[lookup[s]][L[1:].index(l)]
 if l=='zh-CN':return t
 if lookup[s] in [63,107,150]:return t+s[len(s.rstrip()):]
 if lookup[s]==21 and l=='es-ES':return t
 if lookup[s]==23 and l=='es-ES':return t+s[len(s.rstrip()):]
 if lookup[s]==152 and l=='fr-FR':return ' '+t
 return s[:len(s)-len(s.lstrip())]+t+s[len(s.rstrip()):]
notes={
 'fr-FR':{'mission':'Le texte anglais reste la source faisant autorité. Cette traduction facilite la lecture ; elle ne constitue ni une nouvelle version de la charte ni une ratification.', 'hmc':'Le texte anglais de HMC-1 Draft 0.1 reste la source faisant autorité pour cette proposition. Cette traduction facilite la lecture ; elle ne constitue ni une norme adoptée ni une certification.'},
 'es-ES':{'mission':'El texto en inglés sigue siendo la fuente de autoridad. Esta traducción facilita la lectura; no constituye una nueva versión de la Carta ni una ratificación.', 'hmc':'El texto en inglés de HMC-1 Draft 0.1 sigue siendo la fuente de autoridad de esta propuesta. Esta traducción facilita la lectura; no constituye una norma adoptada ni una certificación.'},
 'zh-CN':{'mission':'英文原文仍为权威来源。本译文仅供辅助阅读，不构成新的宪章版本或批准。','hmc':'HMC-1 Draft 0.1 英文原文仍是本提案的权威来源。本译文仅供辅助阅读，不构成已通过的标准或认证。'}}
def sig(b):
 d=html.fragment_fromstring(b,create_parent='div');return ([(x.tag,dict(x.attrib)) for x in d.iterdescendants()],d.xpath('.//a/@href'),d.xpath('.//code/text()'),d.xpath('.//script/text()'),re.findall(r'\[uaix_[^\]]+\]',b))
entries=[]
for rid in ids:
 r=base[rid];assert set(r['metadata']['native_locale_summaries'])==set(L[1:]);
 for l in L[1:]:
  prior=r['metadata']['native_locale_summaries'][l];assert 'uaix-locale-availability-notice' in prior['html'];out=[];stack=[];pairs=[]
  for tok in re.split(r'(<[^>]+>)',r['html']):
   if tok.startswith('<'):
    m=re.match(r'<(/?)(\w+)\b',tok)
    if m and m[2] in ('code','script','pre'):
     if m[1]:assert stack.pop()==m[2]
     else:stack.append(m[2])
    out.append(tok);continue
   if stack or not tok.strip() or re.fullmatch(r'\[uaix_\w+\]',tok.strip()):out.append(tok);continue
   s=sh.unescape(tok);t=translate(s,l);assert '\ufffd' not in t and t;out.append(sh.escape(t,quote=False));pairs.append({'source':s,'translation':t})
  assert not stack;body=''.join(out);signature=sig(body);assert signature==sig(r['html']);note=notes[l]['mission' if rid.startswith('page:') else 'hmc'];rec={'type':'page','title':translate(r['title'],l),'excerpt':translate(r['excerpt'],l),'content':'<p class="uaix-localized-authority-note" role="note">'+sh.escape(note,quote=False)+'</p>'+body,'uri':r['path']};e={'id':rid,'locale':l,'source_record_sha256':sha(compact(r)),'source_body_sha256':sha(r['html'].encode()),'reviewed_record_sha256':sha(compact(rec)),'reviewed_body_sha256':sha(rec['content'].encode()),'translated_source_body_sha256':sha(body.encode()),'localized_authority_note':note,'title':rec['title'],'excerpt':rec['excerpt'],'title_source':r['title'],'excerpt_source':r['excerpt'],'translated_text_nodes':len(pairs),'anchors':len(signature[1]),'code_literals':len(signature[2]),'shortcodes':signature[4],'explicit_ids':[x.get('id') for x in html.fragment_fromstring(body,create_parent='div').xpath('.//*[@id]')],'segment_comparisons':pairs,'prior_native_notice_sha256':sha(compact(prior)),'prior_ledger_status':S['records'].get(rid,{}).get(l,{}).get('status'),'independent_approval':False,'publication_authorized':False};entries.append((rec,e))
review={'records':[e for _,e in entries]}
if mode=='draft':write(D/'draft-comparison.json',review);print('DRAFT',len(entries));sys.exit()
assert mode=='approve' and read(D/'draft-comparison.json')==review
M=read(Q/'manifest.json');assert M['managed_file_count']==len(M['files'])==988 and all(meta(Q/p)==v for p,v in M['files'].items());oldS=copy.deepcopy(S);indices={l:read(Q/'locales'/l/'index.json') for l in L};assert all(sha(compact(v['payload']))==v['payload_sha256'] for v in indices.values());assert all(indices[l]['payload']['source']['sha256']==meta(P/'locales'/f'{l}.json')['sha256'] and indices[l]['payload']['source']['status_sha256']==meta(sp)['sha256'] for l in L)
for l in L:
 a=indices[l]['payload'];assert read(Q/a['pack']['file'])=={k:v for k,v in packs[l].items() if k!='content'}
newshards=[];removed=[]
def shard(prefix,obj,old=None):
 b=cb(obj);h=sha(b);rel=f'{prefix}/{h}.json';assert rel!=old and not (Q/rel).exists();(Q/rel).write_bytes(b);M['files'][rel]=meta(Q/rel);newshards.append(rel)
 if old:
  assert meta(Q/old)==M['files'][old];(Q/old).unlink();del M['files'][old];removed.append(old)
 return {'file':rel,**M['files'][rel]}
# Remove exactly the obsolete availability override, not any English authored body,
# publication status, draft version, identity, or other metadata.
for rid in ids:
 r=base[rid];del r['metadata']['native_locale_summaries'];
 if rid not in S['records']:S['records'][rid]={'en-US':{'status':'authoritative','source':'native-hmc-1'}}
 # English locale pack had a stale mission body; update it to current English source.
 l='en-US';a=indices[l]['payload'];old=a['records'].get(rid,{}).get('file');
 if old:assert read(Q/old)=={'id':rid,'record':packs[l]['content'][rid]}
 rec={'type':'page','title':r['title'],'excerpt':r['excerpt'],'content':r['html'],'uri':r['path']};packs[l]['content'][rid]=rec;a['records'][rid]={'status':'authoritative',**shard('locales/en-US/records',{'id':rid,'record':rec},old)}
write(basepath,B);write(hmcpath,H)
# The base source has an integrity-bound English index/shard; supplemental HMC
# is loaded by JsonContentRepository from its canonical source, not this index.
ip=Q/'content/index.json';ix=read(ip);a=ix['payload'];assert sha(compact(a))==ix['payload_sha256'];r=base[ids[0]];old=a['records'][r['path']]['file'];prior=read(Q/old)['record'];assert prior['html']==r['html'] and prior['title']==r['title'];a['records'][r['path']]={'id':r['id'],**shard('content/records',{'id':r['id'],'record':r},old)};a['source'].update(**meta(basepath));ix['payload_sha256']=sha(compact(a));ip.write_bytes(cb(ix));M['files']['content/index.json']=meta(ip);M['source']['content'].update(**meta(basepath))
for rec,e in entries:
 rid,l=e['id'],e['locale'];a=indices[l]['payload'];old=a['records'].get(rid,{}).get('file');
 if old:
  assert read(Q/old)=={'id':rid,'record':packs[l]['content'][rid]};e['prior_unreviewed_shard']=old;e['prior_unreviewed_sha256']=M['files'][old]['sha256']
 packs[l]['content'][rid]=rec;entry=shard(f'locales/{l}/records',{'id':rid,'record':rec},old);a['records'][rid]={'status':'reviewed',**entry};e.update(runtime_shard=entry['file'],runtime_sha256=entry['sha256'],status='reviewed',reviewer='same assistant, owner-authorized contextual quality review');S['records'][rid][l]={'status':'reviewed','source':'locale-pack','review':'owner-authorized assistant contextual quality review 4.52.34; not independent linguistic approval'}
for l in L:S['counts'][l]={k:sum(v[l]['status']==k for v in S['records'].values()) for k in ['authoritative','reviewed','availability_notice']}
S['local_review_4_52_34']={'authority':'Owner-authorized assistant contextual quality review; no independent reviewer or deployment claimed.','scope':'Mission and three supplemental HMC-1 guidance pages; 12 authored variants. Prior mission ledger status was reviewed but native metadata notice overrode it. Three HMC guidance records added to locale ledger; English supplemental repository remains authoritative.','status_changes':12,'unreviewed_records_unchanged':True};write(sp,S);M['source']['record_status'].update(**meta(sp))
for l in L:
 p=P/'locales'/f'{l}.json';ip=Q/'locales'/l/'index.json';ix=indices[l];a=ix['payload'];assert read(Q/a['pack']['file'])=={k:v for k,v in packs[l].items() if k!='content'} # display dictionaries unchanged
 write(p,packs[l]);M['source']['locales'][l].update(**meta(p));a['source'].update(**meta(p),status_sha256=meta(sp)['sha256'],status_bytes=sp.stat().st_size);a['record_count']=len(a['records']);a['content_record_count']=sum('file' in x for x in a['records'].values());ix['payload_sha256']=sha(compact(a));ip.write_bytes(cb(ix));M['files'][ip.relative_to(Q).as_posix()]=meta(ip)
M['managed_file_count']=len(M['files']);M['files']=dict(sorted(M['files'].items()));(Q/'manifest.json').write_bytes(cb(M));assert M['managed_file_count']==1000;assert set(M['files'])=={p.relative_to(Q).as_posix() for p in Q.rglob('*.json') if p!=Q/'manifest.json'};assert all(meta(Q/p)==e for p,e in M['files'].items());approved={(e['id'],e['locale']) for _,e in entries};assert len(approved)==12 and all(S['records'][rid][l]==oldS['records'][rid][l] for rid in oldS['records'] for l in L if (rid,l) not in approved)
write(D/'quality-review.json',{'reviewed':12,'source_pages':4,'review_type':'Owner-authorized same-assistant contextual comparison; no independent approval or deployment.','records':[e for _,e in entries],'new_runtime_shards':sorted(newshards),'replaced_runtime_shards':sorted(removed),'ledger_counts':S['counts'],'source_status_sha256':meta(sp)['sha256'],'source_en_sha256':meta(basepath)['sha256'],'source_hmc_sha256':meta(hmcpath)['sha256']});print('APPROVED',len(entries),S['counts'])
