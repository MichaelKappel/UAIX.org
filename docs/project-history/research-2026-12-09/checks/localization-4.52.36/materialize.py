"""Build full localized bodies against authoritative source. Draft comparison must be read back before promotion."""
from pathlib import Path
import re,json,hashlib,copy,sys,html as stdhtml
from lxml import html
R=Path(sys.argv[1]);D=Path(__file__).parent;mode=sys.argv[2];P=R/'.uaix-runtime/content';Q=P/'runtime';L=['en-US','zh-CN','fr-FR','es-ES'];sha=lambda b:hashlib.sha256(b).hexdigest();sf=lambda p:sha(p.read_bytes());load=lambda p:json.loads(p.read_text());compact=lambda j:json.dumps(j,ensure_ascii=False,separators=(',',':')).encode();cb=lambda j:compact(j)+b'\n';write=lambda p,j:p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n');meta=lambda p:{'sha256':sf(p),'bytes':p.stat().st_size}
base={r['id']:r for r in load(P/'en-US/content.json')['records']};S=load(P/'locales/record-status.json');packs={l:load(P/'locales'/f'{l}.json') for l in L};common=load(D/'guide-common.json');notes={'fr-FR':'Le texte anglais reste la source faisant autorité. Cette traduction facilite la lecture ; elle ne modifie ni les exigences de UAI-1 ni les données lisibles par machine.','es-ES':'El texto en inglés sigue siendo la fuente de autoridad. Esta traducción facilita la lectura; no modifica los requisitos de UAI-1 ni los datos legibles por máquina.','zh-CN':'英文 UAI-1 规范和机器可读 JSON 记录仍为权威来源。本译文仅供辅助阅读，不构成单独的规范性译本。'}
for basename in ['persona','master']:
 missing=load(D/(basename+'-missing.json'));rows={}
 for line in (D/(basename+'36.tsv')).read_text().splitlines():
  i,f,e=line.split('\t');rows[int(i)]=[f,e]
 assert set(rows)==set(range(1,len(missing)+1))
 for i,s in enumerate(missing,1):
  common[s]={l:t.replace('{FILES}',s.split(': ',1)[1] if '{FILES}' in t else '') for l,t in zip(L[2:],rows[i])}
def signature(b):
 d=html.fragment_fromstring(b,create_parent='div');return [(x.tag,dict(x.attrib)) for x in d.iterdescendants()],d.xpath('.//a/@href'),d.xpath('.//code/text()'),d.xpath('.//script/text()'),[str(x) for x in d.xpath('.//text()[not(ancestor::script) and not(ancestor::code)]') if str(x).lstrip().startswith('{')],re.findall(r'\[uaix_[^\]]+\]',b)
entries=[]
def make(r,l,body,title,excerpt,pairs,kind):
 sig=signature(body);assert sig==signature(r['html']),(r['id'],l,'source signature');assert '\ufffd' not in body
 rec={'type':'page','title':title,'excerpt':excerpt,'content':'<p class="uaix-localized-authority-note" role="note">'+notes[l]+'</p>'+body,'uri':r['path']};e={'id':r['id'],'locale':l,'source_record_sha256':sha(compact(r)),'source_body_sha256':sha(r['html'].encode()),'reviewed_record_sha256':sha(compact(rec)),'reviewed_body_sha256':sha(rec['content'].encode()),'reviewed_title':title,'reviewed_excerpt':excerpt,'source_title':r['title'],'source_excerpt':r['excerpt'],'localized_authority_note':notes[l],'translated_text_nodes':len(pairs),'comparison_unit':kind,'anchors':len(sig[1]),'code_literals':len(sig[2]),'machine_scripts':len(sig[3]),'raw_digest_in_source':bool(sig[4]),'shortcodes':sig[5],'segment_comparisons':pairs,'status':'reviewed','reviewer':'same assistant, owner-authorized contextual quality review','independent_approval':False,'publication_authorized':False};entries.append((rec,e))
for rid in ['page:ai-memory/uai-files/persona-uai','page:ai-memory/uai-files']:
 r=base[rid]
 for l in L[2:]:
  out=[];protected=[];pairs=[]
  for tok in re.split(r'(<[^>]+>)',r['html']):
   if tok.startswith('<'):
    m=re.match(r'<(/?)(\w+)\b',tok)
    if m and m[2] in ('code','script','pre'):
     if m[1]:assert protected.pop()==m[2]
     else:protected.append(m[2])
    out.append(tok);continue
   if protected or not tok.strip():out.append(tok);continue
   s=stdhtml.unescape(tok)
   if re.fullmatch(r'[\w-]+\.uai',s):out.append(tok);continue
   t=common[s][l];assert t and '\ufffd' not in t;assert re.findall(r'`[^`]+`',s)==re.findall(r'`[^`]+`',t),(s,t);out.append(stdhtml.escape(t,quote=False));pairs.append({'source':s,'translation':t})
  assert not protected;make(r,l,''.join(out),common[r['title']][l],common[r['excerpt']][l],pairs,'human text nodes')
# UAI-1: reconstruct all authored blocks from authoritative markup, never from translated hrefs or code.
r=base['page:specification/uai-1'];uail=['fr-FR','es-ES','zh-CN'];over={}
for line in (D/'uai136.tsv').read_text().splitlines():
 i,*t=line.split('\t');assert len(t)==3;over[int(i)]=dict(zip(uail,t))
labels={
 'Use it when:':['À utiliser lorsque :','Usar cuando:','适用情形：'], 'Do not mistake it for:':['Ne pas confondre avec :','No confundir con:','不要将其误认为：'], 'Published now:':['Déjà publiés :','Publicado actualmente:','当前已发布：'], 'Fastest proof path:':['Parcours de preuve le plus rapide :','Ruta de prueba más rápida:','最快的证据路径：'], 'Written contract:':['Contrat écrit :','Contrato escrito:','书面契约：'], 'Machine-readable operating layer:':['Couche opérationnelle lisible par machine :','Capa operativa legible por máquina:','机器可读操作层：'], 'Field-order governance:':['Gouvernance de l’ordre des champs :','Gobernanza del orden de campos:','字段顺序治理：'], 'Validation and release evidence:':['Preuves de validation et de version :','Evidencia de validación y versión:','验证与版本证据：'], 'Identity and direction:':['Identité et direction :','Identidad y dirección:','身份与方向：'], 'Workflow continuity:':['Continuité du flux de travail :','Continuidad del flujo de trabajo:','工作流连续性：'], 'Trust context:':['Contexte de confiance :','Contexto de confianza:','信任上下文：'], 'Business meaning:':['Sens métier :','Significado funcional:','业务含义：'], 'Auditability:':['Auditabilité :','Auditabilidad:','可审计性：'], 'Transport bindings:':['Liaisons de transport :','Vinculaciones de transporte:','传输绑定：'], 'Trust channels:':['Canaux de confiance :','Canales de confianza:','信任通道：'], 'Error handling:':['Gestion des erreurs :','Gestión de errores:','错误处理：'], 'Support claims:':['Affirmations de prise en charge :','Afirmaciones de compatibilidad:','支持声明：'], 'Compact transfer:':['Transfert compact :','Transferencia compacta:','紧凑传输：'], 'Discover:':['Découvrir :','Descubrir:','发现：'], 'Compose:':['Composer :','Componer:','构建：'], 'Validate:':['Valider :','Validar:','验证：'], 'Package:':['Regrouper :','Empaquetar:','封装：'], 'Publish or reject:':['Publier ou rejeter :','Publicar o rechazar:','发布或拒绝：'], 'Recheck:':['Revérifier :','Volver a comprobar:','复查：'],
 'Schemas':['Schémas','Esquemas','模式'], 'Registry':['Registre','Registro','注册表'], 'Examples':['Exemples','Ejemplos','示例'], 'transport bindings':['liaisons de transport','vinculaciones de transporte','传输绑定'], 'trust channels':['canaux de confiance','canales de confianza','信任通道'], 'error registry':['registre des erreurs','registro de errores','错误注册表'], 'conformance levels':['niveaux de conformité','niveles de conformidad','符合性级别'], 'field registry':['registre des champs','registro de campos','字段注册表'], 'the field registry':['le registre des champs','el registro de campos','字段注册表'], 'Validator':['Validateur','Validador','验证器'], 'Adoption Kit':['Kit d’adoption','Kit de adopción','采用工具包'], 'Conformance Pack':['Paquet de conformité','Paquete de conformidad','符合性包'], 'API Reference':['Référence API','Referencia de API','API 参考'], 'Implementation':['implémentation','implementación','实现'], 'Implementations':['Implémentations','Implementaciones','实现'], 'Changelog':['Journal des changements','Registro de cambios','变更日志'], 'References and Contributors':['Références et contributeurs','Referencias y colaboradores','参考资料与贡献者'], 'W3C Trace Context':['W3C Trace Context','W3C Trace Context','W3C Trace Context'], 'RFC 9457 Problem Details':['RFC 9457 Problem Details','RFC 9457 Problem Details','RFC 9457 Problem Details'], 'W3C Verifiable Credentials':['justificatifs vérifiables du W3C','credenciales verificables del W3C','W3C 可验证凭证'], 'Standards Fit':['Compatibilité des normes','Encaje entre estándares','标准适配'], 'Agent Communication Operating Model':['Modèle opérationnel de communication des agents','Modelo operativo de comunicación de agentes','代理通信运行模型'], 'Agent runtimes execute. UAIX records the reviewed communication, memory, trust, evidence, and handoff boundary.':['Les environnements d’exécution des agents exécutent les tâches. UAIX consigne les limites examinées de communication, de mémoire, de confiance, de preuve et de transfert.','Los entornos de ejecución de agentes ejecutan las tareas. UAIX registra los límites revisados de comunicación, memoria, confianza, evidencia y transferencia.','代理运行时负责执行。UAIX 记录经过审查的通信、内存、信任、证据和交接边界。']}
blocks=lambda b:html.fragment_fromstring(b,create_parent='div').xpath('.//h2|.//p|.//li|.//pre')
source=blocks(r['html']);assert len(source)==101
excerpts=['Version normative actuelle de UAI : enveloppe partagée, surfaces opérationnelles de transport, de confiance, d’erreur et de conformité, profil de statut de tâche asynchrone, attentes de validation et ordre de lecture pour l’implémentation.','Versión normativa actual de UAI: sobre compartido, superficies operativas de transporte, confianza, error y conformidad, perfil de estado de tarea asíncrona, expectativas de validación y orden de lectura para la implementación.','UAI 当前规范版本，包括共享消息信封、传输、信任、错误及符合性操作接口、异步任务状态配置文件、验证要求和实现阅读顺序。']
for k,l in enumerate(uail):
 old=packs[l]['content'][r['id']];draft=re.sub(r'^<section class="uaix-locale-availability-notice".*?</section>','',old['content'],flags=re.S);ds=blocks(draft);assert len(ds)==len(source);pairs=[];i=0
 def replace(m):
  global i
  i+=1; x=source[i-1];y=ds[i-1];assert x.tag==y.tag==m[1];s=x.text_content();assert i==88 if x.tag=='pre' else True
  if x.tag=='pre':assert s==y.text_content();return m[0]
  if i in over:
   t=over[i][l];assert re.findall(r'\[(\d+)\]',t)==[str(j) for j in range(1,len(x)+1)],(i,l,t)
   children=re.findall(r'<(strong|a|code)(?:\s[^>]*)?>.*?</\1>',m[2],flags=re.S);assert len(children)==len(x)
   childhtml=[q.group(0) for q in re.finditer(r'<(strong|a|code)(?:\s[^>]*)?>.*?</\1>',m[2],flags=re.S)];assert len(childhtml)==len(x)
   def inline(q):
    j=int(q[1])-1;c=x[j];original=childhtml[j];v=c.text_content()
    if c.tag=='code' or v in ['A2A','MCP','/wp-json/uaix/v1/catalog','/wp-json/uaix/v1/validate']:return original
    assert v in labels,(i,l,v)
    return re.sub(r'>(.*?)</',lambda _: '>'+stdhtml.escape(labels[v][k],quote=False)+'</',original,flags=re.S,count=1)
   t=re.sub(r'\[(\d+)\]',inline,stdhtml.escape(t,quote=False))
  else:
   assert not len(x) and not len(y),(i,l,'unreviewed inline');t=stdhtml.escape(y.text_content().strip(),quote=False)
   if l=='zh-CN':t=t.replace('一致性','符合性') if i not in (50,) else t.replace('一致性证据','符合性证据');t=t.replace('信封','消息信封').replace('旁边继续','并行').replace('运行时时','运行时').replace('协调器','编排器')
   if l=='es-ES':t=t.replace('tiempo de ejecución','entorno de ejecución').replace('tiempos de ejecución','entornos de ejecución')
  pairs.append({'source':s,'translation':html.fragment_fromstring(t,create_parent='div').text_content(),'prior_draft':y.text_content(),'block':i,'revised':i in over});return '<'+m[1]+'>'+t+'</'+m[1]+'>'
 body=re.sub(r'<(h2|p|li|pre)>(.*?)</\1>',replace,r['html'],flags=re.S);assert i==101,(l,i)
 make(r,l,body,'UAI-1',excerpts[k],pairs,'authored human-facing blocks')
if mode=='draft':write(D/'draft-comparison.json',{'records':[e for _,e in entries]});print('DRAFT',[(e['id'],e['locale'],e['translated_text_nodes']) for _,e in entries]);sys.exit()
assert mode=='approve' and load(D/'draft-comparison.json')['records']==[e for _,e in entries]
M=load(Q/'manifest.json');assert M['managed_file_count']==len(M['files'])==1004 and all(meta(Q/p)==v for p,v in M['files'].items());sp=P/'locales/record-status.json';oldS=copy.deepcopy(S);indices={l:load(Q/'locales'/l/'index.json') for l in L};assert all(sha(compact(v['payload']))==v['payload_sha256'] for v in indices.values());assert all(indices[l]['payload']['source']['sha256']==sf(P/'locales'/f'{l}.json') and indices[l]['payload']['source']['status_sha256']==sf(sp) for l in L)
review=[];newshards=[];removed=[]
for rec,e in entries:
 rid,l=e['id'],e['locale'];a=indices[l]['payload'];assert a['records'][rid]['status']=='availability_notice' and S['records'][rid][l]['status']=='availability_notice';old=a['records'][rid].get('file');
 if old:
  assert load(Q/old)=={'id':rid,'record':packs[l]['content'][rid]} and meta(Q/old)==M['files'][old];(Q/old).unlink();del M['files'][old];removed.append(old)
 packs[l]['content'][rid]=rec;b=cb({'id':rid,'record':rec});h=sha(b);rel=f'locales/{l}/records/{h}.json';assert not (Q/rel).exists();(Q/rel).write_bytes(b);M['files'][rel]=meta(Q/rel);a['records'][rid]={'status':'reviewed','file':rel,**M['files'][rel]};newshards.append(rel);e['runtime_shard']=rel;e['runtime_sha256']=h;review.append(e);S['records'][rid][l]={'status':'reviewed','source':'locale-pack','review':'owner-authorized assistant contextual quality review 4.52.36; not independent linguistic approval'}
for l in L:S['counts'][l]={k:sum(v[l]['status']==k for v in S['records'].values()) for k in ['authoritative','reviewed','availability_notice']}
S['local_review_4_52_36']={'authority':'Owner-authorized assistant contextual quality review; no independent reviewer or deployment claimed.','scope':'Two complete large file guides in French and Spanish and UAI-1 in French, Spanish and Chinese.','status_changes':7,'unreviewed_records_unchanged':True};write(sp,S);M['source']['record_status'].update(**meta(sp))
for l in L:
 p=P/'locales'/f'{l}.json';ip=Q/'locales'/l/'index.json';ix=indices[l];a=ix['payload'];assert load(Q/a['pack']['file'])=={k:v for k,v in packs[l].items() if k!='content'}
 if l!='en-US':write(p,packs[l]);M['source']['locales'][l].update(**meta(p))
 a['source'].update(**meta(p),status_sha256=sf(sp),status_bytes=sp.stat().st_size);a['content_record_count']=sum('file' in x for x in a['records'].values());ix['payload_sha256']=sha(compact(a));ip.write_bytes(cb(ix));M['files'][ip.relative_to(Q).as_posix()]=meta(ip)
M['managed_file_count']=len(M['files']);M['files']=dict(sorted(M['files'].items()));(Q/'manifest.json').write_bytes(cb(M));assert set(M['files'])=={p.relative_to(Q).as_posix() for p in Q.rglob('*.json') if p!=Q/'manifest.json'};assert all(meta(Q/p)==e for p,e in M['files'].items());approved={(e['id'],e['locale']) for e in review};assert len(approved)==7 and all(S['records'][rid][l]==oldS['records'][rid][l] for rid in S['records'] for l in L if (rid,l) not in approved)
write(D/'quality-review.json',{'reviewed':7,'source_records':3,'review_type':'Owner-authorized same-assistant contextual comparison; no independent review or deployment.','records':review,'new_runtime_shards':sorted(newshards),'replaced_runtime_shards':sorted(removed),'ledger_counts':S['counts'],'source_status_sha256':sf(sp)});print('APPROVED',len(review),S['counts'],M['managed_file_count'])
