"""Post-hoc description (not the frozen measure): word table, published key against the clear."""
import sys,os; sys.dont_write_bytecode=True; R=os.path.dirname(os.path.abspath(__file__)); os.chdir(R); sys.path.insert(0,R+'/verification')
os.chdir('verification'); import measure as m; os.chdir(R)
W=[l.split(None,1) for l in open('words.txt') if l.strip()]
seq={p:[] for p in m.C}; n=ok=0; out=open('words.tsv','w'); out.write('passage\tclear\tgroups\tpublished_key\tstatus\n'); cnt={}; ORTH={'maeniere','ighe','soude'}
for p,r in W:
    c,g=r.strip().split(' = '); g=g.split(); seq[p]+=g
    d=''.join(m.norm(m.key.get(x,'?')) or '?' if x not in m.TITLE else '<'+m.key.get(x,'?')+'>' for x in g).replace('ck','k')
    if c[0]=='@': s='title'
    elif c[0]=='?': s='clear word uncertain'
    elif d==m.norm(c): s='same'
    elif '?' in d and len(d)==len(m.norm(c)) and all(a in('?',b) for a,b in zip(d,m.norm(c))) or d=='?': s='key has a gap'
    elif c in ORTH: s='spelling or inflection'
    else: s='differs'
    cnt[s]=cnt.get(s,0)+1; out.write('\t'.join([p,c.lstrip('@?'),' '.join(g),d,s])+'\n')
    if s in('differs','key has a gap','clear word uncertain'): print(p,c,' '.join(g),d,s)
assert seq==m.C; print(cnt,sum(cnt.values()))
