"""test_formes.py KEY CORPUS SIGNS... : (1) S(B) contre S(A) et contre 1000 tables où les valeurs de B sont échangées entre signes qui se ressemblent ;
(2) échange de chaque valeur. Lignes à exclure : fichier exclure.txt (une référence par ligne) à côté des signes, s'il existe."""
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import tables5, tables as T, measure_2025 as M
FAM=[('Y0','20','L0'),('gl','g9','gq'),('ql','qp','qq'),('OO','oo','xl','xc','X'),('m','m0'),('3','dd','e9','z','Zt'),('B=','Bz','P'),('bb','b'),('a0','ai','cf')]
raw=open(sys.argv[2],encoding='utf-8').read(); a=raw.find('*** START'); b=raw.find('*** END'); raw=raw[a:b] if a>=0 and b>a else raw
lm=M.LM(M.clean(raw)); K=M.load_key(sys.argv[1]); one=lambda S:{k:M.clean(v.strip('()').split('|')[0]) for k,v in S.items()}
ex=set(); tk=[]
for p in sys.argv[3:]:
    e=os.path.join(os.path.dirname(p),'exclure.txt'); ex=set(open(e).read().split()) if os.path.exists(e) else set()
    tk+=[t.rstrip('?') for l in open(p,encoding='utf-8') if l.strip() and l[0]!='#' and l.split()[0] not in ex for t in l.split()[1:] if not t.startswith(('=','[')) and t.rstrip('?') not in T.NULLS]
S=lambda t:lm.per_char(M.decode(tk,K,t)[0]); A,B=one(T.A),one(T.B); sa,sb=S(A),S(B); g=random.Random(20261225); c=[]
while len(c)<1000:
    t=dict(B)
    for f in FAM:
        v=[B[x] for x in f]; g.shuffle(v); t.update(zip(f,v))
    if t!=B: c.append(S(t))
r=sum(x>=sb for x in c)
print('jetons %d S(A) %.4f S(B) %.4f ; tables échangées : max %.4f, au moins aussi bonnes que B : %d / 1000 ; critère 1 %s'%(len(tk),sa,sb,max(c),r,'PASS' if sb>sa and r<=10 else 'FAIL'))
bad=0
for k,v in T.SWAP.items():
    n=tk.count(k); t=dict(B); t[k]=M.clean(v); d=sb-S(t)
    hors=k in('gq','xc'); res='trop peu' if n<5 else 'confirmé' if d>0 else 'contredit'; bad+=res=='contredit' and not hors
    print('%-3s %s contre %s %4d occ. %+.4f %s%s'%(k,B[k],v,n,d,res,' (hors critère 2 : jugé par les places masquées)' if hors else ''))
print('critère 2 :',bad,'valeur(s) contredite(s) ;','PASS' if bad<=1 else 'FAIL')
