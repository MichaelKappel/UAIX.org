from pathlib import Path
from lxml import html,etree
import sys,json,subprocess,hashlib,urllib.parse,collections
R=Path(sys.argv[1]);P=Path(sys.argv[2]);D=Path(sys.argv[3]);A=Path(sys.argv[4]);K=R/'docs/project-history/research-2026-12-09/checks';read=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest();norm=lambda t:' '.join(t.split());L=['en-US','zh-CN','fr-FR','es-ES'];base={r['id']:r for r in read(R/'.uaix-runtime/content/en-US/content.json')['records']};recs=read(D/'quality-review.json')['records'];by={(r['id'],r['locale']):r for r in recs};packs={l:read(R/'.uaix-runtime/content/locales'/f'{l}.json')['content'] for l in L[1:]}
def render(root,path):
 p=subprocess.run(['php',str(D/'render.php'),str(root),path],capture_output=True,check=True);assert not p.stderr,p.stderr;h,b=p.stdout.split(b'\n',1);m=json.loads(h);assert m['status']==200,(path,m);return m,b
results=[]
# Catalog display text readback and exact machine code inventory.
rendered={}
for l in L:
 texts=[];codes=[];sections=[]
 for rid in sorted({r['id'] for r in recs}):
  _,b=render(R,'/'+l.lower()+'/'+base[rid]['path']+'/');t=html.fromstring(b.decode());ss=t.xpath('//*[contains(@class,"entry-content")]/section[contains(@class,"uai-protocol-surface")]');sections+=ss
  for sec in ss:
   texts.extend(norm(el.text_content()) for el in sec.iterdescendants() if el.tag not in ('script','style','code','pre'))
   codes.extend(c.text_content() for c in sec.xpath('.//code'))
 rendered[l]=(set(texts),codes,len(sections))
dynamic=[]
for l in L[1:]:
 assert rendered[l][1:]==rendered['en-US'][1:]
 active=[r for r in read(D/'quality-review.json')['dynamic_comparisons'] if r['locale']==l and norm(r['source']) in rendered['en-US'][0]]
 missing=[r for r in active if norm(r['translation']) not in rendered[l][0]]
 assert not missing,(l,missing)
 dynamic.append({'locale':l,'exact_display_matches':len(active),'generated_sections':rendered[l][2],'exact_machine_code_literals':len(rendered[l][1])})

for (rid,l),e in by.items():
 r=base[rid];rec=packs[l][rid];path='/'+l.lower()+'/'+r['path']+'/';m,b=render(R,path);t=html.fromstring(b.decode());assert norm(t.xpath('//h1')[0].text_content())==norm(rec['title']),(l,rid,t.xpath('//h1/text()'),rec['title']);assert rec['title'] in t.xpath('//title/text()')[0];assert not t.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," uaix-locale-availability-notice ")]');assert not any('noindex' in x for x in t.xpath('//meta[@name="robots"]/@content'));actual=t.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," entry-content ")]')[0];expect=html.fragment_fromstring(rec['content'],create_parent='div');
 # Shortcode expansions and generated proposal panels are not authored body.
 for el in actual.xpath('./section[contains(@class,"uai-protocol-surface") or contains(@class,"uaix-architecture-proposal-panel")]|./p[@lang="en"]'):
  el.drop_tree()
 for el in expect.xpath('./p'):
  if norm(el.text_content()) in e['shortcodes']:el.drop_tree()
 # The document renderer adds localized heading permalinks, table captions/row scope, code panels and copy controls; compare actual authored blocks, not the generated accessibility chrome.
 def blocks(x):
  out=[]
  for el in x.xpath('.//p|.//h2|.//li|.//th|.//td'):
   if el.tag=='h2' and el.xpath('./span[@class="entry-heading__text"]'):v=el.xpath('./span[@class="entry-heading__text"]')[0].text_content()
   else:v=el.text_content()
   out.append((el.tag,norm(v)))
  return out
 assert e['localized_authority_note'] in actual.text_content();assert blocks(actual)==blocks(expect),(rid,l,'body block mismatch');assert actual.xpath('.//a[not(@class="entry-heading__permalink")]/@href')==expect.xpath('.//a/@href') and actual.xpath('.//code/text()')==expect.xpath('.//code/text()') and actual.xpath('.//script/text()')==expect.xpath('.//script/text()'),(rid,l,'links/code/digest');
 assert [norm(str(x)) for x in actual.xpath('.//text()[not(ancestor::script) and not(ancestor::code)]') if str(x).lstrip().startswith('{')]==[norm(str(x)) for x in expect.xpath('.//text()[not(ancestor::script) and not(ancestor::code)]') if str(x).lstrip().startswith('{')],(rid,l,'raw digest');assert sha(rec['content'].encode())==e['reviewed_body_sha256'];assert sha((R/'.uaix-runtime/content/runtime'/e['runtime_shard']).read_bytes())==e['runtime_sha256'];assert set(t.xpath('//link[@rel="alternate"]/@hreflang'))==set(L+['x-default']);results.append({'id':rid,'locale':l,'authored_body_blocks_exact':True,'indexable':True,'links_code_digest_preserved':True,'shortcodes':e['shortcodes'],'authority_note_preserved':e['localized_authority_note'] in actual.text_content(),'meta_title':t.xpath('//title/text()')[0],'meta_description':t.xpath('//meta[@name="description"]/@content')})
rows=read(A/'routes.json');oldrows=read(P/'docs/project-history/research-2026-12-09/checks/localization-4.52.32/routes.json');assert len(rows)==len(oldrows)==872;old={(r['record'],r['locale']):r for r in oldrows};routes={(r['locale'],r['url']):r for r in rows};indexable=lambda r:not any('noindex' in x for x in r['robots']);assert sum(indexable(r) for r in rows)==831 and sum(r['availability_notice'] for r in rows)==38
for r in rows:
 key=(r['record'],r['locale']);p=old[key];assert all(r[k]==p[k] for k in ['status','lang','content_language','canonical','switcher','noscript_switcher']);
 if key in by:assert p['availability_notice'] and not r['availability_notice'] and not indexable(p) and indexable(r)
 else:assert p['availability_notice']==r['availability_notice'] and p['robots']==r['robots']
 if r['record'] not in {x[0] for x in by}:assert p['alternates']==r['alternates']
 if indexable(r):
  for l,u in r['alternates'].items():
   if l=='x-default':continue
   t=routes[l,urllib.parse.urlsplit(u).path];assert indexable(t) and t['alternates'][r['locale']]=='https://uaix.org'+r['url']
sitemaps=[]
for l in L:
 _,b=render(R,'/'+l.lower()+'/sitemap.xml');_,ob=render(P,'/'+l.lower()+'/sitemap.xml');parse=lambda s:etree.fromstring(s);locs=lambda s:set(parse(s).xpath('//*[local-name()="url"]/*[local-name()="loc"]/text()'));new,prev=locs(b),locs(ob);expected={'https://uaix.org/'+l.lower()+'/'+base[rid]['path']+'/' for (rid,ll) in by if ll==l};assert new-prev==expected and not prev-new,(l,len(new-prev),len(prev-new));
 for node in parse(b).xpath('//*[local-name()="url"]'):
  url=node.xpath('./*[local-name()="loc"]/text()')[0];rr=routes.get((l,urllib.parse.urlsplit(url).path));assert rr is not None and indexable(rr),(l,url);actual={n.get('hreflang'):n.get('href') for n in node.xpath('./*[local-name()="link"]')};assert actual==rr['alternates'],(url,actual,rr['alternates'])
 _,hb=render(R,'/'+l.lower()+'/sitemap.html');t=html.fromstring(hb.decode());
 for rid,ll in by:
  if ll==l:assert any(norm(a.text_content())==norm(packs[l][rid]['title']) for a in t.xpath('//a[@href=$href]',href='/'+l.lower()+'/'+base[rid]['path']+'/'))
 sitemaps.append({'locale':l,'prior_urls':len(prev),'new_urls':len(new),'added_urls':sorted(new-prev),'removed_urls':[],'xml_alternates_match_actual_html':True,'html_titles_verified':True})
(D/'page-and-sitemap-probes.json').write_text(json.dumps({'page_probes':results,'dynamic_catalog_probes':dynamic,'sitemaps':sitemaps,'route_count':len(rows),'indexable':831,'noindex':41,'notices':38,'exact_authorized_route_delta':True,'all_indexable_alternates_reciprocal':True,'scope':'actual native PHP CLI, not browser or origin'},ensure_ascii=False,indent=2)+'\n');print('PASS',len(results),'full body probes; 4 XML/HTML sitemap pairs; 12 authorized route changes')
