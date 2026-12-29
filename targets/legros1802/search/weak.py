"""usage: python weak.py Lexique383.tsv 0 1
1) For each element, does any other value (single change or swap) score better than the proposed one?
2) Hold-out: values that Charles+Charraing alone fix, applied to Charel."""
import sys; from control import *
base=score(tc,tv); print('proposed',round(base,1))
for d,A,nm in ((tc,ON,'onset'),(tv,VO,'vowel')):
    for k in d:
        old=d[k]; r=[]
        for a in A:
            if a==old: continue
            o=next((q for q in d if d[q]==a),None); d[k]=a
            if o: d[o]=old
            r.append((round(score(tc,tv)-base,1),a+('*' if o else '')))
            d[k]=old
            if o: d[o]=a
        r.sort(reverse=True); print(nm,k,old,'next best',r[:2], '<-- not forced' if r[0][0]>=0 else '')
kc,kv=set(),set()
for n in('Charles','Charraing'):
    for s in T[n].split():
        p=s.split('/'); kc|={p[0]}|set(p[2:]); kv.add(p[1])
ok=[('='not in s) and s.split('/')[0] in kc|{'.'} and s.split('/')[1] in kv and all(x in kc for x in s.split('/')[2:]) for s in T['Charel'].split()]
S=[s for s in T['Charel'].split()]
print('Charel signs fully fixed by the other two entries:',sum(ok),'of',sum('=' not in s for s in S))
print(' '.join((s[1:] if s[0]=='=' else (CONS.get(s.split('/')[0],'')+VOW[s.split('/')[1]]+''.join(CONS[x] for x in s.split('/')[2:])) if o else '[..]') for s,o in zip(S,ok)))
