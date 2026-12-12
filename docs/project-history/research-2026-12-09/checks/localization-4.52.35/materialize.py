"""Complete selected guide bodies; exact source markup, code, scripts and IDs retained."""
from pathlib import Path
import re,json,hashlib,copy,sys,html as stdhtml
from lxml import html
R=Path(sys.argv[1]);D=Path(__file__).parent;mode=sys.argv[2];P=R/'.uaix-runtime/content';Q=P/'runtime';L=['en-US','zh-CN','fr-FR','es-ES'];sha=lambda b:hashlib.sha256(b).hexdigest();sf=lambda p:sha(p.read_bytes());load=lambda p:json.loads(p.read_text());compact=lambda j:json.dumps(j,ensure_ascii=False,separators=(',',':')).encode();cb=lambda j:compact(j)+b'\n';write=lambda p,j:p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n');meta=lambda p:{'sha256':sf(p),'bytes':p.stat().st_size}
base={r['title']:r for r in load(P/'en-US/content.json')['records']};S=load(P/'locales/record-status.json');source=load(D/'source-segments.json');common={l:{} for l in L[2:]};seen=set()
for line in (D/'common.tsv').read_text().splitlines():
 a=line.split('\t');assert len(a)==4
 for l,t in zip(L[2:],a[1:3]):common[l][a[0]]=t
for line in (D/'translations.tsv').read_text().splitlines():
 a=line.split('\t');assert len(a)==3 and int(a[0]) not in seen;seen.add(int(a[0]));s=source[int(a[0])-1]
 for l,t in zip(L[2:],a[1:]):assert s not in common[l];common[l][s]=t
assert seen==set(range(1,len(source)+1))
notes={'fr-FR':'Le texte anglais reste la source faisant autorité. Cette traduction facilite la lecture ; elle ne modifie ni les exigences de UAI-1 ni les données lisibles par machine.','es-ES':'El texto en inglés sigue siendo la fuente de autoridad. Esta traducción facilita la lectura; no modifica los requisitos de UAI-1 ni los datos legibles por máquina.'}
def signature(b):
 d=html.fragment_fromstring(b,create_parent='div');return [(x.tag,dict(x.attrib)) for x in d.iterdescendants()],d.xpath('.//a/@href'),d.xpath('.//code/text()'),d.xpath('.//script/text()'),[str(x) for x in d.xpath('.//text()[not(ancestor::script) and not(ancestor::code)]') if str(x).lstrip().startswith('{')],len(d.xpath('.//p|.//h2|.//li|.//th|.//td'))
entries=[]
for f in ['memory-maintenance.uai','next-recursive-prompt.uai']:
 r=base[f];rid=r['id']
 for l in L[2:]:
  assert S['records'][rid][l]['status']=='availability_notice';out=[];protected=[];pairs=[];mapping=common[l]
  for tok in re.split(r'(<[^>]+>)',r['html']):
   if tok.startswith('<'):
    m=re.match(r'<(/?)(\w+)\b',tok)
    if m and m[2] in ('code','script','pre'):
     if m[1]:assert protected.pop()==m[2]
     else:protected.append(m[2])
    out.append(tok);continue
   if protected or not tok.strip():out.append(tok);continue
   s=stdhtml.unescape(tok);assert not s.lstrip().startswith('{');t=mapping[s];assert t and '\ufffd' not in t and t!=s;assert re.findall(r'`[^`]+`',s)==re.findall(r'`[^`]+`',t),(s,t);out.append(stdhtml.escape(t,quote=False));pairs.append({'source':s,'translation':t})
  assert not protected;body=''.join(out);sig=signature(body);assert sig==signature(r['html']);assert len(pairs)>60
  # Normative profile identifiers and the three exact prompt headings stay literal in the prose as well.
  for literal in ['uaix.next-recursive-prompt.v1','authoritative_refs','Feature/improvement focus','Code/source changes','Automated tests/checks']:
   assert body.count(literal)==r['html'].count(literal),(f,l,literal)
  note=notes[l];rec={'type':'page','title':mapping[r['title']],'excerpt':mapping[r['excerpt']],'content':'<p class="uaix-localized-authority-note" role="note">'+note+'</p>'+body,'uri':r['path']}
  e={'id':rid,'locale':l,'source_record_sha256':sha(compact(r)),'source_body_sha256':sha(r['html'].encode()),'reviewed_record_sha256':sha(compact(rec)),'reviewed_body_sha256':sha(rec['content'].encode()),'reviewed_title':rec['title'],'reviewed_excerpt':rec['excerpt'],'source_title':r['title'],'source_excerpt':r['excerpt'],'localized_authority_note':note,'translated_text_nodes':len(pairs),'anchors':len(sig[1]),'code_literals':len(sig[2]),'machine_digest_preserved':True,'raw_digest_in_source':False,'segment_comparisons':pairs,'status':'reviewed','reviewer':'same assistant, owner-authorized contextual quality review','independent_approval':False,'publication_authorized':False};entries.append((rec,e))
if mode=='draft':write(D/'draft-comparison.json',{'records':[e for _,e in entries]});print('DRAFT',len(entries),[(e['id'],e['locale'],e['translated_text_nodes']) for _,e in entries]);sys.exit()
assert mode=='approve' and load(D/'draft-comparison.json')['records']==[e for _,e in entries]
M=load(Q/'manifest.json');assert M['managed_file_count']==len(M['files'])==1000 and all(meta(Q/p)==v for p,v in M['files'].items()); sp=P/'locales/record-status.json'; oldS=copy.deepcopy(S); packs={l:load(P/'locales'/f'{l}.json') for l in L};indices={l:load(Q/'locales'/l/'index.json') for l in L};assert all(sha(compact(v['payload']))==v['payload_sha256'] for v in indices.values());assert all(indices[l]['payload']['source']['sha256']==sf(P/'locales'/f'{l}.json') and indices[l]['payload']['source']['status_sha256']==sf(sp) for l in L)
review=[];newshards=[]
for rec,e in entries:
 rid,l=e['id'],e['locale'];a=indices[l]['payload'];assert a['records'][rid]=={'status':'availability_notice'} and rid not in packs[l]['content'];packs[l]['content'][rid]=rec;b=cb({'id':rid,'record':rec});h=sha(b);rel=f'locales/{l}/records/{h}.json';assert not (Q/rel).exists();(Q/rel).write_bytes(b);M['files'][rel]=meta(Q/rel);a['records'][rid]={'status':'reviewed','file':rel,**M['files'][rel]};newshards.append(rel);e['runtime_shard']=rel;e['runtime_sha256']=h;review.append(e);S['records'][rid][l]={'status':'reviewed','source':'locale-pack','review':'owner-authorized assistant contextual quality review 4.52.35; not independent linguistic approval'}
for l in L:S['counts'][l]={k:sum(v[l]['status']==k for v in S['records'].values()) for k in ['authoritative','reviewed','availability_notice']}
S['local_review_4_52_35']={'authority':'Owner-authorized assistant contextual quality review; no independent reviewer or deployment claimed.','scope':'memory-maintenance and next-recursive-prompt file guides, four translated variants; exact receipts in private campaign checks/localization-4.52.35/quality-review.json','status_changes':4,'unreviewed_records_unchanged':True};write(sp,S);M['source']['record_status'].update(**meta(sp))
for l in L:
 p=P/'locales'/f'{l}.json';ip=Q/'locales'/l/'index.json';ix=indices[l];a=ix['payload'];assert load(Q/a['pack']['file'])=={k:v for k,v in packs[l].items() if k!='content'}
 if l!='en-US':write(p,packs[l]);M['source']['locales'][l].update(**meta(p))
 a['source'].update(**meta(p),status_sha256=sf(sp),status_bytes=sp.stat().st_size);a['content_record_count']=sum('file' in x for x in a['records'].values());ix['payload_sha256']=sha(compact(a));ip.write_bytes(cb(ix));M['files'][ip.relative_to(Q).as_posix()]=meta(ip)
M['managed_file_count']=len(M['files']);M['files']=dict(sorted(M['files'].items()));(Q/'manifest.json').write_bytes(cb(M));assert M['managed_file_count']==1004;assert set(M['files'])=={p.relative_to(Q).as_posix() for p in Q.rglob('*.json') if p!=Q/'manifest.json'};assert all(meta(Q/p)==e for p,e in M['files'].items());approved={(e['id'],e['locale']) for e in review};assert len(approved)==4 and all(S['records'][rid][l]==oldS['records'][rid][l] for rid in S['records'] for l in L if (rid,l) not in approved)
write(D/'quality-review.json',{'reviewed':4,'source_guides':2,'review_type':'Owner-authorized same-assistant contextual comparison of complete shared text and file-specific fields, exact source and machine-data preservation; no independent human review or deployment.','records':review,'new_runtime_shards':sorted(newshards),'replaced_runtime_shards':[],'ledger_counts':S['counts'],'source_status_sha256':sf(sp)});print('APPROVED',len(review),S['counts'])
