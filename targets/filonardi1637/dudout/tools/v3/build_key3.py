# Construit KEY-SYSA-v3.json à partir de v2 + propositions Fable (RESULTAT-fable-avance-0212.md)
# Usage : python3 -I build_key3.py <dossier ms437>
import sys,os,json,math,re
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','v2'))
from data import cipher_segments
B=sys.argv[1]
K=json.load(open(os.path.join(B,'cle','KEY-SYSA-v2.json')))
TOT=2105
# flux de construction (bruts, avec 6)
raw=open(os.path.join(B,'fiche','stream-f92-v1.txt')).read().replace('|','')
for fs in [[(os.path.join(B,'test-f87','C_f87r.txt'),'87r'),(os.path.join(B,'test-f87','D_f87v.txt'),'87v')],
           [(os.path.join(B,'construction-f174','T_f174r.txt'),'174r')]]:
    raw+=''.join(x for k,x in cipher_segments(fs) if k=='N')
strip=raw.replace('6','')
def lf(c): return round(math.log(max(c,1)/TOT),3)
# occurrences retenues = celles que Fable désigne dans la construction (les comptes de sous-chaînes sont gonflés)
cnt={'338':3,'341':1,'314':1,'282':1,'62':11}
sub={t:strip.count(t) for t in ['338','341','314','282']}; sub['62']=raw.count('62')
FABLE_VALUES={'70':['la'],'72':['da'],'78':['gli'],'71':['a']}
FABLE_NOMEN={'338':['cardinalshonofrio'],'282':['ambasciatore'],'341':['signor'],'314':['signor']}
for t,v in FABLE_VALUES.items(): K['values'][t]=v
for t,v in FABLE_NOMEN.items(): K['nomen'][t]=v; K['logfreq'][t]=lf(cnt[t])
K['special']={'62':['men']}; K['logfreq']['62']=lf(cnt['62'])
K['_meta']=dict(K['_meta'],version='KEY-SYSA-v3',date='2026-12-03',
  fable={'source':'RESULTAT-fable-avance-0212.md (run lp0212, 02/12/2026 21:58)',
         'statut':'lecture Fable (API), indépendante, non relue par une personne',
         'v2_avant':{'70':'l','72':'d','78':'r','71':None},
         'tokens':sorted(list(FABLE_VALUES)+list(FABLE_NOMEN)+['62'])},
  regles=K['_meta']['regles']+' ; v3 : 62 = men (6 non nul devant 2, jeton spécial sur le flux brut) ; décodeur m4 (modèle de langue trigramme λ=1)',
  comptes_construction=cnt,sous_chaines=sub)
json.dump(K,open(os.path.join(B,'cle','KEY-SYSA-v3.json'),'w'),ensure_ascii=False,indent=0)
print(cnt,sub)
