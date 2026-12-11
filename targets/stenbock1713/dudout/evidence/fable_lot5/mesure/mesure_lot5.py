# Mesure de la proposition Fable lot 5 (malmberg-1713) — fil 🔓, 11/11/2026.
# Usage : python3 -I mesure_lot5.py <transcription> <pages> [holdout.tsv]
#   <pages> = liste séparée par des virgules (ex. 698,699 ou 705) ; « all » = toutes les pages présentes.
# Tables : F = KEY-PROPOSAL.tsv de Fable (telle quelle ; statut « irrésolu » = sans valeur) ;
#          C = table C03/C04 telle qu'envoyée (train_pairs puis recon_pairs, recon remplace), comparateur.
# Métriques :
#   W  = part des mots de glose d'Erlund (ligne G, avant « [clair », sans « · », sans mots douteux ‹…›/(?)/…,
#        longueur ≥ 3, hors mots du clair cités dans la ligne N) retrouvés dans le décodage de LA MÊME ligne N
#        (concaténation des valeurs ; groupe sans valeur → « ? »). Retrouvé = le mot, ou (si ≥ 5 lettres) le mot amputé de
#        ses 2 dernières lettres, est une sous-chaîne du décodage. Normalisation : minuscules, w=v, j=i, æ=ä, ø=ö, lettres seules.
#   V  = part des groupes de la page qui reçoivent une valeur.
#   Ha = (holdout_705.tsv a) groupes ≥ 450 au mot d'Erlund net : précision = valeur égale au mot (lev ≤ 1 si ≥ 4 lettres)
#        parmi les groupes à valeur ; couverture rapportée.
#   Hb = (holdout_705.tsv b) empans < 450 : 1 − Σ lev / Σ len(mot attendu).
#   Témoins : 200 tables = valeurs de la table permutées entre ses groupes, random.Random(1714 + i), i = 0..199.
import sys, os, re, random
HERE=os.path.dirname(os.path.abspath(__file__))
FKEY=os.path.join(HERE,'..','KEY-PROPOSAL.tsv')
ENV=os.path.join(HERE,'..','..','envoi-fable-lot5')
def norm(s):
    s=s.lower().replace('w','v').replace('j','i').replace('æ','ä').replace('ø','ö')
    return ''.join(c for c in s if c.isalpha())
def lev(a,b):
    p=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        c=[i]
        for j,cb in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(ca!=cb)))
        p=c
    return p[-1]
def loadF():
    K={}
    for ln in open(FKEY,encoding='utf-8'):
        p=ln.rstrip('\n').split('\t')
        if len(p)<3 or p[0]=='groupe' or ln.startswith('#'): continue
        if p[2].startswith('irrésolu'): continue
        K[p[0].strip()]=norm(p[1])
    return K
def loadC():
    K={}
    for f in ('train_pairs-envoi-lot5.tsv','recon_pairs-envoi-lot5.tsv'):
        for ln in open(os.path.join(ENV,f),encoding='utf-8'):
            if ln.startswith('#'): continue
            p=ln.rstrip('\n').split('\t')
            if len(p)>=2 and p[0].strip(): K[p[0].strip()]=norm(p[1])
    return K
def tok(t):
    t=t.strip().rstrip('?').split('/')[0]
    return t
def parse(path,pages):
    out=[]; page=None; cur=None
    for ln in open(path,encoding='utf-8'):
        m=re.match(r'^## p\. (\d+)',ln)
        if m: page=m.group(1); continue
        m=re.match(r'^(\d+\.\d+)\s+N\s+(.*)$',ln.rstrip('\n'))
        if m:
            cur={'page':page,'line':m.group(1),'N':m.group(2),'G':''}; out.append(cur); continue
        m=re.match(r'^\s+G\s+(.*)$',ln.rstrip('\n'))
        if m and cur is not None and not cur['G']: cur['G']=m.group(1)
    if pages!='all': out=[x for x in out if x['page'] in pages.split(',')]
    for x in out:
        clair=' '.join(re.findall(r'"([^"]*)"',x['N']))
        rest=re.sub(r'"[^"]*"',' ',x['N']); rest=re.sub(r'‹[^›]*›',' ',rest)
        x['groups']=[tok(t) for t in rest.split() if tok(t) and tok(t)!='·' and tok(t)!='^' and not tok(t).startswith('[')]
        x['groups']=[g for g in x['groups'] if re.fullmatch(r'\d+|[A-Za-z]{2,3}',g)]
        cw={norm(w) for w in clair.split()}
        g=x['G'].split('[clair')[0]
        words=[]
        for w in g.split():
            if '·' in w or '‹' in w or '›' in w or '…' in w or '(?)' in w: continue
            n=norm(w)
            if len(n)>=3 and n not in cw: words.append(n)
        x['words']=words
    return out
def dec(K,gs): return ''.join(K.get(g,'?') for g in gs)
def W(K,L):
    f=n=0
    for x in L:
        d=dec(K,x['groups'])
        for w in x['words']:
            n+=1
            if w in d or (len(w)>=5 and w[:-2] in d): f+=1
    return f,n
def V(K,L):
    a=sum(1 for x in L for g in x['groups'] if g in K); b=sum(len(x['groups']) for x in L); return a,b
def shuf(K,i):
    ks=list(K); vs=list(K.values()); return dict(zip(ks,random.Random(1714+i).sample(vs,len(vs))))
def hold(K,path):
    A=[];B=[]
    for ln in open(path,encoding='utf-8'):
        p=ln.rstrip('\n').split('\t')
        if ln.startswith('#B'): B.append((p[1].split(),norm(p[2])))
        elif not ln.startswith('#') and len(p)>=2: A.append((p[0].strip(),norm(p[1])))
    val=[(g,w) for g,w in A if g in K]
    ok=sum(1 for g,w in val if K[g]==w or (len(w)>=4 and lev(K[g],w)<=1))
    db=sum(lev(dec(K,gs),w) for gs,w in B); nb=sum(len(w) for _,w in B)
    return ok,len(val),len(A),(1-db/nb if nb else float('nan'))
if __name__=='__main__':
    L=parse(sys.argv[1],sys.argv[2]); H=sys.argv[3] if len(sys.argv)>3 else None
    for name,K in (('F (Fable lot 5)',loadF()),('C (C03/C04 envoyée)',loadC())):
        f,n=W(K,L); a,b=V(K,L)
        ws=[]
        for i in range(200):
            s=shuf(K,i); fs,_=W(s,L); ws.append(fs/n if n else 0)
        print('%s : %d valeurs ; pages %s ; lignes %d'%(name,len(K),sys.argv[2],len(L)))
        print('  W = %d/%d = %.3f ; témoins 200 : moy %.3f max %.3f ; V = %d/%d = %.3f'%(f,n,f/n if n else 0,sum(ws)/200,max(ws),a,b,a/b if b else 0))
        if H:
            ok,nv,na,hb=hold(K,H); print('  Ha précision %d/%d = %.3f (couverture %d/%d) ; Hb lettres = %.3f'%(ok,nv,ok/nv if nv else 0,nv,na,hb))
