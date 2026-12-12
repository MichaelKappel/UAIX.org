from pathlib import Path
import json,hashlib,re,sys
from lxml import html,etree
R=Path(sys.argv[1]);T=Path(sys.argv[2]);O=Path(sys.argv[3]);P=R/'.uaix-runtime/content';Q=P/'runtime';L=['zh-CN','fr-FR','es-ES']
sha=lambda b:hashlib.sha256(b).hexdigest();sf=lambda p:sha(p.read_bytes());read=lambda p:json.loads(p.read_text());compact=lambda j:json.dumps(j,ensure_ascii=False,separators=(',',':')).encode();cb=lambda j:compact(j)+b'\n';pretty=lambda p,j:p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
M=read(Q/'manifest.json');assert M['managed_file_count']==len(M['files'])==874;assert all(sf(Q/p)==e['sha256'] and (Q/p).stat().st_size==e['bytes'] for p,e in M['files'].items());base={r['id']:r for r in read(P/'en-US/content.json')['records']};status=read(P/'locales/record-status.json');statushash=sf(P/'locales/record-status.json');entries={}
for block in T.read_text().split('@@ ')[1:]:
 lines=block.strip().splitlines();slug,l=lines.pop(0).split();rid='post:uaix-'+slug;assert (rid,l) not in entries and l in L and status['records'][rid][l]['status']=='availability_notice';title,excerpt,*translated=lines;r=base[rid];doc=html.fragment_fromstring(r['html'],create_parent='div');nodes=doc.xpath('.//p|.//h2|.//li');assert len(nodes)==len(translated),(rid,l,len(nodes),len(translated));old_signature=[(x.tag,dict(x.attrib)) for x in doc.iterdescendants()];old_code=doc.xpath('.//code/text()');old_links=doc.xpath('.//a/@href');source_texts=[x.text_content() for x in nodes];
 for node,text in zip(nodes,translated):
  assert text and '\ufffd' not in text and text!=node.text_content();parts=re.split(r'\{([^{}]+)\}',text);children=list(node);assert len(parts)==2*len(children)+1,(rid,l,node.text_content(),text);node.text=parts[0]
  for i,c in enumerate(children):
   assert c.tag in ['a','code','strong']
   if len(c):
    assert c.tag=='a' and len(c)==1 and c[0].tag=='code' and c.text_content()==parts[i*2+1]
   else:
    if c.tag=='code':assert c.text==parts[i*2+1]
    c.text=parts[i*2+1]
   c.tail=parts[i*2+2]
 body=''.join(etree.tostring(x,encoding='unicode',method='html') for x in doc);v=html.fragment_fromstring(body,create_parent='div');assert [(x.tag,dict(x.attrib)) for x in v.iterdescendants()]==old_signature and v.xpath('.//code/text()')==old_code and v.xpath('.//a/@href')==old_links
 assert len(v.xpath('.//p|.//h2|.//li'))==len(source_texts)
 rec={'type':'post','title':title,'excerpt':excerpt,'content':body,'uri':r['path']};entries[rid,l]=(rec,{'id':rid,'locale':l,'source_record_sha256':sha(compact(r)),'source_title':r['title'],'source_excerpt':r['excerpt'],'source_body_sha256':sha(r['html'].encode()),'translated_title':title,'translated_excerpt':excerpt,'translated_body_sha256':sha(body.encode()),'body_blocks':len(nodes),'anchors':len(old_links),'code_literals':len(old_code),'status':'availability_notice','review':'contextual AI draft checked against source blocks; independent language review not performed; no eligibility change','source_link_policy':'preserve exact original English evidence targets and technical paths'})
assert len(entries)==24 and len({r for r,l in entries})==8
results=[]
for l in L:
 p=P/'locales'/f'{l}.json';s=read(p);ip=Q/'locales'/l/'index.json';ix=read(ip);a=ix['payload'];assert sha(compact(a))==ix['payload_sha256'] and a['source']['sha256']==sf(p)==M['source']['locales'][l]['sha256'];pack=read(Q/a['pack']['file']);assert pack=={k:v for k,v in s.items() if k!='content'}
 for (rid,loc),(rec,e) in entries.items():
  if loc!=l:continue
  assert rid not in s['content'] and a['records'][rid]=={'status':'availability_notice'}
  s['content'][rid]=rec;b=cb({'id':rid,'record':rec});h=sha(b);rel=f'locales/{l}/records/{h}.json';assert not (Q/rel).exists();(Q/rel).write_bytes(b);meta={'sha256':h,'bytes':len(b)};M['files'][rel]=meta;a['records'][rid]={'status':'availability_notice','file':rel,**meta};e['runtime_shard']=rel;e['runtime_sha256']=h;results.append(e)
 pretty(p,s);a['source'].update(sha256=sf(p),bytes=p.stat().st_size);a['content_record_count']=sum('file' in x for x in a['records'].values());ix['payload_sha256']=sha(compact(a));ip.write_bytes(cb(ix));M['files'][ip.relative_to(Q).as_posix()]={'sha256':sf(ip),'bytes':ip.stat().st_size};M['source']['locales'][l].update(sha256=sf(p),bytes=p.stat().st_size)
M['managed_file_count']=len(M['files']);M['files']=dict(sorted(M['files'].items()));(Q/'manifest.json').write_bytes(cb(M));assert M['managed_file_count']==898;assert sf(P/'locales/record-status.json')==statushash;assert set(M['files'])=={p.relative_to(Q).as_posix() for p in Q.rglob('*.json') if p!=Q/'manifest.json'};assert all(sf(Q/p)==e['sha256'] and (Q/p).stat().st_size==e['bytes'] for p,e in M['files'].items());pretty(O,{'source_record_status_sha256':statushash,'records':results,'full_draft_bodies':len(results),'source_articles':8,'body_blocks':sum(x['body_blocks'] for x in results),'links_preserved':sum(x['anchors'] for x in results),'code_literals_preserved':sum(x['code_literals'] for x in results),'managed_file_count':898});print('24 drafted full bodies,',sum(x['body_blocks'] for x in results),'body blocks,',sum(x['anchors'] for x in results),'links,',sum(x['code_literals'] for x in results),'code literals, 898 managed files')
