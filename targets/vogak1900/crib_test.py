"""Crib test for the one-part code (30 Dec 2026).

Finds alignments of a crib in transcription.txt where repeated words get the same group, different words different groups,
and (unless a 4th argument is given) the order of the groups agrees with the Cyrillic order of the words.
Up to GAP-1 other groups may stand between words (endings, words of the copy that differ).

    python -X utf8 crib_test.py transcription.txt "прошу немедленно доставить дессантъ сто человѣкъ въ Таку для слѣдованія въ Пекинъ" 3
"""
import re,sys
A='abdefghijklmnoprstuvxyz'
def N(g): return sum(A.index(c)*23**(2-i) for i,c in enumerate(g))
T={}
for l in open(sys.argv[1],encoding='utf8'):
    if not l[:1].isdigit(): continue
    l=re.sub(r'\[.*?\]',' | ',l); l=re.sub(r'\((\w) or \w\)',r'\1',l)
    w=l.split(); T[w[0]]=w[2:]
crib=sys.argv[2].split()
CYR='абвгдежзиіклмнопрстуфхцчшщъыьѣэюяѳѵ'
order=sorted(set(crib),key=lambda w:[CYR.index(c) for c in w.lower() if c in CYR])
rank={w:i for i,w in enumerate(order)}
GAP=int(sys.argv[3]); NOMONO=len(sys.argv)>4
best=[]
def rec(t,g,i,wi,assign,path):
    if wi==len(crib):
        best.append((t,list(path))); return
    for j in range(i,min(len(g),i+GAP+1)):
        grp=g[j]
        if grp=='|': break
        w=crib[wi]
        if w in assign:
            if assign[w]!=grp: continue
        else:
            if grp in assign.values(): continue
            # monotonic: group order must agree with word order for every assigned word
            ok=NOMONO or all((rank[w]<rank[v])==(N(grp)<N(h)) for v,h in assign.items())
            if not ok: continue
        new=w not in assign; assign[w]=grp; path.append((w,grp,j))
        rec(t,g,j+1,wi+1,assign,path)
        path.pop()
        if new: del assign[w]
        if wi==0: break
for t,g in T.items():
    for s in range(len(g)): rec(t,g,s,0,{},[])
print(len(best),'perfectly ordered alignments (gap',GAP,')')
for t,p in best[:15]: print(t,' '.join(f'{w}={gr}@{j}' for w,gr,j in p))
