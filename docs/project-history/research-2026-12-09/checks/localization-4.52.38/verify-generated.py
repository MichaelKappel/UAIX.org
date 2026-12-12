from pathlib import Path
from lxml import html
import sys,subprocess,json,re,urllib.parse
R=Path(sys.argv[1]);P=Path(sys.argv[2]);D=Path(__file__).parent;read=lambda p:json.loads(p.read_text());norm=lambda s:' '.join(s.split());rows=read(D/'routes.json');rr={(r['record'],r['locale']):r for r in rows};c=read(D/'parent-candidates.json');keys={x['source']:x for x in read(D/'reviewed-display-segments.json')};targets={(rid,l) for item in c if item['source'] in keys for rid,l in item['routes']};hmc={'page:specification','page:specification/uai-1','page:guides/agent-communication-operating-model'};L=['fr-FR','es-ES','zh-CN'];targets|={(r,l) for r in hmc for l in L};res=[];fragment_changes=[]
def render(root,path):
 p=subprocess.run(['php',str(D/'render.php'),str(root),path],capture_output=True,check=True);assert not p.stderr;h,b=p.stdout.split(b'\n',1);assert json.loads(h)['status']==200;return html.fromstring(b.decode())
def sig(t):
 m=t.xpath('//main')[0];return {'links':m.xpath('.//a[@href and not(contains(@class,"entry-heading__permalink"))]/@href'),'codes':[x.text_content() for x in m.xpath('.//code')],'scripts':m.xpath('.//script/text()'),'form_values':m.xpath('.//input/@value|.//option/@value')}
for rid,l in sorted(targets):
 path=rr[rid,l]['url'];a=render(R,path);b=render(P,path);x,y=sig(a),sig(b);assert all(x[k]==y[k] for k in x if k!='links'),(rid,l,[k for k in x if x[k]!=y[k]]);assert len(x['links'])==len(y['links']);
 for new,old in zip(x['links'],y['links'],strict=True):
  if new!=old:
   assert new.startswith('#') and old.startswith('#') and a.xpath('//*[@id=$id]',id=urllib.parse.unquote(new[1:])) and b.xpath('//*[@id=$id]',id=urllib.parse.unquote(old[1:])),(rid,l,new,old);fragment_changes.append({'record':rid,'locale':l,'old':old,'new':new})
 res.append({'record':rid,'locale':l,'links':len(x['links']),'code_literals':len(x['codes']),'machine_scripts':len(x['scripts']),'form_values':len(x['form_values'])})
 if rid in hmc:
  link=a.xpath('//main//a[@href="/en-us/human-machine-communication/" and @hreflang="en"]');assert len(link)==1;assert norm(link[0].text_content())==keys['Human–Machine Communication: HMC-1 (English proposed draft)'][l] and keys['Separate human communication principles; stable UAI-1 remains unchanged.'][l] in norm(link[0].getparent().text_content())
# Existing proposal summary panels must remain intact (English target and proposal status).
for l in L:
 for rid in hmc:
  path=rr[rid,l]['url'];a=render(R,path);b=render(P,path);q='//*[contains(concat(" ",normalize-space(@class)," ")," uaix-architecture-proposal-panel ")]';assert [norm(x.text_content()) for x in a.xpath(q)]==[norm(x.text_content()) for x in b.xpath(q)]
assert not fragment_changes,fragment_changes
(D/'generated-machine-probes.json').write_text(json.dumps({'routes':res,'count':len(res),'totals':{k:sum(x[k] for x in res) for k in ['links','code_literals','machine_scripts','form_values']},'hmc_referrals':9,'generated_fragment_changes':fragment_changes,'architecture_summary_panels_unchanged_on_hmc_related_routes':True},ensure_ascii=False,indent=2)+'\n');print('PASS',len(res),'generated machine probes')
