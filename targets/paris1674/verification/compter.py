import re,difflib,glob,collections,sys
K={}
for f in ('cle-etendue-1.tsv','cle-contexte-2.tsv'):
    for l in open(f):
        if l[0]!='#': a=l.rstrip('\n').split('\t'); K[a[0]]=(a[1],a[2])
def load(c):
    d=collections.OrderedDict()
    for f in sorted(glob.glob(f'suite-{c}-L?.txt')):
        for l in open(f,encoding='utf8'):
            m=re.match(r'\s*(00\d\d[a-z]?)\s+(L\d+[a-z]?)\s?(.*)',l)
            if not m: continue
            s=m[3].split('#')[0]
            s=re.sub(r'\{(barr|soulign|trait|au-dessus de)[^}]*\}','',s)
            s=re.sub(r'\?\[[^\]]*\]','?',s); s=re.sub(r'\[(?!\.\.\.)[^\]]*\]','',s); s=re.sub(r'\([^)]*\)','',s)
            s=re.sub(r'\{[^}]*?:\s*([^}]*)\}',r' \1 ',s)
            for x in re.findall(r'(?<!\d)\d{3}\??(?!\d)',s):
                if x[:3] not in('100','308') and not(m[1]=='0075g' and m[2]=='L00'): d.setdefault(m[1],[]).append((m[2],x))
    return d
def order(c,pc,t):
    if pc=='0053':
        i=[k for k in range(len(t)) if t[k][0]in('L14c','L15b')];
        if c=='A':
            mv=[t[k] for k in i]; t=[x for x in t if x[0]!='L14c']; e=max(k for k in range(len(t)) if t[k][0]=='L15'); t[e+1:e+1]=mv
        else:
            j=[k for k in range(len(t)) if t[k][0]=='L15' and t[k][1][:3]=='182'][0]; x=t.pop(j); b=min(k for k in range(len(t)) if t[k][0]=='L15'); t.insert(b,x)
            j=[k for k in range(len(t)) if t[k][0]=='L22' and t[k][1][:3]=='179'][0]; t[j],t[j-1]=t[j-1],t[j]
    return t
A,B=load('A'),load('B')
W={l.split()[0]:l.split()[1:] for l in open('mots-suite.txt',encoding='utf8') if l[0]!='#'}
T=collections.Counter(); out=open('lecture-suite.tsv','w'); out.write('piece\tligne\tgroupes_A\tdecode\tmot\tstatut\tmotif\n'); G=0
for pc,ws in W.items():
    a=order('A',pc,A[pc]); b=order('B',pc,B[pc]); n=sum(int(w.split(':')[0]) for w in ws)
    if n!=len(a): print('!!',pc,'liste',n,'copie',len(a))
    ok=set(); dB={}
    sm=difflib.SequenceMatcher(None,[x[1][:3] for x in a],[x[1][:3] for x in b],autojunk=False)
    for i,j,k in sm.get_matching_blocks():
        for q in range(k): ok.add(i+q); dB[i+q]=b[j+q][1]
    C=collections.Counter(); p=0
    for w in ws:
        c,m=w.split(':'); c=int(c); g=a[p:p+c]; r=[]
        dec=''.join(K.get(x[1][:3],('?',''))[0] for x in g)
        cl={K.get(x[1][:3],('?','0'))[1] for x in g}
        if any(q not in ok for q in range(p,p+c)): r.append('copies en desaccord')
        if any('?' in x[1] for x in g) or any('?' in dB.get(q,'') for q in range(p,p+c)): r.append('groupe douteux')
        if cl-{'P','C'}: r.append('valeur rare ou absente')
        if dec.lower()!=m: r.append('ecart de lettre')
        st='trou' if m=='??' else 'probable' if r else 'sur'
        C[st]+=1; out.write('\t'.join([pc,g[0][0] if g else '',".".join(x[1] for x in g),dec,m,st,'; '.join(r)])+'\n'); p+=c
    N=sum(C.values()); G+=len(a); T.update(C); print(f"{pc} groupes {len(a)} mots {N} surs {C['sur']} probables {C['probable']} trous {C['trou']} = {100*C['sur']/N:.0f} %")
N=sum(T.values()); print('total groupes',G,'mots',N,dict(T),f"{100*T['sur']/N:.1f} %")
