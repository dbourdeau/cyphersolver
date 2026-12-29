# one polite sequential queue per host
import json,re,time,html,urllib.request,urllib.parse,threading,os,http.cookiejar
L=json.load(open('cat/list.json',encoding='utf8'));O={}
if os.path.exists('cat/got.json'):O=json.load(open('cat/got.json',encoding='utf8'))
def mk():
    o=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()));o.addheaders=[('User-Agent','Mozilla/5.0 (compatible; research script)')];return o
def get(o,u):
    for t in range(2):
        try:return o.open(u,timeout=30).read().decode('utf8','replace')
        except Exception as e:err=str(e);time.sleep(3)
    return 'ERR '+err
def txt(s):return re.sub(r'\s+',' ',html.unescape(re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>',' ',s,flags=re.S))).strip()
def man(host):
    o=mk()
    for s in L:
        if host in s['iiif'] and 'man' not in O.setdefault(str(s['i']),{}):
            r=get(o,s['iiif'])
            try:
                d=json.loads(r);lab=[]
                for st in d.get('structures',[])[:400]:lab.append(str(st.get('label')))
                O[str(s['i'])]['man']=dict(label=d.get('label'),desc=d.get('description'),meta=d.get('metadata'),related=d.get('related'),struct=lab)
            except Exception as e:O[str(s['i'])]['manerr']=r[:150]
            time.sleep(.5)
def bnf():
    o=mk()
    for s in L:
        m=re.search(r'manuscrits, (Latin|NAL) (\S+)$',s['ms'])
        if not m or 'bnf' in O.setdefault(str(s['i']),{}):continue
        q=('Latin ' if m[1]=='Latin' else 'NAL ')+m[2];r=get(o,'https://archivesetmanuscrits.bnf.fr/resultatRechercheSimple.html?'+urllib.parse.urlencode({'TEXTE_LIBRE_INPUT':'"%s"'%q}))
        O[str(s['i'])]['links']=list(dict.fromkeys(re.findall(r'ark:/12148/cc\w+',r)))[:6];O[str(s['i'])]['res']=txt(r)[-2500:];time.sleep(.6)
T=[threading.Thread(target=man,args=(h,)) for h in('gallica.bnf.fr','api.irht.cnrs.fr','digitale-sammlungen','bodleian')]+[threading.Thread(target=bnf)]
[t.start() for t in T];[t.join() for t in T]
json.dump(O,open('cat/got.json','w',encoding='utf8'),ensure_ascii=False)
print('manifests',sum('man' in v for v in O.values()),'errors',[v['manerr'] for v in O.values() if 'manerr' in v][:4]);print('bnf searched',sum('links' in v for v in O.values()),'with links',sum(bool(v.get('links')) for v in O.values()))
