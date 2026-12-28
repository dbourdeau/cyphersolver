# mkreadme.py : writes books_seen.tsv to the repo folder from done.txt and the image folders, and prints the counts per place
import re,os,json,sys
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(W)
R='C:/Users/dbour/cypher-wt-oldest/research/sweep_2026-12-27_wolfenbuettel_london/'
viewed=lambda n: not any(re.fullmatch(p,n) for p in (sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else []))
D={}
for l in open('done.txt',encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)>=3: D[p[0]]=(max(int(p[1]),D.get(p[0],(0,0))[0]),int(p[2]))
for n in os.listdir('img'):      # what is on disk counts, not only what the log says
    k=len([f for f in os.listdir('img/'+n) if f.endswith('.jpg')])
    if n in D: D[n]=(max(k,D[n][0]),D[n][1])
D={n:v for n,v in D.items() if v[0]>0}      # books listed without images
D['BL_Sloane_MS_475']=(462,462)      # fetched whole by bl_whole.py, not in done.txt
C={'HAB':[], 'BL':[], 'TR':[]}
for n in D: C['BL' if n.startswith('BL_') else 'TR' if n.startswith('TR_') else 'HAB'].append(n)
rows=[]
P={'HAB':'Wolfenbüttel','BL':'British Library','TR':'Trier'}
T={'TR_T0564':'Stadtbibliothek Hs. 564/806 8°','TR_S0100':'Priesterseminar Hs. 100','TR_T1084':'Stadtbibliothek Hs. 1084/115 4°','TR_S0057':'Priesterseminar Hs. 57','TR_TBA0132a':'Bistumsarchiv Abt. 95 Nr. 132a','TR_T0031':'Stadtbibliothek Hs. 31','TR_T0118':'Stadtbibliothek Hs. 118/106 4°','TR_T0169':'Stadtbibliothek Hs. 169/25 8°','TR_T0007':'Stadtbibliothek Hs. 7/9 8°','TR_S0040':'Priesterseminar Hs. 40','TR_S0074':'Priesterseminar Hs. 74','TR_T1086':'Stadtbibliothek Hs. 1086/2180 2°'}
for c in C:
    for n in sorted(C[c]):
        s=T.get(n) or (n[3:].replace('_',' ') if c!='HAB' else 'Cod. Guelf. '+n)
        rows.append((P[c],s,D[n][0],D[n][1],'yes' if viewed(n) else 'no, downloaded only'))
open(R+'books_seen.tsv','w',encoding='utf8',newline='\n').write('place\tbook\timages_fetched\timages_in_book\tviewed\n'+''.join('\t'.join(map(str,r))+'\n' for r in rows))
of={'HAB':len(json.load(open('habhsp.json',encoding='utf8'))),'BL':len(json.load(open('blpri.json',encoding='utf8'))),'TR':len(json.load(open('tr/early.json',encoding='utf8')))}
print({c:(len(C[c]),of[c],sum(D[n][0] for n in C[c]),sum(viewed(n) for n in C[c])) for c in C})
