from pathlib import Path
from lxml import html
import json,hashlib,collections,copy,sys
R=Path(sys.argv[1]);D=Path(sys.argv[2]);P=R/'.uaix-runtime/content';Q=P/'runtime';K=R/'docs/project-history/research-2026-12-09/checks';L=['en-US','zh-CN','fr-FR','es-ES']
sha=lambda b:hashlib.sha256(b).hexdigest();sf=lambda p:sha(p.read_bytes());load=lambda p:json.loads(p.read_text());compact=lambda j:json.dumps(j,ensure_ascii=False,separators=(',',':')).encode();cb=lambda j:compact(j)+b'\n';write=lambda p,j:p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n');meta=lambda p:{'sha256':sf(p),'bytes':p.stat().st_size}
M=load(Q/'manifest.json');assert M['managed_file_count']==len(M['files'])==922 and all(meta(Q/p)==v for p,v in M['files'].items());sp=P/'locales/record-status.json';S=load(sp);oldS=copy.deepcopy(S);base={r['id']:r for r in load(P/'en-US/content.json')['records']};inventory=load(K/'localization-4.52.30/approval-inventory.json')['records'];assert len(inventory)==84
receipts={(e['id'],e['locale']):e for ver in ['4.52.27','4.52.28','4.52.29','4.52.30'] for e in load(K/f'localization-{ver}'/'translation-receipts.json')['records']};assert len(receipts)==84
packs={l:load(P/'locales'/f'{l}.json') for l in L};indices={l:load(Q/'locales'/l/'index.json') for l in L};assert all(sha(compact(v['payload']))==v['payload_sha256'] for v in indices.values());assert all(indices[l]['payload']['source']['sha256']==sf(P/'locales'/f'{l}.json') and indices[l]['payload']['source']['status_sha256']==sf(sp) for l in L)
# Contextually checked substitutions limited to the 84 reviewed news records. Never alter an attribute or code literal.
replacements={
'zh-CN': [('UAIX 阅读路径与政策立场更新','UAIX 按角色划分的阅读路径与政策立场更新'),('配置文件','消息配置规范'),('规范消息信封','规范消息封装'),('规范性信封','规范性消息封装'),('公开信封','公开消息封装'),('共享信封','共享消息封装'),('通用信封','通用消息封装'),('新的信封','新的消息封装'),('公开标准服务描述','公开标准资源的描述'),('声明式机器通信','明确声明的机器通信'),('认证权威','认证机构'),('公开实现轨道记录','公开实施路线记录')],
'fr-FR': [('orientations de politique publique','orientations relatives aux politiques publiées'),('sujets de politique publique','questions relatives aux politiques du projet'),('espaces de politique publique','pages consacrées aux politiques du projet'),('orientations publiques en matière de politique','orientations relatives aux politiques publiées du projet'),('de UAIX','d’UAIX'),('que UAIX','qu’UAIX'),('Un résultat positif du validateur ne démontre la conformité que d’un paquet examiné.','Un résultat positif du validateur ne constitue une preuve que pour le paquet examiné.')],
'es-ES': [('orientaciones de política pública','orientaciones sobre las políticas publicadas'),('asuntos de política pública','asuntos relativos a las políticas del proyecto'),('espacios de política pública','páginas de políticas del proyecto'),('posición sobre políticas públicas actuales','posición actual sobre las políticas publicadas del proyecto'),('declaraciones de compatibilidad admitida','declaraciones sobre el alcance del soporte'),('declaración de compatibilidad admitida','declaración sobre el alcance del soporte'),('declaración pública vigente de compatibilidad','declaración pública vigente de soporte'),('declaración pública de compatibilidad','declaración pública de soporte'),('declaraciones de compatibilidad','declaraciones de soporte'),('declaración de compatibilidad de una publicación','declaración de soporte de una versión publicada'),('declaración de compatibilidad','declaración de soporte'),('compatibilidad pública vigente','soporte público vigente'),('límites de compatibilidad','límites del soporte'),('compatibilidad de todo el ecosistema','soporte para todo el ecosistema'),('compatibilidad con SDK','soporte para SDK'),('como compatible públicamente','como parte del soporte público'),('sin exagerar la compatibilidad de los entornos de ejecución','sin exagerar el soporte para los entornos de ejecución'),('compatibles con el soporte ofrecido en el sitio','incluidos en el soporte ofrecido en el sitio')]
}
# Article-specific semantic checkpoints from the side-by-side title, summary, paragraph, list and heading review.
notes=[
'Checklist scope; one validator result proves only the reviewed packet; profiles are not configuration files.',
'Role-based paths, privacy/accessibility/analytics plans and site policies, not governmental policy.',
'Starter adoption packet and exact four historical sitemap paths; no broadened support.',
'Only historical WordPress and .NET publication tracks; archive is not a community forum.',
'Ownership, named contact and future support criteria; avoid government policy implication.',
'Use cases, contributor packet and approved external positioning; no invented partners or structure.',
'Fixture evidence and repeatable validation; no separate certification or badge implied.',
'First proof and roadmap signals; no invented issue tracker or public contact route.',
'Maturity framing and no overstated institutional size; current public resources distinguished from future work.',
'Historical launch and first normative release; no assertion of current deployed runtime.',
'Historical kit assembled from records, not separate download at that time; participation boundaries.',
'Homepage orientation and support limits; published project policies rather than government policy.',
'Historical adoption-kit REST path and nested code preserved; support distinct from compatibility.',
'Positive and negative fixture kinds and future alias/binary status; historical production-check description only.',
'UAI-1 envelope, trust and evidence next to MCP/A2A, not replacement or implemented adapters.',
'Human validator versus machine JSON POST, governance and contributor boundaries.',
'Implementation workflow and exact non-change to routes/API, WordPress/.NET tracks.',
'Six historical profiles, async task status and canonical field order; no current profile-count assertion.',
'Profile family and normative-to-schema-to-evidence path; no invented SDKs.',
'UAIX/UAI/UAI-1 naming, implementation track identity and no runtime/schema change.',
'Eight historical profiles and portable files, not hosted messaging or orchestration; external consumer boundaries.',
'Historical API routes and launch policy; no claim of present route availability or institutionalization.',
'Historical REST routes and seven versioned WordPress ZIP names; no implied current SDK.',
'Project privacy, accessibility and analytics policy, not consent/certification program.',
'Exact HTTP headers including frame-ancestors, historical WordPress enforcement versus edge obligations.',
'Validation versus release-ready evidence versus supported implementation; support not blanket compatibility.',
'Declared semantics, auditable exchange and no covert channels; governance and future work scope.',
'Historical transport/trust/error/conformance layers and protocol fit; support evidence not compatibility guarantee.'
]
ids=list(dict.fromkeys(e['id'] for e in inventory));assert len(ids)==len(notes)==28
review=[];oldshards=set();newshards=set();changes=[]
def signature(b):
 d=html.fragment_fromstring(b,create_parent='div');return ([(x.tag,dict(x.attrib)) for x in d.iterdescendants()],d.xpath('.//a/@href'),d.xpath('.//code/text()'),len(d.xpath('.//p|.//h2|.//li')))
for e in inventory:
 rid,l=e['id'],e['locale'];r=base[rid];rec=packs[l]['content'][rid];old=copy.deepcopy(rec);idx=indices[l]['payload']['records'][rid];prev=receipts[rid,l];assert sha(compact(r))==e['source_record_sha256']==prev['source_record_sha256'];assert sha(r['html'].encode())==prev['source_body_sha256'];assert sha(rec['content'].encode())==e['translated_body_sha256']==prev['translated_body_sha256'];assert rec['title']==prev['translated_title'] and rec['excerpt']==prev['translated_excerpt'];assert sf(Q/idx['file'])==e['runtime_sha256']==prev['runtime_sha256'];assert load(Q/idx['file'])=={'id':rid,'record':rec};assert idx['status']==S['records'][rid][l]['status']=='availability_notice';assert signature(r['html'])==signature(rec['content']);assert rec['uri']==r['path']
 local=[]
 for field in ('title','excerpt','content'):
  for a,b in replacements[l]:
   n=rec[field].count(a)
   if n:rec[field]=rec[field].replace(a,b);local.append({'field':field,'before':a,'after':b,'occurrences':n})
  assert '\ufffd' not in rec[field] and rec[field].strip()
 assert signature(r['html'])==signature(rec['content']);assert rec['title']!=r['title'] and rec['excerpt']!=r['excerpt'];s=signature(rec['content']);assert s[3]>0
 if rec!=old:
  oldshards.add(idx['file']);b=cb({'id':rid,'record':rec});h=sha(b);rel=f'locales/{l}/records/{h}.json';assert not (Q/rel).exists();(Q/rel).write_bytes(b);M['files'][rel]=meta(Q/rel);idx.update(file=rel,**M['files'][rel]);newshards.add(rel);changes.append({'id':rid,'locale':l,'changes':local})
 idx['status']='reviewed';S['records'][rid][l]={'status':'reviewed','source':'locale-pack','review':'owner-authorized assistant contextual quality review 4.52.31; not independent linguistic approval'}
 review.append({'id':rid,'locale':l,'draft_version':e['draft_version'],'source_record_sha256':e['source_record_sha256'],'source_body_sha256':prev['source_body_sha256'],'prior_translated_body_sha256':e['translated_body_sha256'],'prior_runtime_sha256':e['runtime_sha256'],'reviewed_record_sha256':sha(compact(rec)),'reviewed_title':rec['title'],'reviewed_excerpt':rec['excerpt'],'reviewed_body_sha256':sha(rec['content'].encode()),'runtime_shard':idx['file'],'runtime_sha256':idx['sha256'],'body_blocks':s[3],'anchors':len(s[1]),'code_literals':len(s[2]),'contextual_check':notes[ids.index(rid)],'corrections':local,'status':'reviewed','reviewer':'same assistant, owner-authorized quality check','independent_approval':False,'publication_authorized':False})
assert len(review)==84 and set(receipts)=={(e['id'],e['locale']) for e in review}
for l in L:
 S['counts'][l]={k:sum(v[l]['status']==k for v in S['records'].values()) for k in ['authoritative','reviewed','availability_notice']}
# Retain ledger's historical generator/date identity, add explicitly scoped review provenance.
S['local_review_4_52_31']={'authority':'Owner instructed assistant to perform its own translation approval and double-check quality; no independent reviewer or deployment claimed.','scope':'28 historical English news records / 84 translated variants; exact approval receipt in private campaign checks/localization-4.52.31/quality-review.json','status_changes':84,'unreviewed_records_unchanged':True}
write(sp,S);M['source']['record_status'].update(**meta(sp))
for l in L:
 p=P/'locales'/f'{l}.json';ip=Q/'locales'/l/'index.json';ix=indices[l];a=ix['payload'];assert load(Q/a['pack']['file'])=={k:v for k,v in packs[l].items() if k!='content'}
 if l!='en-US':write(p,packs[l]);M['source']['locales'][l].update(**meta(p))
 a['source'].update(**meta(p),status_sha256=sf(sp),status_bytes=sp.stat().st_size);ix['payload_sha256']=sha(compact(a));ip.write_bytes(cb(ix));M['files'][ip.relative_to(Q).as_posix()]=meta(ip)
# Replace only superseded generated shards, never source records or historical receipts.
referenced={v['file'] for ix in indices.values() for v in ix['payload']['records'].values() if 'file' in v};assert not oldshards&referenced
for f in oldshards:(Q/f).unlink();del M['files'][f]
M['managed_file_count']=len(M['files']);M['files']=dict(sorted(M['files'].items()));(Q/'manifest.json').write_bytes(cb(M));assert M['managed_file_count']==922;assert set(M['files'])=={p.relative_to(Q).as_posix() for p in Q.rglob('*.json') if p!=Q/'manifest.json'};assert all(meta(Q/p)==e for p,e in M['files'].items())
assert all(S['records'][rid][l]==oldS['records'][rid][l] for rid in S['records'] for l in L if (rid,l) not in receipts)
D.mkdir(exist_ok=True);write(D/'quality-review.json',{'reviewed':84,'source_articles':28,'review_type':'Owner-authorized same-assistant comparison of titles, summaries, headings, paragraphs and lists with English source, technical and historical scope, followed by exact preservation and native-render checks. No independent human approval or deployment.','records':review,'corrections':changes,'corrected_records':len(changes),'corrected_occurrences':sum(x['occurrences'] for c in changes for x in c['changes']),'replaced_runtime_shards':sorted(oldshards),'new_runtime_shards':sorted(newshards),'ledger_counts':S['counts'],'source_status_sha256':sf(sp)});print('84 reviewed; corrected records',len(changes),'occurrences',sum(x['occurrences'] for c in changes for x in c['changes']),'counts',S['counts'])
