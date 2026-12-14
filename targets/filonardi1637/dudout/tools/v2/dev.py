# score de développement (dans l'échantillon) sur les paires de construction
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import pairs_construction
from m3 import decode3,score
KEY=json.load(open(sys.argv[1])); verbose=len(sys.argv)>2
tot=0;totl=0
for name,C,P,mode in pairs_construction():
    d=decode3(C,KEY); sc=score(d,P); tot+=sc*len(P); totl+=len(P)
    print(name,round(sc,3))
    if verbose: print('  D',d[:400]); print('  P',P[:400])
print('TOTAL',round(tot/totl,3))
