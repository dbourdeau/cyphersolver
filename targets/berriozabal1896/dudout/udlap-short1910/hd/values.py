"""After the measurement: number -> letter for each sheet, from the pair. usage: python3 -I -B values.py DIR"""
import sys,os,itertools
sys.path.insert(0,sys.argv[1]); os.chdir(sys.argv[1]); from lib import *
T,_=load('cles'); K=T['berriozabal1896']; X=T['1896+1910']
print('folio\tnumber\tletter\ttimes\tplaces\tdoubtful_copy\tvalue_1896\tvalue_1896_or_1910\tagainst_1896_and_1910')
for f in F:
    t=f'gel/{f}.txt'; C=sheet(t); P=clear(f'clair/{f}.txt'); pl=places(t); al=alternatives('decisions.tsv',f); d={}
    raw=[g for l in open(t,encoding='utf-8') if l[0]!='#' for g in re.sub(r'\[[^\]]*\]',' ',l).split()]
    for c,l,p,g in zip(C,P,pl,raw): d.setdefault((c,l),[]).append((p,g))
    for (c,l),v in sorted(d.items()):
        x=X.get(c,'-'); print(f,f'{c:02d}',l,len(v),' '.join(p for p,_ in v),' '.join(p+' (or '+','.join(f'{a:02d}' for a in al.get(p,[]))+')' for p,g in v if '?' in g) or '-',K.get(c,'-'),x,'no value' if x=='-' else 'confirms' if x==l else 'contradicts',sep='\t')
