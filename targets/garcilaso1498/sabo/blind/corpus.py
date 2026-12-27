#!/usr/bin/env python3
# Builds the old Spanish language model text from diplomatic plain texts already on disk (crowd repository), sister folders of 1495-98 excluded.
import os,re,sys,unicodedata,collections
R='/tmp/crowdscan/repo/targets'
EX=re.compile('garcilaso|claver|juanmanuel|puebla')
ES=set('que de la el los las en y a por con para se su sus del al no lo le me mi es ha he sy si como mas muy todo esta este esto porque vuestra merced nuestro rey dize aqui ser fue son han dicho una un nos'.split())
OT=set('the of and is in to by for with this that key sign line che di il per della et les des du le est und der die not from as it are was read o on be'.split())
EN=set('the of and is to by for with this that sign line key from che della und der les des est read not cipher clear was'.split())
ST=set('el los muy y con porque del ha las es pero dicho sin mas esta este han fue hazer vuestra nuestro aqui dize'.split())
BAD=set('le et des du il della che les au sur dans non ma ed gli una uno um nao com ao os do da dos'.split())
seen=set();out=[];cnt=collections.Counter()
def nrm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('ñ','n').replace('ç','c'))
    return ''.join(c for c in s if not unicodedata.combining(c))
for d in sorted(os.listdir(R)):
    if EX.search(d) or not re.search(r'(14[5-9]|15|16[0-3])\d',d) and d!='lopehurtado': continue
    for r,_,fs in os.walk(os.path.join(R,d)):
        for f in fs:
            p=os.path.join(r,f)
            if not f.endswith(('.txt','.md','.tsv')) or os.path.getsize(p)>700000 or re.search(r'cipher|sign|token|_en|decode|build|_v\d',f): continue
            for l in open(p,encoding='utf8',errors='replace'):
                if any(ch in l for ch in '{}|=<>`'): continue
                l=re.sub(r'\[[^\]]*\]|\([^)]*\)',' ',l)
                w=re.findall('[a-z]+',nrm(l))
                if len(w)<8: continue
                e=sum(x in ES for x in w)/len(w); o=sum(x in EN for x in w)/len(w)
                if sum(x in ST for x in w)<2: continue
                if e<.33 or o>.0 or sum(x in BAD for x in w)>1 or sum(len(x)==1 for x in w)/len(w)>.2: continue
                t=' '.join(w)
                k=''.join(w)[:60]
                if k in seen: continue
                seen.add(k); out.append(t); cnt[d]+=len(t)
open(sys.argv[1],'w').write('\n'.join(out))
print(sum(cnt.values()),cnt.most_common(40))
