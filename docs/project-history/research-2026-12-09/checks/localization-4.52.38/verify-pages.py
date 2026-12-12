from pathlib import Path
from lxml import html,etree
import sys,json,subprocess,hashlib,urllib.parse,collections
R=Path(sys.argv[1]);P=Path(sys.argv[2]);A=Path(sys.argv[3]);D=Path(__file__).parent;C='.uaix-runtime/content';L=['en-US','fr-FR','es-ES','zh-CN'];read=lambda p:json.loads(p.read_text());norm=lambda x:' '.join(x.split());sha=lambda b:hashlib.sha256(b).hexdigest();cache={}
def render(root,path):
 key=(root,path)
 if key not in cache:
  p=subprocess.run(['php',str(D/'render.php'),str(root),path],capture_output=True,check=True);assert not p.stderr,p.stderr;h,b=p.stdout.split(b'\n',1);assert json.loads(h)['status']==200;cache[key]=b
 return cache[key]
def dom(root,path):return html.fromstring(render(root,path).decode())
rows=read(A/'routes.json');prev=read(P/'docs/project-history/research-2026-12-09/checks/localization-4.52.37/routes.json');assert len(rows)==len(prev)==872;old={(r['record'],r['locale']):r for r in prev};rr={(r['record'],r['locale']):r for r in rows};urlmap={(r['locale'],r['url']):r for r in rows};fields=['status','lang','content_language','canonical','switcher','noscript_switcher','robots','availability_notice','alternates'];assert all(all(r[k]==old[(r['record'],r['locale'])][k] for k in fields) for r in rows);indexable=lambda r:not any('noindex' in x for x in r['robots']);assert sum(map(indexable,rows))==869 and not any(r['availability_notice'] for r in rows)
for r in rows:
 if indexable(r):
  for l,u in r['alternates'].items():
   if l!='x-default':assert urlmap[l,urllib.parse.urlsplit(u).path]['alternates'][r['locale']]=='https://uaix.org'+r['url']
sitemaps=[]
for l in L:
 path='/'+l.lower()+'/sitemap.xml';a=etree.fromstring(render(R,path));b=etree.fromstring(render(P,path));assert etree.tostring(a)==etree.tostring(b),l
 for node in a.xpath('//*[local-name()="url"]'):
  u=node.xpath('./*[local-name()="loc"]/text()')[0];r=urlmap[l,urllib.parse.urlsplit(u).path];assert indexable(r) and {n.get('hreflang'):n.get('href') for n in node.xpath('./*[local-name()="link"]')}==r['alternates']
 path='/'+l.lower()+'/sitemap.html';links=lambda t:{a.get('href'):norm(a.text_content()) for a in t.xpath('//main//a[@href]')};a1,b1=links(dom(R,path)),links(dom(P,path));assert a1==b1,(l,[(k,b1.get(k),v) for k,v in a1.items() if b1.get(k)!=v]);sitemaps.append({'locale':l,'urls':len(a.xpath('//*[local-name()="url"]')),'exact_xml_and_html_link_title_inventory':True})
for f in ['en-US/content.json','hmc-1/content.json','governance-history/content.json','locales/record-status.json']:assert (R/C/f).read_bytes()==(P/C/f).read_bytes()
packs={l:read(R/C/'locales'/f'{l}.json') for l in L};correct=read(D/'authored-corrections.json')['records'];keys={(e['id'],e['locale']) for e in correct}
for l in L:
 op=read(P/C/'locales'/f'{l}.json');np=packs[l];assert set(op['content'])==set(np['content']) and all(v==np['content'][k] for k,v in op['content'].items() if (k,l) not in keys)
def body(root,path):return dom(root,path).xpath('//*[contains(concat(" ",normalize-space(@class)," ")," entry-content ")]')[0]
def strip(t,e):
 for h,eh in zip(t.xpath('.//h2|.//h3'),e.xpath('.//h2|.//h3'),strict=True):
  if eh.get('id'):assert h.get('id')==eh.get('id')
  else:h.attrib.pop('id',None)
  for a in h.xpath('./a[@class="entry-heading__permalink"]'):a.drop_tree()
  for a in h.xpath('./span[@class="entry-heading__text"]'):a.drop_tag()
 for panel in t.xpath('.//div[@class="entry-code-panel"]'):
  pre=panel.xpath('./pre')[0];ep=e.xpath('.//pre')[list(t.xpath('.//pre')).index(pre)];assert pre.text_content()==ep.text_content();pre.attrib.clear();pre.attrib.update(ep.attrib)
  for c,ec in zip(pre.xpath('.//code'),ep.xpath('.//code'),strict=True):
   if not ec.get('id'):c.attrib.pop('id',None)
  panel.getparent().replace(panel,pre);pre.tail=panel.tail
 for x in t.xpath('.//caption[contains(@class,"uaix-generated-table-caption")]'):x.drop_tree()
 for a,b in zip(t.xpath('.//div[@class="uaix-table-scroll"]'),e.xpath('.//div[@class="uaix-table-scroll"]'),strict=True):
  if not b.get('tabindex'):a.attrib.pop('tabindex',None)
 for a,b in zip(t.xpath('.//th'),e.xpath('.//th'),strict=True):
  if not b.get('scope'):a.attrib.pop('scope',None)
 return [(x.tag,dict(x.attrib),norm(x.text or ''),norm(x.tail or '')) for x in t.iterdescendants()]
probes=[]
for e in correct:
 rid,l=e['id'],e['locale'];path=rr[rid,l]['url'];rec=packs[l]['content'][rid];assert sha(rec['content'].encode())==e['reviewed_body_sha256'];expect=html.fragment_fromstring(rec['content'],create_parent='div');t=body(R,path);[x.drop_tree() for x in t.xpath('.//section[contains(@class,"uaix-architecture-proposal-panel")]')];a,b=strip(t,expect),[(x.tag,dict(x.attrib),norm(x.text or ""),norm(x.tail or "")) for x in expect.iterdescendants()];assert a==b,(rid,l,[(i,x,y) for i,(x,y) in enumerate(zip(a,b)) if x!=y][:3]);probes.append({'record':rid,'locale':l,'exact_authored_subtree_excluding_generated_chrome':True})
architecture=read(R/'.uaix-runtime/data/api/architecture-proposals/publication.json');assert architecture==read(P/'.uaix-runtime/data/api/architecture-proposals/publication.json');ap=[]
for l in L:
 path=rr['native:architecture-proposals',l]['url'];t=dom(R,path);parent=dom(P,path);a=t.xpath('//*[@data-proposal-status="PROPOSED"]')[0];sections=a.xpath('./section');assert len(sections)==15;translate=lambda k:packs[l]['sourceText'].get(k,k) if l!='en-US' else k
 assert len(a.xpath('./dl/dd'))==5 and [norm(x.text_content()) for x in a.xpath('./dl/dd')]==[norm(translate(x)) for x in architecture['classifications'].values()];assert [norm(x.text_content()) for x in a.xpath('./dl/dt')]==list(architecture['classifications']);assert architecture['document_id'] in a.text_content() and architecture['document_version'] in a.text_content();assert a.xpath('./p/a/@href')==['/wp-json/uaix/v1/architecture-proposals'];
 for sec,s in zip(sections,architecture['sections'],strict=True):
  h=sec.xpath('./h2')[0];assert h.get('id')=='proposal-'+s['id'];assert norm(h.xpath('./span')[0].text_content() if h.xpath('./span') else h.text_content())==norm(translate(s['title']));assert [norm(x.text_content()) for x in sec.xpath('./p')]==[norm(translate(x)) for x in s['paragraphs']]
 if l!='en-US':assert not indexable(rr['native:architecture-proposals',l]) and t.xpath('//*[@class="uaix-localized-authority-note"]//a/@href')==['/en-us/specification/architecture-proposals/']
 else:assert html.tostring(a)==html.tostring(parent.xpath('//*[@data-proposal-status="PROPOSED"]')[0])
 ap.append({'locale':l,'sections':15,'paragraphs':45,'classifications':5,'exact_ids_and_status':True,'indexable':indexable(rr['native:architecture-proposals',l])})
# Rendered exact translated display segment readback for every parent candidate route.
c=read(D/'parent-candidates.json');d={x['source']:x for x in read(D/'reviewed-display-segments.json')};hits=[];miss=[]
for item in c:
 src=item['source'];x=d.get(src)
 if not x:continue
 for rid,l in item['routes']:
  path=rr[rid,l]['url'];t=dom(R,path);main=t.xpath('//main')[0];s=norm(main.text_content());v=norm(x[l]);
  if v not in s:miss.append((rid,l,src,v))
  else:hits.append((rid,l,src))
assert not miss,miss[:10]
# Keep original raw machine candidates and attribution exact in native audit.
res=[]
for r in rows:
 for x in r.get('matching_english_main_text_candidates',[]):
  assert x in ['Michael Kappel and the UAIX contributors','PROPOSED · UAIX-ARCHITECTURE-PROPOSALS-01 · Document 0.1.0'] or x.startswith('{ '),(r['record'],x);assert x in old[(r['record'],r['locale'])].get('matching_english_main_text_candidates',[]) or x.startswith('PROPOSED ·');res.append({'record':r['record'],'locale':r['locale'],'kind':'machine JSON' if x.startswith('{ ') else 'attribution or proposal identity'})
write=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n');write(D/'page-and-sitemap-probes.json',{'authored':probes,'architecture':ap,'display_readback_matches':len(hits),'display_readback_routes':len({(r,l) for r,l,s in hits}),'remaining_exact_english_candidates':res,'sitemaps':sitemaps,'routes':872,'indexable':869,'noindex':3,'notices':0,'all_route_indexing_and_alternates_unchanged':True});print('PASS',len(probes),'authored probes;',len(ap),'architecture probes;',len(hits),'display matches;',len(sitemaps),'sitemap pairs')
