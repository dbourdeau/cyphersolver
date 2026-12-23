"""cv4.py EXCLUE [wl] : validation croisee, une piece hors apprentissage ; mesure = measure_r3 (inchangee) avec une cle par occurrence."""
import sys,os,subprocess,collections
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,W+'/tools')
import k4lib as k
E=W+'/../../'; O=E+'deboli-1786/clairs-269/3865/'
def pairs():
    D=E+'deboli-1784/systeme-2084/'
    P=[('z2_055',O+'learn/z2_055_chiffre.txt',O+'learn/z2_055_clair_269.txt',None),('2406',D+'transcriptions/A1-2406-157R.txt',D+'CLAIRS-APPRENTISSAGE.txt','P1'),
       ('0407',D+'transcriptions/A2-0407-169R.txt',D+'CLAIRS-APPRENTISSAGE.txt','P2'),('2207',D+'transcriptions/V-2207.txt',D+'CLAIR-V-2207.txt','A')]
    for l in open(W+'/tools/pairs.sh'):
        if l[:3] in('A3=','N4='):
            for x in l.split('"')[1].split():
                a,b=x.split(':'); P.append(('_'.join(os.path.basename(a).split('_')[:2]),O+a,O+b,None))
    return P
def main():
    EXC=sys.argv[1]; wls=[float(x) for x in sys.argv[2].split(',')]; K0=k.read_key(sys.argv[3]); T=sys.argv[4]; BON=float(sys.argv[5])
    P=pairs(); tr=[(k.rd_cip(a),k.rd_clr(b,t)) for n,a,b,t in P if n!=EXC]
    import pickle
    pk=T+'/D_'+EXC+'.pkl'
    if os.path.exists(pk): D=pickle.load(open(pk,'rb'))
    else:
        D=k.learn(tr,K0,log=lambda x:print(EXC,x,flush=True)); pickle.dump(D,open(pk,'wb'))
    lex=k.load_lex(E+'stmauris-granvelle-1548/lex/fr.json.gz')
    lx=collections.Counter(lex); 
    for _,c in tr:
        for w in c.split(): lx[w]+=20
    lm=k.LM([c for _,c in tr],lex)
    _,ci,cl,_=[p for p in P if p[0]==EXC][0]; gs=k.rd_cip(ci)
    for inf in (True,):
      for wl in wls:
        d=k.Decoder(D,lm,lx,wl,inf,BON); c,out=d.decode(gs)
        tag="%s_%s_%s"%(EXC,wl,BON); score(out,cl,T+'/'+tag,tag)
        if inf and wl==wls[0]: open(T+'/'+tag+'.dec','w').write(''.join(v for g,v,s in out))
def score(out,cl,stem,tag,pr=True):
    """ecrit une cle par occurrence (jetons 10001...) et appelle measure_r3 sans la modifier"""
    with open(stem+'.key','w') as f, open(stem+'.cip','w') as h:
        toks=[]
        for i,(g,v,s) in enumerate(out):
            if s=='N': continue
            t=str(10001+i); toks.append(t); f.write(t+'\t'+(v.replace(' ','') or 'NUL')+'\n')
        for i in range(0,len(toks),15): h.write('L '+' '.join(toks[i:i+15])+'\n')
    r=subprocess.run([sys.executable,'-I','-B',O+'tools/measure_r3.py','k3865',stem+'.key',stem+'.cip',cl,'fr','0'],capture_output=True,text=True).stdout.splitlines()
    if pr: print(tag,r[1][-60:] if len(r)>1 else r,r[0][-40:],flush=True)
    return r
if __name__=='__main__': main()
