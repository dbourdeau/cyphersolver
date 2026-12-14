# Décodage p.121 avec key2_armylist.tsv gelée (inchangée). Dittos développés ; r-cc (deux chiffres identiques, cc > longueur de la ligne) = lettre doublée.
import re,sys,difflib,os
HERE=os.path.dirname(os.path.abspath(__file__))
key={};
for l in open(os.path.join(HERE,'../test/frozen/key2_armylist.tsv')):
    if l.startswith('#'): continue
    k,v=l.split('\t')[:2]; key[k]=v
rowlen={}
for k in key:
    r,c=map(int,k.split('-')); rowlen[r]=max(rowlen.get(r,0),c)
words=[]
for line in open(os.path.join(HERE,'transcription_759.txt')):
    if line.startswith('#') or ':' not in line: continue
    col,rest=line.split(':',1); prev=None
    for w in re.split(r'\|+',rest):
        gs=w.split()
        if not gs: continue
        out=[]
        for g in gs:
            g=g.rstrip('?'); a,b=g.split('-')
            if a=='"': a=prev
            prev=a
            if len(b)==2 and b[0]==b[1] and int(b)>rowlen.get(int(a),0):
                out+=[(a+'-'+b[0],g)]*2
            else: out.append((a+'-'+b,g))
        words.append((col.strip(),out))
dec=[]
for col,out in words:
    dec.append(''.join(key.get(c,'?') for c,g in out))
print(' '.join(dec)); print('groupes',sum(len(o) for c,o in words),'mots',len(words))
for (col,out),d in zip(words,dec):
    print(col, ' '.join(c for c,g in out), '=>', d)
