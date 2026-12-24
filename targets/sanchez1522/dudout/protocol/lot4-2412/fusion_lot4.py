"""fusion_lot.py : COPIE-1 + ARBITRE.tsv, lieux repris dans l'ordre par le contexte de *_ECARTS.txt ; -> Rxxxx_signs.txt."""
import re,collections
def L(p):
    d=collections.OrderedDict()
    for l in open(p,encoding='utf-8'):
        m=re.match(r'(\d+[rv]\.\d\d)\s*(.*)',l)
        if m and not l.startswith('24v.20b'): d[m[1]]=re.findall(r'\{biffé|\[[^\]]*\]\??|\^\[|\^\]|\S+',m[2])
    return d
arb=collections.defaultdict(list)
for l in [*open('ARBITRE_a.tsv',encoding='utf-8'),*open('ARBITRE_b.tsv',encoding='utf-8')]:
    f=l.rstrip('\n').split('\t')
    if f[0].startswith('R9'): arb[f[0]].append(f)
P={'R9594':('15 March 1522','Charles V','9/23 ff. 73r-75r'),'R9631a':('27 August - 1 September 1522','Charles V','9/25 ff. 182r-189r'),'R9631b':('','','')}
for r,(dt,to,ff) in P.items():
    a=L(r+'_COPIE-1.txt'); E=[l.rstrip('\n') for l in open(r+'_ECARTS.txt',encoding='utf-8') if l.strip() and not l.startswith('24v.20 ')]; arb[r]=[x for x in arb[r] if x[1]!='24v.20']; assert len(E)==len(arb[r]),(r,len(E),len(arb[r]))
    pos=collections.defaultdict(int); out=collections.defaultdict(list)
    for e,A in zip(E,arb[r]):
        k,mid=e.split(' | ')[0],e; assert k==A[1],(e,A)
        c1=re.search(r'\| 1: (.*?) \| 2: ',e); ctx=re.search(r'après « (.*?) »',e)[1].split()
        old=[] if c1 and c1[1]=='(rien)' else re.findall(r'\{biffé|\[[^\]]*\]\??|\^\[|\^\]|\S+',c1[1]) if c1 else [re.search(r'les deux : (\S+)',e)[1]]
        new=[] if A[3]=='(rien)' else re.findall(r'\[[^\]]*\]\??|\S+',A[3]); T=a[k]; ok=False
        for i in range(pos[k],len(T)+1):
            b=[t.rstrip('?') for t in T[max(0,i-len(ctx)):i]]
            if T[i:i+len(old)]==old and (b==ctx if ctx else i==0):
                out[k].append((i,len(old),new)); pos[k]=i+len(old); ok=True; break
        assert ok,(r,e)
    with open(r[:5]+'_signs.txt','a' if r[-1]=='b' else 'w',encoding='utf-8') as f:
        if r[-1]!='b': f.write('# %s = Alonso Sánchez to %s, Venice, %s (RAH Salazar %s; DECODE %s).\n# Copied by sign shape, blind to the key, by two AI agents; differences settled on the image by a third. Labels: outils/tables.py, tables2.py, tables3.py, tables4.py, tables5.py.\n# "=" clear word; "?" doubtful form; [..] unread; interlinear additions are placed where they enter the line.\n'%(r[:5],to,dt,ff,r[:5]))
        for k,T in a.items():
            if T==['[vide]']: continue
            T=T[:]
            for i,n,new in reversed(out[k]): T[i:i+n]=new
            s=' '.join(T); s=re.sub(r'\{biffé.*?\}','',s); s=re.sub(r'\[forme:x-barré-bouclé\]','xc',s); s=re.sub(r'\[forme:[^\]]*\]\??','[..]',s); s=s.replace('^[','').replace('^]','')
            f.write(k+' '+re.sub(r'\s+',' ',s).strip()+'\n')
