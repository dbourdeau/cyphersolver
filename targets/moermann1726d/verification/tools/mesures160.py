# mesures160.py compter | mesurer ; pieces lues dans outils/pieces.tsv (nom <tab> pages, dans l'ordre), ecrit et hache avec l'addendum
import subprocess, sys
PIECES=[(l.split('\t')[0],[q for p in l.rstrip('\n').split('\t')[1].split() for q in ('W160_'+p,'W160_'+p+'m')]) for l in open('outils/pieces.tsv',encoding='utf-8') if l.strip() and l[0]!='#']
PY=[sys.executable,'-B']; DE='corpus/corpus-de-pg55171.txt'; FR='corpus/corpus-fr.txt'
def compte(p):
    r=subprocess.run(PY+['outils/compter_jonctions.py','corpus/cle-S.tsv']+p,capture_output=True,text=True)
    print(r.stdout,r.stderr[-800:]); return [x.split() for x in r.stdout.split(';') if len(x.split())==3]
def mesure(nom,p,mini):
    for co in (DE,FR):
        for cl in ('corpus/cle-S.tsv','corpus/cle-T.tsv'):
            r=subprocess.run(PY+['outils/mesurer.py',co,str(mini),cl]+p,capture_output=True,text=True)
            for l in (r.stdout+r.stderr[-800:]).splitlines(): print(nom,l,flush=True)
if sys.argv[1]=='compter':
    for n,p in PIECES: print('==',n); compte(p)
else:
    M1=[]
    for q in compte([x for _,p in PIECES for x in p]):
        M1.append(q[0])
        if int(q[2])>=100: break
    print('M1 pages',M1); mesure('M1',M1,100)
    for n,p in PIECES: mesure(n,p,40)
