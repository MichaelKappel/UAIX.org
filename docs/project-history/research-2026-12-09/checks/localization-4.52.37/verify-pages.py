"""Native authored-body, proposal chrome, source and exact route delta probes."""
from pathlib import Path
from lxml import html,etree
import sys,json,subprocess,hashlib,urllib.parse,copy
R=Path(sys.argv[1]);P=Path(sys.argv[2]);D=Path(__file__).parent;A=Path(sys.argv[3]);read=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest();compact=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).encode();norm=lambda t:' '.join(t.split());L=['en-US','zh-CN','fr-FR','es-ES'];C='.uaix-runtime/content';promoted=read(D/'quality-review.json')['records'];corrections=read(D/'guide-corrections.json')['records'];recs=promoted+corrections;promoted_keys={(r['id'],r['locale']) for r in promoted};by={(r['id'],r['locale']):r for r in recs};selected={r['id'] for r in promoted};packs={l:read(R/C/'locales'/f'{l}.json')['content'] for l in L};base={}
for fn in ['en-US/content.json','hmc-1/content.json','governance-history/content.json']:
 new=read(R/C/fn);old=read(P/C/fn);expect=copy.deepcopy(old)
 for r in expect['records']:
  if r['id'] in selected and 'native_locale_summaries' in r.get('metadata',{}):del r['metadata']['native_locale_summaries']
 assert new==expect,fn
 base.update({r['id']:r for r in new['records']})
 for e in recs:
  for r in old['records']:
   if r['id']==e['id']:assert sha(compact(r))==e['source_record_sha256'] and sha(r['html'].encode())==e['source_body_sha256']
# All previously reviewed content except the stale staged mission remains exact.
for l in L:
 old=read(P/C/'locales'/f'{l}.json');new=read(R/C/'locales'/f'{l}.json');assert {k:v for k,v in old.items() if k!='content'}=={k:v for k,v in new.items() if k!='content'};assert all(new['content'][k]==v for k,v in old['content'].items() if k not in selected and (k,l) not in by);assert set(new['content'])-set(old['content'])==selected-set(old['content']);assert all(packs['en-US'][rid]['content']==base[rid]['html'] for rid in selected)
def render(root,path):
 p=subprocess.run(['php',str(D/'render.php'),str(root),path],capture_output=True,check=True);assert not p.stderr,p.stderr;h,b=p.stdout.split(b'\n',1);m=json.loads(h);assert m['status']==200,(path,m);return m,b
results=[];display={'fr-FR':'HMC-1, projet 0.1 · Projet proposé — examen public','es-ES':'HMC-1, borrador 0.1 · Borrador propuesto — revisión pública','zh-CN':'HMC-1 草案 0.1 · 提议草案 — 公众审查'}
for (rid,l),e in by.items():
 r=base[rid];rec=packs[l][rid];path='/'+l.lower()+'/'+r['path']+'/';m,b=render(R,path);t=html.fromstring(b.decode());assert norm(t.xpath('//h1')[0].text_content())==norm(rec['title']);assert rec['title'] in t.xpath('//title/text()')[0];assert norm(t.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," page-subtitle ")]')[0].text_content())==norm(rec['excerpt']);desc=t.xpath('//meta[@name="description"]/@content')[0];assert rec['excerpt'].startswith(desc.rstrip('.')) or (rid=='page:ai-memory/uai-files' and desc==read(R/C/'locales'/f'{l}.json')['sourceText']['Public guide to every UAIX .uai memory file, closed required-file-set rules, universal required files, profile-required files, content-triggered required files, out-of-scope handling, and required read order.']),(rid,l,desc);assert not t.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," uaix-locale-availability-notice ")]');assert not any('noindex' in x for x in t.xpath('//meta[@name="robots"]/@content'));actual=t.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," entry-content ")]')[0];expect=html.fragment_fromstring(rec['content'],create_parent='div');
 # Strip only renderer-generated heading chrome, retaining explicit authored IDs.
 for h,eh in zip(actual.xpath('.//h2|.//h3'),expect.xpath('.//h2|.//h3'),strict=True):
  if eh.get('id'):assert h.get('id')==eh.get('id')
  else:h.attrib.pop('id',None)
  link=h.xpath('./a[@class="entry-heading__permalink"]');assert len(link)==1;link[0].drop_tree();span=h.xpath('./span[@class="entry-heading__text"]');assert len(span)==1;span[0].drop_tag()
 # Undo only native code panel wrappers and generated pre IDs; preserve literal contents.
 for panel in actual.xpath('.//div[@class="entry-code-panel"]'):
  pre=panel.xpath('./pre');assert len(pre)==1
  ep=expect.xpath('.//pre')[list(actual.xpath('.//pre')).index(pre[0])]
  assert pre[0].text_content()==ep.text_content();pre[0].attrib.clear();pre[0].attrib.update(ep.attrib)
  for c,ec in zip(pre[0].xpath(".//code"),ep.xpath(".//code"),strict=True):
   if not ec.get("id"):assert c.get("id","").startswith("uaix-code-");c.attrib.pop("id",None)
  parent=panel.getparent();parent.replace(panel,pre[0]);pre[0].tail=panel.tail
 for caption in actual.xpath('.//caption[contains(@class,"uaix-generated-table-caption")]'):caption.drop_tree()
 for a,b in zip(actual.xpath('.//div[@class="uaix-table-scroll"]'),expect.xpath('.//div[@class="uaix-table-scroll"]'),strict=True):
  if not b.get("tabindex"):assert a.get("tabindex")=="0";a.attrib.pop("tabindex",None)
 for a,b in zip(actual.xpath(".//th"),expect.xpath(".//th"),strict=True):
  if not b.get("scope"):assert a.get("scope") in (None,"col","row");a.attrib.pop("scope",None)
 def tree(el):return [(x.tag,dict(x.attrib),norm(x.text or ''),norm(x.tail or '')) for x in el.iterdescendants()]
 assert tree(actual)==tree(expect),(rid,l,'full authored subtree differs',[(i,x,y) for i,(x,y) in enumerate(zip(tree(actual),tree(expect))) if x!=y][:4]);assert actual.xpath('.//a/@href')==expect.xpath('.//a/@href') and actual.xpath('.//code/text()')==expect.xpath('.//code/text()') and actual.xpath('.//script/text()')==expect.xpath('.//script/text()');assert e['localized_authority_note'] in actual.text_content();assert sha(rec['content'].encode())==e['reviewed_body_sha256'];assert sha((R/C/'runtime'/e['runtime_shard']).read_bytes())==e['runtime_sha256'];assert set(t.xpath('//link[@rel="alternate"]/@hreflang'))==set(L+['x-default']);
 if rid.startswith('native:hmc-1:'):
  assert r['metadata']['publication_status']=='PROPOSED' and r['metadata']['draft_version']=='0.1' and display[l] in [norm(x.text_content()) for x in t.xpath('//*[@class="entry-kicker"]')];assert t.xpath('//*[@data-publication="hmc-1"]')
 results.append({'id':rid,'locale':l,'authored_subtree_exact_after_heading_chrome_removal':True,'full_excerpt_exact':True,'meta_description_is_existing_bounded_prefix':rec['excerpt'].startswith(desc.rstrip('.')),'indexable':True,'links_code_digest_preserved':True,'explicit_ids_preserved':e['explicit_ids'],'authority_note_preserved':True,'proposal_chrome_localized':rid.startswith('native:hmc-1:'),'meta_title':t.xpath('//title/text()')[0],'meta_description':desc})
rows=read(A/'routes.json');oldrows=read(P/'docs/project-history/research-2026-12-09/checks/localization-4.52.36/routes.json');assert len(rows)==len(oldrows)==872;old={(r['record'],r['locale']):r for r in oldrows};routes={(r['locale'],r['url']):r for r in rows};indexable=lambda r:not any('noindex' in x for x in r['robots']);assert sum(indexable(r) for r in rows)==869 and sum(r['availability_notice'] for r in rows)==0
for r in rows:
 key=(r['record'],r['locale']);p=old[key];assert all(r[k]==p[k] for k in ['status','lang','content_language','canonical','switcher','noscript_switcher']);
 if key in promoted_keys:assert p['availability_notice'] and not r['availability_notice'] and not indexable(p) and indexable(r)
 else:assert p['availability_notice']==r['availability_notice'] and p['robots']==r['robots']
 if r['record'] not in selected:assert p['alternates']==r['alternates']
 if indexable(r):
  for l,u in r['alternates'].items():
   if l=='x-default':continue
   t=routes[l,urllib.parse.urlsplit(u).path];assert indexable(t) and t['alternates'][r['locale']]=='https://uaix.org'+r['url']
sitemaps=[]
for l in L:
 _,b=render(R,'/'+l.lower()+'/sitemap.xml');_,ob=render(P,'/'+l.lower()+'/sitemap.xml');parse=lambda s:etree.fromstring(s);locs=lambda s:set(parse(s).xpath('//*[local-name()="url"]/*[local-name()="loc"]/text()'));new,prev=locs(b),locs(ob);expected={'https://uaix.org/'+l.lower()+'/'+base[rid]['path']+'/' for (rid,ll) in promoted_keys if ll==l and base[rid].get('sitemap',True)};assert new-prev==expected and not prev-new,(l,len(new-prev),len(prev-new));
 for node in parse(b).xpath('//*[local-name()="url"]'):
  url=node.xpath('./*[local-name()="loc"]/text()')[0];rr=routes.get((l,urllib.parse.urlsplit(url).path));assert rr is not None and indexable(rr);actual={n.get('hreflang'):n.get('href') for n in node.xpath('./*[local-name()="link"]')};assert actual==rr['alternates']
 _,hb=render(R,'/'+l.lower()+'/sitemap.html');t=html.fromstring(hb.decode());_,oldhb=render(P,'/'+l.lower()+'/sitemap.html');ot=html.fromstring(oldhb.decode());
 # HTML sitemap is a navigable inventory, intentionally including notice routes.
 html_links=lambda t:{a.get('href'):norm(a.text_content()) for a in t.xpath('//main//a[@href]')}
 actual_links,old_links=html_links(t),html_links(ot);assert set(actual_links)==set(old_links);targets={'/'+l.lower()+'/'+base[rid]['path']+'/':packs[l][rid]['title'] for rid,ll in by if ll==l and base[rid].get('sitemap',True)};assert all(actual_links[k]==norm(v) for k,v in targets.items());assert all(actual_links[k]==v for k,v in old_links.items() if k not in targets),(l,'unexpected HTML sitemap title delta')
 sitemaps.append({'locale':l,'prior_urls':len(prev),'new_urls':len(new),'added_urls':sorted(new-prev),'removed_urls':[],'xml_alternates_match_actual_html':True,'html_titles_verified':True,'html_link_inventory_unchanged':True,'html_notice_routes_remain_navigable':True,'unrelated_html_titles_unchanged':True})
(D/'page-and-sitemap-probes.json').write_text(json.dumps({'page_probes':results,'sitemaps':sitemaps,'route_count':len(rows),'indexable':869,'noindex':3,'notices':0,'exact_authorized_route_delta':True,'all_indexable_alternates_reciprocal':True,'scope':'actual native PHP CLI, not browser or origin'},ensure_ascii=False,indent=2)+'\n');print('PASS',len(results),'full authored subtree probes; 4 XML/HTML sitemap pairs; 15 authorized indexing changes, 2 corrected indexable guides')
