"""deux_exemplaires.py SIGNES_1 SIGNES_2 TABLE: two cipher copies of one letter, aligned on the sign labels alone (values not used); where one single sign faces a different single sign, do both have the same value?"""
import difflib,collections,sys
V={x[0]:x[1] for x in (l.rstrip('\n').split('\t') for l in open(sys.argv[3],encoding='utf-8') if l[0]!='#') if len(x)>1}
f=lambda p:[t for l in open(p,encoding='utf-8') if l[0]!='#' for t in l.split()[1:] if t[0]!='=' and t not in('ll','dt','#o')]
a,c=f(sys.argv[1]),f(sys.argv[2]); s=difflib.SequenceMatcher(None,a,c,False); ok=0; bad=[]; P=collections.Counter()
for t,i1,i2,j1,j2 in s.get_opcodes():
    if t=='replace' and i2-i1==j2-j1:
        for x,y in zip(a[i1:i2],c[j1:j2]):
            if x in V and y in V:
                if V[x]==V[y]: ok+=1; P[tuple(sorted((x,y)))+(V[x],)]+=1
                else: bad.append((x,V[x],y,V[y]))
print('tokens',len(a),len(c),'; identical',sum(m.size for m in s.get_matching_blocks())); print('different signs facing each other:',ok+len(bad),'; same letter',ok,'; other letter',len(bad),bad)
for k,n in P.most_common(): print(n,*k)
