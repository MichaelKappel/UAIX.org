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
 oldpack=read(P/C/'locales'/f'{l}.json');newpack=read(R/C/'locales'/f'{l}.json');assert {k:v for k,v in oldpack.items() if k not in ('content','sourceText')}=={k:v for k,v in newpack.items() if k not in ('content','sourceText')};changes=next(x['changes'] for x in read(D/'dynamic-review.json')['locales'] if x['locale']==l);assert {k:(oldpack['sourceText'].get(k),v) for k,v in newpack['sourceText'].items() if oldpack['sourceText'].get(k)!=v}=={k:(v['before'],v['after']) for k,v in changes.items()};assert set(oldpack['sourceText'])<=set(newpack['sourceText']);assert all(newpack['content'][k]==v for k,v in oldpack['content'].items() if (k,l) not in by);assert set(newpack['content'])-set(oldpack['content'])=={rid for rid,ll in by if ll==l and rid not in oldpack['content']}
for e in recs:
 r=base[e['id']];assert sha(json.dumps(r,ensure_ascii=False,separators=(',',':')).encode())==e['source_record_sha256'];assert sha(r['html'].encode())==e['source_body_sha256']
results=[]
for (rid,l),e in by.items():
 r=base[rid];rec=packs[l][rid];path='/'+l.lower()+'/'+r['path']+'/';m,b=render(R,path);t=html.fromstring(b.decode());assert norm(t.xpath('//h1')[0].text_content())==norm(rec['title']),(l,rid,t.xpath('//h1/text()'),rec['title']);assert rec['title'] in t.xpath('//title/text()')[0];assert norm(t.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," page-subtitle " )]')[0].text_content())==norm(rec['excerpt']);desc=t.xpath('//meta[@name="description"]/@content')[0]; assert rec['excerpt'].startswith(desc.rstrip('.')) or (rid=='page:ai-memory/uai-files' and desc==read(R/C/'locales'/f'{l}.json')['sourceText']['Public guide to every UAIX .uai memory file, closed required-file-set rules, universal required files, profile-required files, content-triggered required files, out-of-scope handling, and required read order.']),(rid,l,desc); assert not t.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," uaix-locale-availability-notice ")]');assert not any('noindex' in x for x in t.xpath('//meta[@name="robots"]/@content'));actual=t.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," entry-content ")]')[0];expect=html.fragment_fromstring(rec['content'],create_parent='div');
 # Remove only the native protocol shortcode sections, not authored content.
 if rid=='page:specification/uai-1':
  _,pb=render(P,'/en-us/specification/uai-1/');pt=html.fromstring(pb.decode());sections=lambda x:x.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," entry-content ")]/section[contains(@class,"uai-protocol-surface")]');ns,os=sections(t),sections(pt);assert len(ns)==len(os)==3
  for n,o in zip(ns,os):
   assert n.xpath('.//code/text()')==o.xpath('.//code/text()') and n.xpath('.//a[not(contains(@href,"#"))]/@href')==[x.replace('/en-us/','/'+l.lower()+'/') for x in o.xpath('.//a[not(contains(@href,"#"))]/@href')],(l,'generated code/links')
   for href in n.xpath('.//a[contains(@href,"#")]/@href'):assert n.xpath('.//*[@id=$id]',id=urllib.parse.unquote(href.split('#')[1]))
  dk=read(D/'dynamic-keys.json');rows2={int(a):[b,c,d] for a,b,c,d in (x.split('\t') for x in (D/'dynamic.tsv').read_text().splitlines())};textnodes=lambda sections:[norm(str(v)) for x in sections for v in x.xpath('.//text()[not(ancestor::code) and not(ancestor::a[@class="entry-heading__permalink"])]') if norm(str(v)) and norm(str(v))!='#'];expected=[((': ' if k.startswith(': ') else '')+rows2[i if i!=3 else 1][['fr-FR','es-ES','zh-CN'].index(l)]) if i in rows2 or i==3 else k for i,k in enumerate(dk)];assert textnodes(ns)==expected,(l,[(i,a,b) for i,(a,b) in enumerate(zip(textnodes(ns),expected)) if a!=b][:10],len(textnodes(ns)))
  actual_generated=actual.xpath('./section[contains(@class,"uai-protocol-surface") or contains(@class,"uaix-architecture-proposal-panel")]|./p[@lang="en"]')
  for el in actual_generated:el.drop_tree()
 # The document renderer adds localized heading permalinks, table captions/row scope, code panels and copy controls; compare actual authored blocks, not the generated accessibility chrome.
 def blocks(x):
  out=[]
  for el in x.xpath('.//p|.//h2|.//h3|.//li|.//th|.//td'):
   if el.tag in ('h2','h3') and el.xpath('./span[@class="entry-heading__text"]'):v=el.xpath('./span[@class="entry-heading__text"]')[0].text_content()
   else:v=el.text_content()
   out.append((el.tag,norm(v)))
  return out
 assert blocks(actual)==blocks(expect),(rid,l,'body block mismatch',[(i,x,y) for i,(x,y) in enumerate(zip(blocks(actual),blocks(expect))) if x!=y][:8],len(blocks(actual)),len(blocks(expect)));assert actual.xpath('.//a[not(@class="entry-heading__permalink")]/@href')==expect.xpath('.//a/@href') and actual.xpath('.//code/text()')==expect.xpath('.//code/text()') and actual.xpath('.//script/text()')==expect.xpath('.//script/text()'),(rid,l,'links/code/digest');
 assert [norm(str(x)) for x in actual.xpath('.//text()[not(ancestor::script) and not(ancestor::code)]') if str(x).lstrip().startswith('{')]==[norm(str(x)) for x in expect.xpath('.//text()[not(ancestor::script) and not(ancestor::code)]') if str(x).lstrip().startswith('{')],(rid,l,'raw digest');assert e['localized_authority_note'] in actual.text_content();assert sha(rec['content'].encode())==e['reviewed_body_sha256'];assert sha((R/'.uaix-runtime/content/runtime'/e['runtime_shard']).read_bytes())==e['runtime_sha256'];assert set(t.xpath('//link[@rel="alternate"]/@hreflang'))==set(L+['x-default']);results.append({'id':rid,'locale':l,'authored_body_blocks_exact':True,'indexable':True,'links_code_digest_preserved':True,'raw_digest_in_source':e['raw_digest_in_source'],'generated_protocol_panels_exact_display_and_machine_codes':rid=='page:specification/uai-1','meta_title':t.xpath('//title/text()')[0],'meta_description':t.xpath('//meta[@name="description"]/@content')})
rows=read(A/'routes.json');oldrows=read(P/'docs/project-history/research-2026-12-09/checks/localization-4.52.35/routes.json');assert len(rows)==len(oldrows)==872;old={(r['record'],r['locale']):r for r in oldrows};routes={(r['locale'],r['url']):r for r in rows};indexable=lambda r:not any('noindex' in x for x in r['robots']);assert sum(indexable(r) for r in rows)==854 and sum(r['availability_notice'] for r in rows)==15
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
 _,hb=render(R,'/'+l.lower()+'/sitemap.html');t=html.fromstring(hb.decode());_,ohb=render(P,'/'+l.lower()+'/sitemap.html');ot=html.fromstring(ohb.decode());links=lambda t:{a.get('href'):norm(a.text_content()) for a in t.xpath('//main//a[@href]')};a,o=links(t),links(ot);assert set(a)==set(o);targets={'/'+l.lower()+'/'+base[rid]['path']+'/':packs[l][rid]['title'] for rid,ll in by if ll==l};shared_title='/'+l.lower()+'/specification/standards-fit/'; reviewed_title=read(R/C/'locales'/f'{l}.json')['sourceText']['Standards Fit']; assert all(a[k]==norm(v) for k,v in targets.items()) and all(a[k]==v or (k==shared_title and a[k]==reviewed_title) for k,v in o.items() if k not in targets),(l,[(k,a[k],v) for k,v in targets.items() if a[k]!=norm(v)],[(k,a[k],v) for k,v in o.items() if k not in targets and a[k]!=v]);
 for rid,ll in by:
  if ll==l:assert any(norm(a.text_content())==norm(packs[l][rid]['title']) for a in t.xpath('//a[@href=$href]',href='/'+l.lower()+'/'+base[rid]['path']+'/'))
 sitemaps.append({'locale':l,'prior_urls':len(prev),'new_urls':len(new),'added_urls':sorted(new-prev),'removed_urls':[],'xml_alternates_match_actual_html':True,'html_titles_verified':True,'shared_title_corrections':[{'path':k,'prior':v,'current':a[k]} for k,v in o.items() if k not in targets and a[k]!=v]})
(D/'page-and-sitemap-probes.json').write_text(json.dumps({'page_probes':results,'sitemaps':sitemaps,'route_count':len(rows),'indexable':854,'noindex':18,'notices':15,'exact_authorized_route_delta':True,'all_indexable_alternates_reciprocal':True,'scope':'actual native PHP CLI, not browser or origin'},ensure_ascii=False,indent=2)+'\n');print('PASS',len(results),'full body probes; 4 XML/HTML sitemap pairs; 7 authorized route changes')
