"""Exploration only: the Genoa 1577 table on image 1 of both letters. Decoder dG from targets/sfondrato1582/scripts/core.py."""
import sys,json; sys.path.insert(0,__file__.rsplit('/',1)[0])
import lib; from lib import *
src=(H/'depot/core_sfondrato.py').read_text(encoding='utf-8'); a=src.index("J=json.load"); b=src.index("# --- clé Cg.12"); 
ns=dict(re=re,json=json,H=H); exec(src[a:b].replace("depot/key_donjuan.json","depot/key_donjuan.json"),ns)
model()
for f in ('A01','B01'):
    R=rows(H/f'copies/exploration/{f}.txt'); o=[];cur='';n=v=0
    for _,ts in R:
        for t in ts:
            x=ns['dG']((t or '#').replace('*','¨').replace(',','').replace(';',''),ns['KG']); n+=1; v+=x is not None
            if x is None: o.append(cur); cur=''
            else: cur+=x
    o.append(cur); s,l=score([x for x in o if x]); k,_=score(segs(R,K0)); print(f,'Genoa 1577: valued',v,'/',n,'score',round(s,3),'| Cg.12 published:',round(k,3))
