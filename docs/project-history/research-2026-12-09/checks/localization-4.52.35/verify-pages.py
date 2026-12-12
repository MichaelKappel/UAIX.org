from pathlib import Path
from lxml import html,etree
import sys,json,subprocess,hashlib,urllib.parse,collections
R=Path(sys.argv[1]);P=Path(sys.argv[2]);D=Path(sys.argv[3]);A=Path(sys.argv[4]);K=R/'docs/project-history/research-2026-12-09/checks';read=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest();norm=lambda t:' '.join(t.split());L=['en-US','zh-CN','fr-FR','es-ES'];base={r['id']:r for r in read(R/'.uaix-runtime/content/en-US/content.json')['records']};recs=read(D/'quality-review.json')['records'];by={(r['id'],r['locale']):r for r in recs};packs={l:read(R/'.uaix-runtime/content/locales'/f'{l}.json')['content'] for l in L[1:]}
def render(root,path):
 p=subprocess.run(['php',str(D/'render.php'),str(root),path],capture_output=True,check=True);assert not p.stderr,p.stderr;h,b=p.stdout.split(b'\n',1);m=json.loads(h);assert m['status']==200,(path,m);return m,b
# Every preexisting translation and canonical English record must remain exact.
C='.uaix-runtime/content';
for fn in ['en-US/content.json','hmc-1/content.json','governance-history/content.json']:
 assert (R/C/fn).read_bytes()==(P/C/fn).read_bytes(),fn
for l in L:
 oldpack=read(P/C/'locales'/f'{l}.json');newpack=read(R/C/'locales'/f'{l}.json');assert {k:v for k,v in oldpack.items() if k!='content'}=={k:v for k,v in newpack.items() if k!='content'};assert all(newpack['content'][k]==v for k,v in oldpack['content'].items());assert set(newpack['content'])-set(oldpack['content'])=={rid for rid,ll in by if ll==l}
for e in recs:
 r=base[e['id']];assert sha(json.dumps(r,ensure_ascii=False,separators=(',',':')).encode())==e['source_record_sha256'];assert sha(r['html'].encode())==e['source_body_sha256']
results=[]
for (rid,l),e in by.items():
 r=base[rid];rec=packs[l][rid];path='/'+l.lower()+'/'+r['path']+'/';m,b=render(R,path);t=html.fromstring(b.decode());assert norm(t.xpath('//h1')[0].text_content())==norm(rec['title']),(l,rid,t.xpath('//h1/text()'),rec['title']);assert rec['title'] in t.xpath('//title/text()')[0];assert norm(t.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," page-subtitle " )]')[0].text_content())==norm(rec['excerpt']);assert rec['excerpt'].startswith(t.xpath('//meta[@name="description"]/@content')[0].rstrip('.')); assert not t.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," uaix-locale-availability-notice ")]');assert not any('noindex' in x for x in t.xpath('//meta[@name="robots"]/@content'));actual=t.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," entry-content ")]')[0];expect=html.fragment_fromstring(rec['content'],create_parent='div');
 # The document renderer adds localized heading permalinks, table captions/row scope, code panels and copy controls; compare actual authored blocks, not the generated accessibility chrome.
 def blocks(x):
  out=[]
  for el in x.xpath('.//p|.//h2|.//li|.//th|.//td'):
   if el.tag=='h2' and el.xpath('./span[@class="entry-heading__text"]'):v=el.xpath('./span[@class="entry-heading__text"]')[0].text_content()
   else:v=el.text_content()
   out.append((el.tag,norm(v)))
  return out
 assert blocks(actual)==blocks(expect),(rid,l,'body block mismatch');assert actual.xpath('.//a[not(@class="entry-heading__permalink")]/@href')==expect.xpath('.//a/@href') and actual.xpath('.//code/text()')==expect.xpath('.//code/text()') and actual.xpath('.//script/text()')==expect.xpath('.//script/text()'),(rid,l,'links/code/digest');
 assert [norm(str(x)) for x in actual.xpath('.//text()[not(ancestor::script) and not(ancestor::code)]') if str(x).lstrip().startswith('{')]==[norm(str(x)) for x in expect.xpath('.//text()[not(ancestor::script) and not(ancestor::code)]') if str(x).lstrip().startswith('{')],(rid,l,'raw digest');assert e['localized_authority_note'] in actual.text_content();assert sha(rec['content'].encode())==e['reviewed_body_sha256'];assert sha((R/'.uaix-runtime/content/runtime'/e['runtime_shard']).read_bytes())==e['runtime_sha256'];assert set(t.xpath('//link[@rel="alternate"]/@hreflang'))==set(L+['x-default']);results.append({'id':rid,'locale':l,'authored_body_blocks_exact':True,'indexable':True,'links_code_digest_preserved':True,'raw_digest_in_source':e['raw_digest_in_source'],'meta_title':t.xpath('//title/text()')[0],'meta_description':t.xpath('//meta[@name="description"]/@content')})
rows=read(A/'routes.json');oldrows=read(P/'docs/project-history/research-2026-12-09/checks/localization-4.52.34/routes.json');assert len(rows)==len(oldrows)==872;old={(r['record'],r['locale']):r for r in oldrows};routes={(r['locale'],r['url']):r for r in rows};indexable=lambda r:not any('noindex' in x for x in r['robots']);assert sum(indexable(r) for r in rows)==847 and sum(r['availability_notice'] for r in rows)==22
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
 _,hb=render(R,'/'+l.lower()+'/sitemap.html');t=html.fromstring(hb.decode());_,ohb=render(P,'/'+l.lower()+'/sitemap.html');ot=html.fromstring(ohb.decode());links=lambda t:{a.get('href'):norm(a.text_content()) for a in t.xpath('//main//a[@href]')};a,o=links(t),links(ot);assert set(a)==set(o);targets={'/'+l.lower()+'/'+base[rid]['path']+'/':packs[l][rid]['title'] for rid,ll in by if ll==l};assert all(a[k]==norm(v) for k,v in targets.items()) and all(a[k]==v for k,v in o.items() if k not in targets);
 for rid,ll in by:
  if ll==l:assert any(norm(a.text_content())==norm(packs[l][rid]['title']) for a in t.xpath('//a[@href=$href]',href='/'+l.lower()+'/'+base[rid]['path']+'/'))
 sitemaps.append({'locale':l,'prior_urls':len(prev),'new_urls':len(new),'added_urls':sorted(new-prev),'removed_urls':[],'xml_alternates_match_actual_html':True,'html_titles_verified':True})
(D/'page-and-sitemap-probes.json').write_text(json.dumps({'page_probes':results,'sitemaps':sitemaps,'route_count':len(rows),'indexable':847,'noindex':25,'notices':22,'exact_authorized_route_delta':True,'all_indexable_alternates_reciprocal':True,'scope':'actual native PHP CLI, not browser or origin'},ensure_ascii=False,indent=2)+'\n');print('PASS',len(results),'full body probes; 4 XML/HTML sitemap pairs; 4 authorized route changes')
