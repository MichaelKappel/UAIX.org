import pathlib,json,subprocess,re,concurrent.futures,collections,time
from lxml import html
import sys
R=pathlib.Path(sys.argv[1]); D=pathlib.Path(sys.argv[2]); D.mkdir(exist_ok=True); P=R/'.uaix-runtime/content'; L=['en-US','zh-CN','fr-FR','es-ES']
records=json.loads((P/'en-US/content.json').read_text())['records']; statuses=json.loads((P/'locales/record-status.json').read_text())['records']
base_count=len(records)
for extra in ('hmc-1','governance-history'): records.extend(json.loads((P/extra/'content.json').read_text())['records'])
records.append({'id':'native:architecture-proposals','path':'specification/architecture-proposals'})
assert len(records)==len({r['path'] for r in records})
def norm(s):return ' '.join(s.split())
def render(arg):
    loc,r=arg; path='/'+loc.lower()+'/'+(r['path']+'/' if r['path'] else ''); out={'locale':loc,'record':r['id'],'url':path,'ledger_status':statuses.get(r['id'],{}).get(loc,{}).get('status')}
    try:
        p=subprocess.run(['php',str(pathlib.Path(__file__).with_name('render.php')),str(R),path],capture_output=True,timeout=30)
        h,body=p.stdout.split(b'\n',1); m=json.loads(h); out['status']=m['status']; out['redirect']=m['headers'].get('Location'); out['error']=p.stderr.decode(errors='replace')[:300] or None
        if out['status']!=200:return out
        t=html.fromstring(body.decode('utf-8'))
        out['lang']=t.get('lang'); out['content_language']=m['headers'].get('Content-Language'); out['charset_utf8']='charset=UTF-8' in m['headers'].get('Content-Type',''); out['noscript_switcher']=t.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," site-header__locale-switcher ")]//noscript/a/@href'); out['canonical']=t.xpath('//link[@rel="canonical"]/@href'); out['alternates']={x.get('hreflang'):x.get('href') for x in t.xpath('//link[@rel="alternate"][@hreflang]')}; out['robots']=t.xpath('//meta[@name="robots"]/@content'); out['availability_notice']=bool(t.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," uaix-locale-availability-notice ")]')); out['switcher']=t.xpath('//select[@id="uaix-locale-switcher"]/option/@value'); out['search_placeholder']=t.xpath('//input[@name="s"]/@placeholder')[:1]; out['switcher_label']=[norm(x.text_content()) for x in t.xpath('//label[@for="uaix-locale-switcher"]')]
        root=t.xpath('//main'); main=root[0] if root else t; texts=[]
        for el in main.xpath('.//text()[normalize-space()]'):
            parent=el.getparent()
            if parent is None:continue
            if any(x.tag in {'script','style','code','pre','template','svg','noscript'} or (x.get('lang') and x.get('lang').split('-')[0]!=loc.split('-')[0]) or x.get('hidden') is not None for x in [parent,*parent.iterancestors()]):continue
            v=norm(str(el));
            if len(v)>=35 and len(v.split())>=6 and re.search('[A-Za-z]',v):texts.append(v)
        out['_texts']=list(set(texts))
        text_all=' '.join(t.xpath('//body//text()[not(ancestor::script) and not(ancestor::style) and not(ancestor::code) and not(ancestor::pre)]'))
        out['known_corruption_present']=[x for x in ['特工安全带指南','研究线束','编码剂指南','领养套件','r?ponse','g?n?ratifs','Optimizaci?n'] if x in text_all];out['replacement_character_count']=text_all.count('\ufffd');out['embedded_question_mark_words']=sorted(set(re.findall(r'[^\W\d_]+(?:\?[^\W\d_]+)+',text_all,re.UNICODE)))[:40]
        if r['path'] in ['','get-started','tools/ai-memory-setup-url-builder','tools/ai-memory-package-wizard','tools/validator','about/contact-and-review','ai-ready-web']:
            (D/(loc+'-'+(r['path'].replace('/','-') or 'home')+'.html')).write_bytes(body)
    except Exception as e:out['exception']=str(e)
    return out
args=[(loc,r) for loc in L for r in records];start=time.monotonic();rows=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    for i,o in enumerate(ex.map(render,args)):
        rows.append(o)
        if (i+1)%100==0:print(i+1,'/',len(args),'elapsed',round(time.monotonic()-start,1),flush=True)
english={r['record']:set(r.get('_texts',[])) for r in rows if r['locale']=='en-US'}
for r in rows:
    if r['locale']!='en-US':r['matching_english_main_text_candidates']=sorted(set(r.get('_texts',[])) & english.get(r['record'],set()))
    r.pop('_texts',None)
for r in rows:
    r['canonical_ok']=r.get('canonical')==['https://uaix.org'+r['url']];r['switcher_ok']=r.get('switcher')==['/'+l.lower()+'/'+r['url'].split('/',2)[2] for l in L];r['noscript_switcher_ok']=r.get('noscript_switcher')==r.get('switcher');r['notice_noindex']=not r.get('availability_notice') or any('noindex' in x for x in r.get('robots',[]))
(D/'routes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
for loc in L:
    group=[r for r in rows if r['locale']==loc];print(loc,'status',collections.Counter(r.get('status') for r in group),'notices',sum(r.get('availability_notice',False) for r in group),'lang errors',sum(r.get('status')==200 and r.get('lang')!=loc for r in group),'English candidates',sum(bool(r.get('matching_english_main_text_candidates')) for r in group),'errors',sum(bool(r.get('exception') or r.get('error')) for r in group),flush=True)

summary={}
for loc in L:
    group=[r for r in rows if r['locale']==loc];summary[loc]={'routes':len(group),'status':dict(collections.Counter(str(r.get('status')) for r in group)),'notices':sum(r.get('availability_notice',False) for r in group),'base_notices':sum(r.get('availability_notice',False) for r in group[:base_count]),'canonical_failures':sum(not r['canonical_ok'] for r in group),'switcher_failures':sum(not r['switcher_ok'] for r in group),'noscript_switcher_failures':sum(not r['noscript_switcher_ok'] for r in group),'language_failures':sum(r.get('lang')!=loc or r.get('content_language')!=loc for r in group),'errors':sum(bool(r.get('exception') or r.get('error')) for r in group),'notice_indexability_failures':sum(not r['notice_noindex'] for r in group),'english_candidate_routes':sum(bool(r.get('matching_english_main_text_candidates')) for r in group),'known_corruption_routes':sum(bool(r.get('known_corruption_present')) for r in group),'replacement_character_routes':sum(bool(r.get('replacement_character_count')) for r in group)}
(D/'summary.json').write_text(json.dumps({'base_records':base_count,'total_records':len(records),'summary':summary},indent=2)+'\n');print(json.dumps(summary,indent=2),flush=True)
