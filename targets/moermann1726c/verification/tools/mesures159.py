# mesures159.py compter | mesurer : R = 055G-090D, P = 115 ; info : chaque lot seul
import subprocess, sys
def pages(a, b): return [f'W159_{i:03d}{z}{m}' for i in range(a, b + 1) for z in 'GD' for m in ('', 'm')]
R=pages(55,90); P=pages(115,115); PY=[sys.executable,'-B']
def compte(p):
    r=subprocess.run(PY+['outils/compter_jonctions.py','corpus/cle-S.tsv']+p,capture_output=True,text=True)
    print(r.stdout,r.stderr[-800:]); return [x.split() for x in r.stdout.split(';') if len(x.split())==3]
def mesure(nom,p,mini,court=False):
    for co in ('corpus/corpus-de-pg55171.txt','corpus/corpus-fr.txt')[:1 if court else 2]:
        for cl in ('corpus/cle-S.tsv','corpus/cle-T.tsv')[:1 if court else 2]:
            r=subprocess.run(PY+['outils/mesurer.py',co,str(mini),cl]+p,capture_output=True,text=True)
            for l in (r.stdout+r.stderr[-800:]).splitlines(): print(nom,l,flush=True)
if sys.argv[1]=='compter':
    for n,p in (('R',R),('P',P)): print('==',n); compte(p)
else:
    M1=[]
    for q in compte(R):
        M1.append(q[0])
        if int(q[2])>=100: break
    print('M1 pages',M1); mesure('M1',M1,100); mesure('R',R,40); mesure('P',P,40)
    for i in range(6): mesure(f'info L{i+1}',pages(55+6*i,60+6*i),40,True)
