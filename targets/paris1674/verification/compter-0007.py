import re,collections,difflib
K={}
for f in ('cle-etendue-1.tsv',):
    for l in open(f):
        if l[0]!='#': a=l.rstrip('\n').split('\t'); K[a[0]]=(a[1],a[2])
G={l.split('\t')[0] for l in open('cle-gelee-0006.tsv') if l[0]!='#' and l.split('\t')[2]=='1'}
def dt(f,p):
    t=open(f,encoding='utf8').read(); t='\n'.join(re.findall(p,t,re.M)); t=re.sub(r'\{[^}]*\}','',t); t=re.sub(r'\?\[[^\]]*\]','?',t); t=re.sub(r'\[(?!\.\.\.)[^\]]*\]','',t)
    return [x for x in re.findall(r'(?<!\d)\d{3}\??(?!\d)',t)]
a=dt('copie-0007.txt',r'^L\d+b?\s+(.*)$'); b=dt('copie-0007-B.txt',r'^0007 L\d+b?\s+(.*)$')
m={}
for i,j,k in difflib.SequenceMatcher(None,[x[:3] for x in a],[x[:3] for x in b],autojunk=False).get_matching_blocks():
    for q in range(k): m[i+q]=b[j+q]
ws=[w for l in open('mots-0007.txt') if l[0]!='#' for w in l.split()[1:]]; print('liste',sum(int(w.split(':')[0]) for w in ws),'copie',len(a))
C=collections.Counter(); p=0; o=open('lecture-0007.tsv','w'); o.write('groupes_A\tdecode\tmot\tstatut\tmotif\n')
for w in ws:
    c,t=w.split(':'); c=int(c); g=a[p:p+c]; r=[]
    d=''.join(K.get(x[:3],('?',''))[0] for x in g)
    if t[0]=='@': st='code'
    else:
        if any(q not in m for q in range(p,p+c)): r.append('copies en desaccord')
        if any('?' in x for x in g) or any('?' in m.get(q,'') for q in range(p,p+c)): r.append('groupe douteux')
        if d.lower()!=t: r.append('ecart de lettre')
        st='probable' if r else ('sur (table gelee 0006)' if all(x[:3] in G for x in g) else 'sur (table etendue)')
    C[st]+=1; o.write('\t'.join(['.'.join(g),d if t[0]!='@' else '',t,st,'; '.join(r)])+'\n'); p+=c
print(dict(C),len(ws))
