"""One measurement against the full record. usage: python3 -I -B mesure_full.py MODE mesure.py table_slp.tsv groups.txt clear_full.txt
MODE = pouvoir (controls ONLY) | mesure. Table reading, group reading and matching are those of mesure.py, unchanged.
clear_full.txt: folio<TAB>words of the enciphered passage, a|b = other accepted form. Two controls, 200 draws each, seed 19100620:
 tables = values shuffled inside each kind (as before); words = the true table against the words of the record in a shuffled order."""
import importlib.util,json,random,sys
mode,mp,tp,gp,cp=sys.argv[1:]
sp=importlib.util.spec_from_file_location('mesure',mp); M=importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
def run(words):
    s='';alt={}
    for w in words:
        q=[M.norm(x) for x in w.split('|')]
        for a in q[1:]: alt.setdefault(len(s),[]).append((a,len(q[0])))
        s+=q[0]
    return s,alt
T=M.table(tp); F,_=M.groups(gp)
for l in open(cp,encoding='utf-8'):
    if l[0]=='#' or not l.strip(): continue
    f,t=l.rstrip('\n').split('\t'); words=t.split(); g=F[f]; R=run(words)
    val=lambda K:[K[x][0] if x in K else '' for x in g]; ev=sum(x in T for x in g)
    r=random.Random(M.SEED); a=[]; b=[]
    for _ in range(M.N):
        k={}
        for kd in sorted({v[1] for v in T.values()}):
            c=sorted(x for x in T if T[x][1]==kd);v=[T[x] for x in c];r.shuffle(v);k.update(zip(c,v))
        a.append(len(M.chain(val(k),R)))
    r=random.Random(M.SEED)
    for _ in range(M.N):
        w=words[:]; r.shuffle(w); b.append(len(M.chain(val(T),run(w))))
    S0=max(a+b)/ev; ok=ev>=M.MIN and S0+.30<=1
    o={'folio':f,'groups':len(g),'with_value':ev,'best_shuffled_table':max(a),'mean_shuffled_table':round(sum(a)/M.N,2),'best_shuffled_words':max(b),'mean_shuffled_words':round(sum(b)/M.N,2),'best_control':round(S0,4),'power':ok}
    if mode=='mesure':
        v=val(T); m=M.chain(v,R); S=len(m)/ev; new=[i for i,x in enumerate(g) if x in T and not T[x][2]]
        o.update(right=len(m),S=round(S,4),strict_over_all_groups=round(len(m)/len(g),4),numbers_new_in_1910=f'{sum(i in m for i in new)}/{len(new)}',
            verdict='no verdict' if not ok else 'met' if S>=.85 and S>=S0+.30 else 'not met')
    print(json.dumps(o))
    if mode=='mesure': print(' '.join(f"{x or 'x'}={v[i] or '-'}{'+' if i in m else ''}" for i,x in enumerate(g)))
