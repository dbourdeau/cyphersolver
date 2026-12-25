"""mes265.py CLAIRDIR TMP [NTEM]  : mesure unique contre le clair (regle : PREREG-265.md). Piece X -> CLAIRDIR/X*.txt (une ou plusieurs lettres de la date).
Trois notes par piece, toutes par measure_r3.py inchangee : K4 (decodage hache), STRICT (lecture S+P ; R et U = sans valeur), LARGE (S+P+R)."""
import sys,os,re,glob,random,subprocess,pickle,multiprocessing as mp
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(H); sys.path[:0]=[W+'/tools']
import k4lib as k, cv4, k4final as f4
CD,TMP=sys.argv[1:3]; NT=int(sys.argv[3]) if len(sys.argv)>3 else 200; SEED=20261223
M3=cv4.O+'tools/measure_r3.py'
def nm(s): return re.sub(r'(.)\1+',r'\1',k.nrm(s).replace(' ',''))
def head(pat,txt):
    """debut du clair : distance d'edition semi-globale du debut decode (60 lettres) sur tout le clair, a rebours ; (distance, position)"""
    p=pat[::-1]; t=txt[::-1]; prev=list(range(len(p)+1)); best=(prev[-1],0)
    for j,c in enumerate(t,1):
        cur=[0]
        for i,x in enumerate(p,1): cur.append(min(prev[i]+1,cur[i-1]+1,prev[i-1]+(x!=c)))
        prev=cur; best=min(best,(cur[-1],j))
    return best[0],len(txt)-best[1]
def one(a):
    p,mode,i,out=a
    if mode=='K4' and i>=0:
        D=f4.shuf(pickle.load(open(W+'/key/K4.pkl','rb')),i); lm,lx=f4.ctx(D); _,out=k.Decoder(D,lm,lx,f4.WL,True,f4.BON).decode(k.rd_cip(CIP[p]))
    elif i>=0:
        r=random.Random(SEED*1000+i); ix=[n for n,(g,v,s) in enumerate(out) if s=='K']; vs=[out[n][1] for n in ix]; r.shuffle(vs); out=list(out)
        for n,v in zip(ix,vs): out[n]=(out[n][0],v,'K')
    pat=nm(''.join(v for g,v,s in out))[:60]; B=[]
    for c in sorted(glob.glob(CD+'/'+p.split('_')[0]+'*.txt')):
        ws=re.findall(r'\w+','\n'.join(l for l in open(c,encoding='utf-8') if l[0]!='#')); ns=[nm(w) for w in ws]; d,q=head(pat,''.join(ns)); pos=0; bw=(1e9,0)
        for n,w in enumerate(ns): bw=min(bw,(abs(pos-q),n)); pos+=len(w)
        B.append((d,c,bw[1],ws))
    d,c,n0,ws=min(B); st='%s/%s_%s_%d'%(TMP,p,mode,i)
    open(st+'.clr','w').write(' '.join(ws[n0:]))
    with open(st+'.key','w') as f, open(st+'.cip','w') as h:
        tk=[]
        for n,(g,v,s) in enumerate(out):
            if s=='N': continue
            t=str(10001+n); tk.append(t)
            if v.strip() or mode=='K4': f.write(t+'\t'+(v.replace(' ','') or 'NUL')+'\n')   # K4 : meme convention qu'au test A (vide = nul)
        for n in range(0,len(tk),15): h.write('L '+' '.join(tk[n:n+15])+'\n')
    r=subprocess.run([sys.executable,'-I','-B',M3,'k3865',st+'.key',st+'.cip',st+'.clr','fr','0'],capture_output=True,text=True).stdout
    return p,mode,i,int(re.search(r'lus (\d+)',r)[1]),int(re.search(r'alignée\) (\d+)',r)[1]),d,os.path.basename(c),n0
def rd(fn): return [l.rstrip('\n').split('\t') for l in open(fn)]
CIP={os.path.basename(x)[:-4]:x for x in glob.glob(W+'/transcription/*.txt')}
def main():
    os.makedirs(TMP,exist_ok=True); J=[]
    ps=[p for p in sorted(CIP) if glob.glob(CD+'/'+p.split('_')[0]+'*.txt')]
    for p in ps:
        K=[(g,v.replace('_',' '),s) for a,g,v,s in rd(W+'/decodage/'+p+'.tsv')]; V={'K4':K}
        if os.path.exists(W+'/lecture/'+p+'.tsv'):
            L=rd(W+'/lecture/'+p+'.tsv')
            for m,ok in (('STRICT','SP'),('LARGE','SPR')): V[m]=[(g,v.replace('_',' ') if c in ok else '','N' if c=='N' else 'K' if c in ok else '?') for a,g,c,v in L]
        for m,o in V.items(): J+=[(p,m,i,o) for i in range(-1,NT)]
    with mp.get_context('spawn').Pool(8) as P: R=P.map(one,J,chunksize=4)
    for m in ('K4','STRICT','LARGE'):
        X=[r for r in R if r[1]==m]
        if not X: continue
        for p in ps+['TOTAL']:
            def s(i):
                Y=[r for r in X if r[2]==i and p in(r[0],'TOTAL')]; return sum(r[3] for r in Y),sum(r[4] for r in Y)
            a,b=s(-1); T=sorted(u/max(1,n) for u,n in map(s,range(NT))) or [0]
            x=[r for r in X if r[0]==p and r[2]==-1]
            print('%s\t%s\t%d/%d = %.4f\ttemoins max %.4f mediane %.4f\tmarge %.4f\t%s'%(m,p,a,b,a/max(1,b),T[-1],T[len(T)//2],a/max(1,b)-T[-1],x[0][5:] if x else ''))
if __name__=='__main__': main()
