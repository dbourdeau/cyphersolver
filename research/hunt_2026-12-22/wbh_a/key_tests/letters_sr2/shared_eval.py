"""Loss rescaled to the shorter text of each pair. Evaluate shared.py output: at each width, z of each pair's loss against all pairs at that width; list the lowest."""
import re,glob,json,statistics as st,collections
P={}
for f in glob.glob(__file__.replace('shared_eval.py','shared_[0-9].txt')):
    for l in open(f,encoding='utf8'):
        m=re.match(r'(r\d\d) (r\d\d) dip [\d.-]+ minloss .*? all (.*)',l)
        if m: P[m[1],m[2]]={int(w):float(r) for r,w in (x.split('@') for x in m[3].split())}
T=json.load(open(__file__.replace('shared_eval.py','test_texts.json')))
Ln={k:len(v['text']) for k,v in T.items()}
for (a,b),v in P.items():
    f=(Ln[a]+Ln[b])/min(Ln[a],Ln[b])
    for w in v: v[w]*=f
W=sorted({w for v in P.values() for w in v})
Z=[]
for w in W:
    xs=[v[w] for v in P.values()]; mu=st.mean(xs); sd=st.pstdev(xs)
    for k,v in P.items(): Z.append(((v[w]-mu)/sd,k,w,v[w]))
Z.sort()
print(len(P),'pairs');
for z in Z[:15]: print('z %.2f'%z[0],z[1],'w',z[2],'loss %.4f'%z[3])
# per message best partner
json.dump({'pairs':len(P),'lowest':[(round(a,2),list(b),c,d) for a,b,c,d in Z[:15]]},open(__file__.replace('shared_eval.py','shared_eval.json'),'w'),indent=0)
