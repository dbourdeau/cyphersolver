"""Outils inv. 363 : lecture de transcriptions, table, décodage, mesure LCS + contrôles permutés.
Usage :
  outil.py table ALIGN.tsv[,ALIGN2.tsv...] OUT.tsv            -> table code->valeur (majorité, nb témoins)
  outil.py decode TABLE.tsv CHIFFRE.txt                        -> texte décodé ([code] si inconnu)
  outil.py mesure TABLE.tsv CHIFFRE.txt CLAIR.txt SEED NCTRL    -> score LCS/décodés + max des contrôles
"""
import sys, re, random, collections, unicodedata
def norm(w):
    w=unicodedata.normalize('NFKD',w).encode('ascii','ignore').decode().lower()
    w=w.replace('ij','y').replace('ck','k').replace('z','s').replace('ae','a').replace('aa','a').replace('ee','e').replace('oo','o')
    return re.sub(r'[^a-z0-9]','',w)
GR=re.compile(r'^(\d{1,3})([=\-~v:+.^]?)(\??)$')
def groupes(path):
    out=[]
    for line in open(path,encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        toks=line.split()
        if re.match(r'^[A-Za-z]\w*$',toks[0]) and not GR.match(toks[0]): toks=toks[1:]
        for t in toks:
            m=GR.match(t)
            if m: out.append((m.group(1)+m.group(2), m.group(3)=='?'))
    return out
def charge_table(path):
    T={}
    for line in open(path,encoding='utf-8'):
        if line.startswith('#') or line.startswith('code\t'): continue
        p=line.rstrip('\n').split('\t')
        if len(p)>=2 and p[1]: T[p[0]]=p[1]
    return T
def table(aligns,out):
    C=collections.defaultdict(collections.Counter)
    for a in aligns:
        for line in open(a,encoding='utf-8'):
            if line.startswith('#'): continue
            p=line.rstrip('\n').split('\t')
            if len(p)<2 or p[0] in ('code','index') : continue
            code,val=p[0],p[1]
            if val and val not in ('?','<pad>'): C[code][val]+=1
    with open(out,'w',encoding='utf-8') as f:
        f.write('code\tvaleur\tn\tconflit\n')
        for code in sorted(C,key=lambda c:(int(re.match(r'\d+',c).group()),c)):
            (v,n),=C[code].most_common(1); f.write('%s\t%s\t%d\t%s\n'%(code,v,n,'|'.join('%s:%d'%x for x in C[code].items()) if len(C[code])>1 else ''))
def lcs(a,b):
    prev=[0]*(len(b)+1)
    for x in a:
        cur=[0]
        for j,y in enumerate(b): cur.append(prev[j]+1 if x==y else max(prev[j+1],cur[j]))
        prev=cur
    return prev[-1]
def decode(T,G): return [T.get(c) for c,_ in G]
def score(T,G,clair):
    dec=[norm(v) for v in decode(T,G) if v and not v.startswith('<')]
    dec=[d for d in dec if d]
    return (lcs(dec,clair)/len(dec) if dec else 0.0), len(dec)
if __name__=='__main__':
    cmd=sys.argv[1]
    if cmd=='table': table(sys.argv[2].split(','),sys.argv[3])
    elif cmd=='decode':
        T=charge_table(sys.argv[2]); G=groupes(sys.argv[3])
        print(' '.join(T.get(c,'['+c+']') for c,_ in G))
    elif cmd=='mesure':
        T=charge_table(sys.argv[2]); G=groupes(sys.argv[3])
        clair=[norm(w) for w in re.findall(r"[\wÀ-ÿ']+",open(sys.argv[4],encoding='utf-8').read().split('\n#FIN-ENTETE\n')[-1])]
        clair=[w for w in clair if w]
        s,n=score(T,G,clair); rnd=random.Random(int(sys.argv[5])); codes=list(T); vals=list(T.values()); ctrl=[]
        for _ in range(int(sys.argv[6])):
            rnd.shuffle(vals); ctrl.append(score(dict(zip(codes,vals)),G,clair)[0])
        print('score=%.4f decodes=%d groupes=%d ctrl_max=%.4f ctrl_moy=%.4f ecart=%.4f'%(s,n,len(G),max(ctrl),sum(ctrl)/len(ctrl),s-max(ctrl)))
