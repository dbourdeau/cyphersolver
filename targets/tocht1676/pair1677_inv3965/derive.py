"""Key values given by this pair: a word whose groups and letters are equal in number gives one letter per group."""
import sys,os,re,collections,json
sys.dont_write_bytecode=True; R=os.path.dirname(os.path.abspath(__file__)); os.chdir(R+'/verification'); sys.path.insert(0,'.')
import measure as m; os.chdir(R)
K1=json.load(open('verification/key_K1.json'))['key']
ev=collections.defaultdict(list)
for l in open('words.txt'):
    if not l.strip(): continue
    p,r=l.split(None,1); c,g=r.strip().split(' = '); g=g.split(); unsure=c[0]=='?'; c=c.lstrip('@?')
    if c.startswith('[') : continue
    if len(g)==1: ev[g[0]].append((c, p, 'word'+(' (clear word uncertain)' if unsure else '')))
    else:
        L=m.norm(c).replace('k','K') if 'ck' not in c else c.replace('ij','y').replace('v','u').replace('j','i')
        L=L.replace('K','k')
        if len(L)==len(g):
            for x,y in zip(g,L): ev[x].append((y,p+' '+c,'letter'+(' (clear word uncertain)' if unsure else '')))
        else:
            for x in g: ev[x].append(('?',p+' '+c,'letters do not match one to one'))
o=open('key_1677.tsv','w'); o.write('group\tvalue_here\tseen\twords\tpublished_key\tagreement\n'); st=collections.Counter()
for g in sorted(ev,key=lambda x:(not x.isdigit(), len(x)>2 if x.isdigit() else 0, int(x) if x.isdigit() else 0, x)):
    vals=collections.Counter(v for v,_,_ in ev[g]); v='/'.join(vals); pub=m.key.get(g,'')
    if g in m.TITLE: a='title'
    elif '?' in vals: a='not settled here'
    elif not pub: a='new value (not in K1, key7274 K/P, or v4 sure)'
    elif all(m.norm(pub)==m.norm(x) for x in vals): a='agrees'
    elif any(m.norm(pub)==m.norm(x) for x in vals): a='agrees, with a second value here'
    else: a='differs'
    st[a]+=1; o.write('\t'.join([g,v,str(len(ev[g])),'; '.join(sorted(set(w for _,w,_ in ev[g]))),pub,a])+'\n')
print(st, sum(st.values()))
