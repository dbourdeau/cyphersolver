"""Archives et manuscrits term search that reads every hit (the harness adapter bnf_am.py keeps one per heading). Hebrew rows are kept."""
import sys,re,json,os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'..','harness'))
from adapters import bnf_am as b
from adapters.base import Fetcher
OUT=os.path.join(HERE,'term_hits.json')
T=['crypté','cryptée','cryptés','codé hébreu','hébreu chiffrée','écriture secrète','caractères secrets','alphabets','écriture inconnue','caractères magiques','écriture énigmatique','écriture mystérieuse','noms des anges','amulettes hébreu','caractères angéliques','écriture angélique','alphabet angélique','charactères hébreu','anagramme hébreu','permutation des lettres','substitution de lettres','lettres inversées hébreu','écriture en miroir','indéchiffrable','indéchiffrables','non déchiffré','langue inconnue','sceaux anges','talismans hébreu','hébreu nom du copiste acrostiche','hébreu sténographie','signes magiques','cryptogrammes','chiffrée']
f=Fetcher('bnf_am',delay=2.5); s=b.Session(f); out={}; tot={}
for t in T:
    arks=set(); p=1; n=0
    while p<=3:
        h=s.search(t,p); m=re.search(r'(\d[\d\s]*)\s*r[ée]sultats?',h); n=int(m.group(1).replace(' ','')) if m else 0
        L=h.split('class="listeTypeItem"',1)[-1]; before=len(arks)
        for m in re.finditer(r'href="\.?/?(ark:/12148/[^"]+)"[^>]*>(.*?)</a>',L,re.S):
            x=b._clean(m.group(2))
            if not x: continue
            arks.add(m.group(1))
            if re.search(r'H[ée]breu \d|Samaritain \d|h[ée]breu|juda|juif|juiv',x): 
                e=out.setdefault(m.group(1),{'label':x[:160],'terms':[]}); 
                if t not in e['terms']: e['terms'].append(t)
        if len(arks)==before or len(arks)>=n: break
        p+=1
    tot[t]=(n,len(arks)); print(t,n,len(arks),len(out),flush=True)
    json.dump({'totals':tot,'hits':out},open(OUT,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
