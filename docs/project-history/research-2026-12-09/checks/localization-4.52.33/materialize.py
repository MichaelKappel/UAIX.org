"""Source-driven local translation batch; draft and approval are distinct invocations."""
import copy, hashlib, html as sh, json, re, sys
from pathlib import Path
from lxml import html
R=Path(sys.argv[1]);D=Path(__file__).parent;mode=sys.argv[2];P=R/'.uaix-runtime/content';Q=P/'runtime'; L=['en-US','fr-FR','es-ES','zh-CN'];
read=lambda p:json.loads(p.read_text(encoding='utf-8'));compact=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).encode();cb=lambda x:compact(x)+b'\n';sha=lambda b:hashlib.sha256(b).hexdigest();meta=lambda p:{'sha256':sha(p.read_bytes()),'bytes':p.stat().st_size};write=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
base={r['id']:r for r in read(P/'en-US/content.json')['records']};ids=['page:examples','page:registry','page:schemas','page:specification'];S=read(P/'locales/record-status.json');packs={l:read(P/'locales'/f'{l}.json') for l in L}
source=read(D/'source-segments.json');dynamic=read(D/'dynamic-source-segments.json')
def table(filename,ss):
 out={}
 for line in (D/filename).read_text().splitlines():
  a=line.split('\t');assert len(a)==4,(filename,a);n=int(a[0]);assert 1<=n<=len(ss) and n not in out;out[n]=a[1:]
 return out
T=table('translations.tsv',source); U=table('dynamic-translations.tsv',dynamic); assert set(T)==set(range(1,len(source)+1));
# Exact inline punctuation/spacing overrides after contextual review. No markup changes.
overrides={
 13:["Chaque exemple doit correspondre à un comportement concret d’","Cada ejemplo debe corresponder a un comportamiento concreto de ","每个示例都应对应"],15:['.','.','的具体行为。'],20:['.','.','条目。'],23:['.','.','。'],63:[', ',', ','、'],65:[' et le ',' y el ','以及'],97:[' et ',' y ','以及'],101:[', le ',', el ','、'],102:[' ou ',' o ','或'],93:[' et à ses exigences de validation.',' y sus criterios de validación.','及验证要求关联起来。'],80:[' ou à une mise à jour ultérieure de ',' o con una actualización posterior de ','或后续的'],81:['.','.','更新配对。'],133:[' public avant d\'implémenter le transport compact ou de présumer l\'ordre des corps.',' público antes de implementar el transporte compacto o asumir el orden de los cuerpos.','，然后再实现紧凑传输或对消息体顺序作出假设。'],157:['Le ','El ',''],151:[' explique la couche provisoire de contexte de dépôt fondée sur ',' explica la capa de contexto de repositorio en borrador basada en ','说明基于'],152:[' pour transférer l\'état d\'un projet entre modèles IA, agents, équipes et entreprises.',' para trasladar el estado de un proyecto entre modelos de IA, agentes, equipos y empresas.','的草案仓库上下文层，用于在 AI 模型、智能体、团队和公司之间转移项目状态。'],137:[' publié ou un message candidat, et conservez le résultat avec les preuves de version.',' publicado o un mensaje candidato y conserve el resultado junto con las evidencias de versión.','或候选消息，并将结果与发布证据一同保留。'],175:[' dans cet ordre.',' en ese orden.','。']}
# Spanish and French definite articles for the relevant page names are supplied by adjacent segments.
lookup={s:i for i,s in enumerate(source,1)}
def translate(s,l):
 i=lookup[s];idx=L[1:].index(l);x=T[i][idx].strip();
 if i in overrides:return overrides[i][idx]
 if l=='zh-CN':return x # CJK punctuation and adjacency do not require English spaces.
 return s[:len(s)-len(s.lstrip())]+x+s[len(s.rstrip()):]
def sig(b):
 d=html.fragment_fromstring(b,create_parent='div');return ([(x.tag,dict(x.attrib)) for x in d.iterdescendants()],d.xpath('.//a/@href'),d.xpath('.//code/text()'),d.xpath('.//script/text()'),re.findall(r'\[uaix_[^\]]+\]',b))
authority_notes={
 'fr-FR': 'La norme UAI-1 en anglais et les enregistrements JSON lisibles par machine restent les sources faisant autorité. Cette traduction facilite la lecture ; elle ne constitue pas une traduction normative distincte.',
 'es-ES': 'La norma UAI-1 en inglés y los registros JSON legibles por máquina siguen siendo las fuentes de autoridad. Esta traducción facilita la lectura; no constituye una traducción normativa independiente.',
 'zh-CN': '英文 UAI-1 标准和机器可读 JSON 记录仍是权威来源。本译文仅供辅助阅读，不构成独立的规范性译本。'
}
authority_note=lambda l:'<p class="uaix-localized-authority-note" role="note">'+sh.escape(authority_notes[l],quote=False)+'</p>'
entries=[]
for rid in ids:
 r=base[rid]
 for l in L[1:]:
  assert S['records'][rid][l]['status']=='availability_notice';out=[];stack=[];pairs=[]
  for tok in re.split(r'(<[^>]+>)',r['html']):
   if tok.startswith('<'):
    m=re.match(r'<(/?)(\w+)\b',tok)
    if m and m[2] in ('code','script','pre'):
     if m[1]:assert stack.pop()==m[2]
     else:stack.append(m[2])
    out.append(tok);continue
   if stack or not tok.strip() or re.fullmatch(r'\[uaix_\w+\]',tok.strip()):out.append(tok);continue
   s=sh.unescape(tok);t=translate(s,l);assert '\ufffd' not in t;out.append(sh.escape(t,quote=False));pairs.append({'source':s,'translation':t})
  assert not stack;body=''.join(out);signature=sig(body);assert signature==sig(r['html']);rec={'type':'page','title':translate(r['title'],l),'excerpt':translate(r['excerpt'],l),'content':authority_note(l)+body,'uri':r['path']}; e={'id':rid,'locale':l,'source_record_sha256':sha(compact(r)),'source_body_sha256':sha(r['html'].encode()),'reviewed_record_sha256':sha(compact(rec)),'reviewed_body_sha256':sha(rec['content'].encode()),'translated_source_body_sha256':sha(body.encode()),'localized_authority_note':authority_notes[l],'title':rec['title'],'excerpt':rec['excerpt'],'title_source':r['title'],'excerpt_source':r['excerpt'],'translated_text_nodes':len(pairs),'anchors':len(signature[1]),'code_literals':len(signature[2]),'shortcodes':signature[4],'segment_comparisons':pairs,'independent_approval':False,'publication_authorized':False};entries.append((rec,e))
# Composed catalog descriptions use actual source titles and exact fixed templates, never alter [PASS].
names={75:['Profil de capacité UAIX v1','Perfil de capacidad UAIX v1','UAIX 能力配置文件 v1'],76:['Paquet de démarrage UAIX v1','Paquete de inicio UAIX v1','UAIX 启动包 v1'],79:['Paquet de suspension UAIX v1','Paquete de suspensión UAIX v1','UAIX 挂起包 v1'],80:['Brief du destinataire UAIX v1','Resumen del receptor UAIX v1','UAIX 接收方简报 v1'],81:['Politique de pare-feu mémoire UAIX v1','Política de firewall de memoria UAIX v1','UAIX 记忆防火墙策略 v1'],82:['Catalogue des déclencheurs de non-opération UAIX v1','Catálogo de activadores de no operación UAIX v1','UAIX 无操作触发器目录 v1'],83:['Frontière d’autorité UAIX v1','Límite de autoridad UAIX v1','UAIX 权威边界 v1'],84:['Preuves de conformité UAIX v1','Evidencia de conformidad UAIX v1','UAIX 符合性证据 v1'],85:['Résumé de paquet d’évaluation UAIX v1','Resumen de paquete de evaluación UAIX v1','UAIX 评估包摘要 v1'],93:['Révision expression-concept UAIX v1','Revisión de expresión-concepto UAIX v1','UAIX 表达-概念审查 v1'],94:['Trace d’économie de ressources UAIX v1','Traza de economía de recursos UAIX v1','UAIX 资源经济性轨迹 v1'],95:['Décision de l’opérateur UAIX v1','Decisión del operador UAIX v1','UAIX 操作员决策 v1'],96:['Justification de non-opération UAIX v1','Justificación de no operación UAIX v1','UAIX 无操作理由 v1'],97:['Examen de sécurité du bac à sable local UAIX v1','Revisión de seguridad del entorno aislado local UAIX v1','UAIX 本地沙箱安全审查 v1'],98:['Transmission d’écosystème de mémoire UAIX v1','Traspaso del ecosistema de memoria UAIX v1','UAIX 记忆生态交接 v1'],99:['Résumé de benchmark UAIX DE11 v1','Resumen de evaluación comparativa UAIX DE11 v1','UAIX DE11 基准测试摘要 v1'],100:['Brouillon de manifeste de paquet .uaix UAIX v0.1','Borrador de manifiesto de paquete .uaix UAIX v0.1','UAIX .uaix 包清单草案 v0.1'],101:['Persona UAIX v1','Persona UAIX v1','UAIX 人格 v1']}
for n in range(86,93):names[n]=[f'Profil de capacité UAIX L{n-86} v1',f'Perfil de capacidad UAIX L{n-86} v1',f'UAIX L{n-86} 能力配置文件 v1']
for n,ns in names.items():
 assert dynamic[n-1].endswith(' for the UAIX agent capability, memory firewall, evaluation packet, and conformance evidence surface. [PASS]');U[n]=[ns[0]+" pour la surface UAIX des capacités d'agent, du pare-feu mémoire, des paquets d'évaluation et des preuves de conformité.",ns[1]+' para la superficie UAIX de capacidades de agente, firewall de memoria, paquetes de evaluación y evidencias de conformidad.',ns[2]+'，用于 UAIX 智能体能力、记忆防火墙、评估包和符合性证据界面。']
U[104]=U[50];U[105]=U[51];assert set(U)==set(range(1,len(dynamic)+1));dr=[]
for n,s in enumerate(dynamic,1):
 for l,t in zip(L[1:],U[n]):
  if s.endswith(' [PASS]'):t+=' [PASS]'
  assert t and '\ufffd' not in t;dr.append({'source':s,'locale':l,'prior':packs[l]['sourceText'].get(s),'translation':t})
# Review also the matching unbracketed descriptions when exact source exists. This addresses actual shared dictionary defects, not reviewed article changes.
for row in list(dr):
 s=row['source']; l=row['locale'];
 if s.endswith(' [PASS]') and s[:-7] in packs[l]['sourceText'] and s[:-7] not in dynamic:
  dr.append({'source':s[:-7],'locale':l,'prior':packs[l]['sourceText'][s[:-7]],'translation':row['translation'][:-7]})
# Native heading uses the shared navigation label: align it with reviewed normative terminology.
dr.append({'source':'Specification','locale':'zh-CN','prior':packs['zh-CN']['sourceText']['Specification'],'translation':'规范'})
assert len({(r['source'],r['locale']) for r in dr})==len(dr)
review={'records':[e for _,e in entries],'dynamic_comparisons':dr}
if mode=='draft':write(D/'draft-comparison.json',review);print('DRAFT',len(entries),len(dr));sys.exit()
assert mode=='approve' and read(D/'draft-comparison.json')==review
M=read(Q/'manifest.json');assert M['managed_file_count']==len(M['files'])==988 and all(meta(Q/p)==v for p,v in M['files'].items());sp=P/'locales/record-status.json';oldS=copy.deepcopy(S);indices={l:read(Q/'locales'/l/'index.json') for l in L};assert all(sha(compact(v['payload']))==v['payload_sha256'] for v in indices.values());assert all(indices[l]['payload']['source']['sha256']==meta(P/'locales'/f'{l}.json')['sha256'] and indices[l]['payload']['source']['status_sha256']==meta(sp)['sha256'] for l in L)
for l in L:
 a=indices[l]['payload'];assert read(Q/a['pack']['file'])=={k:v for k,v in packs[l].items() if k!='content'}
for row in dr:
 s,l,t=row['source'],row['locale'],row['translation'];packs[l]['sourceText'][s]=t;packs['en-US']['sourceText'].setdefault(s,s)
assert all(set(packs[l]['sourceText'])==set(packs[L[0]]['sourceText']) for l in L)
newshards=[];removed=[]
for rec,e in entries:
 rid,l=e['id'],e['locale'];a=indices[l]['payload'];assert a['records'][rid]['status']=='availability_notice' and rid in packs[l]['content'];old=a['records'][rid]['file'];assert read(Q/old)=={'id':rid,'record':packs[l]['content'][rid]};e['prior_unreviewed_shard']=old;e['prior_unreviewed_sha256']=M['files'][old]['sha256'];(Q/old).unlink();del M['files'][old];removed.append(old);packs[l]['content'][rid]=rec;b=cb({'id':rid,'record':rec});h=sha(b);rel=f'locales/{l}/records/{h}.json';assert not (Q/rel).exists();(Q/rel).write_bytes(b);M['files'][rel]=meta(Q/rel);a['records'][rid]={'status':'reviewed','file':rel,**M['files'][rel]};newshards.append(rel);e.update(runtime_shard=rel,runtime_sha256=h,status='reviewed',reviewer='same assistant, owner-authorized contextual quality review');S['records'][rid][l]={'status':'reviewed','source':'locale-pack','review':'owner-authorized assistant contextual quality review 4.52.33; not independent linguistic approval'}
for l in L:S['counts'][l]={k:sum(v[l]['status']==k for v in S['records'].values()) for k in ['authoritative','reviewed','availability_notice']}
S['local_review_4_52_33']={'authority':'Owner-authorized assistant contextual quality review; no independent reviewer or deployment claimed.','scope':'Specification overview, schemas, registry and examples; 12 authored variants and catalog display strings. See private campaign checks/localization-4.52.33/quality-review.json.','status_changes':12,'unreviewed_records_unchanged':True};write(sp,S);M['source']['record_status'].update(**meta(sp))
for l in L:
 p=P/'locales'/f'{l}.json';ip=Q/'locales'/l/'index.json';ix=indices[l];a=ix['payload'];old=a['pack']['file'];b=cb({k:v for k,v in packs[l].items() if k!='content'});h=sha(b);rel=f'locales/{l}/packs/{h}.json';assert rel!=old and not (Q/rel).exists();(Q/rel).write_bytes(b);M['files'][rel]=meta(Q/rel);a['pack']={'file':rel,**M['files'][rel]};removed.append(old);(Q/old).unlink();del M['files'][old];newshards.append(rel);write(p,packs[l]);M['source']['locales'][l].update(**meta(p));a['source'].update(**meta(p),status_sha256=meta(sp)['sha256'],status_bytes=sp.stat().st_size);a['content_record_count']=sum('file' in x for x in a['records'].values());ix['payload_sha256']=sha(compact(a));ip.write_bytes(cb(ix));M['files'][ip.relative_to(Q).as_posix()]=meta(ip)
M['managed_file_count']=len(M['files']);M['files']=dict(sorted(M['files'].items()));(Q/'manifest.json').write_bytes(cb(M));assert M['managed_file_count']==988;assert set(M['files'])=={p.relative_to(Q).as_posix() for p in Q.rglob('*.json') if p!=Q/'manifest.json'};assert all(meta(Q/p)==e for p,e in M['files'].items());approved={(e['id'],e['locale']) for _,e in entries};assert len(approved)==12 and all(S['records'][rid][l]==oldS['records'][rid][l] for rid in S['records'] for l in L if (rid,l) not in approved)
write(D/'quality-review.json',{'reviewed':12,'source_pages':4,'review_type':'Owner-authorized same-assistant contextual comparison; authored text and catalog display strings; no independent approval or deployment.','records':[e for _,e in entries],'dynamic_comparisons':dr,'new_runtime_shards':sorted(newshards),'replaced_runtime_shards':sorted(removed),'ledger_counts':S['counts'],'source_status_sha256':meta(sp)['sha256']});print('APPROVED',len(entries),len(dr),S['counts'])
