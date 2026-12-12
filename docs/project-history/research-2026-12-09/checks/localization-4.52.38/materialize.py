from pathlib import Path
import json,hashlib,sys
from lxml import html
R=Path(sys.argv[1]);D=Path(__file__).parent;P=R/'.uaix-runtime/content';Q=P/'runtime';L=['en-US','fr-FR','es-ES','zh-CN'];load=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest();compact=lambda j:json.dumps(j,ensure_ascii=False,separators=(',',':')).encode();cb=lambda j:compact(j)+b'\n';meta=lambda p:{'sha256':sha(p.read_bytes()),'bytes':p.stat().st_size};write=lambda p,j:p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n');c=load(D/'parent-candidates.json');a=load(D/'architecture-source.json');rows=[]
for f in ('generated.tsv','home.tsv','architecture.tsv','extra.tsv'):
 for line in (D/f).read_text().splitlines():
  i,*v=line.split('\t');assert len(v)==3 and all(v);s=i if f=='extra.tsv' else a[int(i)] if f=='architecture.tsv' else c[int(i)]['source'];rows.append({'scope':f,'source':s,**dict(zip(L[1:],v))})
assert len({x['source'] for x in rows})==len(rows),(len(rows),len({x['source'] for x in rows}));write(D/'reviewed-display-segments.json',rows)
M=load(Q/'manifest.json');assert all(meta(Q/p)==v for p,v in M['files'].items());receipt=[];corrections=[]
T={223:'处理代码、自动化、可执行工作流或类代码制品的代理必须具备：next-recursive-prompt.uai。',224:'涉及安全、隐私、部署、法律、产品或可靠性风险的项目／开发者包必需',225:'声明代理专属运行指令的项目／开发者包必需',226:'声明架构、模块、集成或含代码工作的项目／开发者包必需',227:'声明设计、编辑、品牌或界面风格的项目／开发者包必需',228:'声明运行时、框架、托管或依赖技术栈的项目／开发者包必需',229:'具有具名所有者、审查者或批准角色的项目／开发者包必需',230:'与版本发布绑定的部署包及生产包构建必需',231:'Las especificaciones, directrices, documentación pública, documentación de paquetes, validadores, comportamiento de paquetes, alineación con estándares y desarrollo y distribución de complementos/paquetes para WordPress/PHP/.NET/Python siguen bajo la autoridad de UAIX. Los sitios Talisman del ecosistema pueden publicar ejemplos de implementación exactos, con datos sensibles suprimidos, para su propia configuración en todos los lenguajes de software, sin contraseñas, claves privadas, tokens, secretos, endpoints privados ni credenciales.'}
def sig(s):
 d=html.fragment_fromstring(s,create_parent='div');return [(x.tag,dict(x.attrib)) for x in d.iterdescendants()],d.xpath('.//code/text()'),d.xpath('.//script/text()')
for l in L:
 p=P/'locales'/f'{l}.json';pack=load(p);ip=Q/'locales'/l/'index.json';ix=load(ip);b=ix['payload'];old=b['pack']['file'];assert load(Q/old)=={k:v for k,v in pack.items() if k!='content'};assert b['source']['sha256']==meta(p)['sha256'];changes={}
 for x in rows:
  k=x['source'];prior=pack['sourceText'].get(k);v=(prior if prior is not None else k) if l=='en-US' else x[l];pack['sourceText'][k]=v
  if v!=prior:changes[k]={'before':prior,'after':v}
 for i in range(222,233):
  rid,locale=c[i]['routes'][0];
  if locale!=l:continue
  rec=pack['content'][rid];s=rec['content'];key=c[i]['source'];assert s.count(key)>=1,(rid,key)
  if i==222:
   t=s.replace(key+' ','让 MCP 或 A2A 继续负责运行时行为，然后通过').replace('验证器</a>, <a href="/zh-cn/tools/adoption-kit/">采用工具包</a>， 或者<a href="/zh-cn/tools/conformance-pack/">一致性包</a>.','验证器</a>、<a href="/zh-cn/tools/adoption-kit/">采用工具包</a>或<a href="/zh-cn/tools/conformance-pack/">一致性包</a>导出可供外部审查的部分，作为 UAI-1 证据。');assert '作为 UAI-1 证据。' in t
  elif i==232:t=s.replace(key+' <code>.uaix</code> desktop AI memory package format;',' UAIX.org est la source faisant autorité pour le format de paquet de mémoire IA de bureau <code>.uaix</code> ;');assert 'desktop AI memory package format;' not in t
  elif i<=230:t=s.replace("<td>"+key+"</td>","<td>"+T[i]+"</td>")
  else:t=s.replace(key,T[i])
  assert t!=s and sig(s)==sig(t);oldsh=b['records'][rid]['file'];assert load(Q/oldsh)=={'id':rid,'record':rec};prior=sha(compact(rec));rec['content']=t;raw=cb({'id':rid,'record':rec});rel=f'locales/{l}/records/{sha(raw)}.json';(Q/rel).write_bytes(raw);M['files'][rel]=meta(Q/rel);(Q/oldsh).unlink();del M['files'][oldsh];b['records'][rid].update(file=rel,**M['files'][rel]);corrections.append({'id':rid,'locale':l,'source':key,'prior_body_sha256':sha(s.encode()),'reviewed_body_sha256':sha(t.encode()),'prior_record_sha256':prior,'reviewed_record_sha256':sha(compact(rec)),'runtime_shard':rel,'runtime_sha256':sha(raw),'markup_code_scripts_unchanged':True})
 pack['sourceText']=dict(sorted(pack['sourceText'].items()));write(p,pack);raw=cb({k:v for k,v in pack.items() if k!='content'});rel=f'locales/{l}/packs/{sha(raw)}.json';(Q/rel).write_bytes(raw);M['files'][rel]=meta(Q/rel)
 if old!=rel:(Q/old).unlink();del M['files'][old]
 b['pack']={'file':rel,**meta(Q/rel)};b['source'].update(meta(p));M['source']['locales'][l].update(meta(p));ix['payload_sha256']=sha(compact(b));ip.write_bytes(cb(ix));M['files'][ip.relative_to(Q).as_posix()]=meta(ip);receipt.append({'locale':l,'changes':changes})
M['files']=dict(sorted(M['files'].items()));(Q/'manifest.json').write_bytes(cb(M));assert M['managed_file_count']==len(M['files'])==1024 and all(meta(Q/p)==v for p,v in M['files'].items());write(D/'display-review.json',{'reviewed_keys':len(rows),'locales':receipt,'scope':'Same-assistant contextual human display review; not machine contract change or independent review.'});write(D/'authored-corrections.json',{'records':corrections});print('keys',len(rows),'changes',sum(len(x['changes']) for x in receipt),'authored',len(corrections))
