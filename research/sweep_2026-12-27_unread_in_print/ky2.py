import csv,re
csv.field_size_limit(10**8)
def load(f):
    raw=open(f,encoding='utf-8-sig',errors='replace').read()
    d=';' if raw[:3000].count(';')>raw[:3000].count(',') else ','
    return list(csv.DictReader(raw.splitlines(True),delimiter=d))
M=load('csv/Kyprianos_Manuscripts_24.07.2026.csv'); T=load('csv/Kyprianos_Texts_24.07.2026.csv')
rx=re.compile(r'(?i)cipher|cryptogr|encod|undeciph|unidentified script|secret')
for R,keys in ((M,('identifier','clm_id','Sigla','contents','date earliest','date latest','scripts','Notes/discussion','pages columns notes','State of Edition','collection image link','Bibliography_Edition')),(T,None)):
    for r in R:
        v={k:x for k,x in r.items() if isinstance(x,str) and rx.search(x) and k not in('Bibliography_general','Bibliography_translation')}
        if v:
            ks=keys or [k for k in r if k and k.lower() in('identifier','title','sigla','manuscript','text_id','clm_id')]
            print('*',' ¦ '.join(f'{k}={(r.get(k) or "")[:260]}' for k in ks).replace('\n',' '))
            for k,x in v.items():
                if keys is None or k not in keys: 
                    m=rx.search(x); print('     >',k,':',x[max(0,m.start()-250):m.start()+350].replace('\n',' '))
print(list(T[0].keys()))
