# Fiche après mesure : mots sûrs avec la clé v5 (v4 + 10 codes lus sur 188, page dépensée). Règle v3 inchangée :
# mot sûr = toutes ses lettres dans un bloc identique du décodage (difflib) ; lettre double omise tolérée ; tout le reste = trou.
import difflib
from dec4 import *
import post188
ADD={'848':'stato','577':'negotiato','578':'negotio','550':'ministri','807':'roma','498':'heretici','385':'congregatione','702':'offitio','203':'ancora','282':'ambasciatore'}
K4=json.load(open('KEY-SYSA-v4.json')); K5=json.loads(json.dumps(K4)); lo=min(K4['logfreq'].values())
for t,v in ADD.items(): K5['values'][t]=v; K5['logfreq'][t]=lo
lm=LM([nw(p)[0] for _,_,p in pp()])
def words(dec,p):
    P,E=nw(p); ok=[False]*len(P)
    for b in difflib.SequenceMatcher(None,dec,P,autojunk=False).get_matching_blocks():
        for j in range(b.b,b.b+b.size): ok[j]=True
    for j in range(len(P)):
        if not ok[j] and ((j and P[j]==P[j-1] and ok[j-1]) or (j+1<len(P) and P[j]==P[j+1] and ok[j+1])): ok[j]=True
    a=0;r=[]
    for e in sorted(E): r.append((P[a:e],all(ok[a:e]))); a=e
    return r
raw=[(n,c,p) for n,c,p in pairs()]; post188.SUBX=[]; raw+=post188.pp188()
sub={n:p for n,_,p in pp()}
out=[];T={}
for n,c,p in raw:
    L=n.split('.')[0]
    for tag,k in (('v4',K4),('v5',K5)):
        o=decode(c,k,lm,.6,9.,6.,14.,60,2.); w=words(text(o),p); a=T.setdefault((L,tag),[0,0]); a[0]+=sum(x for _,x in w); a[1]+=len(w)
        if tag=='v5':
            out.append('## '+n+'\n'+' '.join('|' if t[0]=='1' and len(t)==2 else (v.upper() if len(t)==3 else v) or '('+t+')' for t,v in o)+'\nTROUS : '+' '.join(x for x,s in w if not s))
            w2=words(text(o),sub.get(n,p).replace('N[ostro] Sig[nore]','Sua Santita')); b=T.setdefault((L,'v5eq'),[0,0]); b[0]+=sum(x for _,x in w2); b[1]+=len(w2)
for tag in ('v4','v5','v5eq'):
    s=[sum(T[L,tag][i] for L in ('92','87','174','188')) for i in (0,1)]
    print(tag,{L:'%d/%d=%.1f'%(*T[L,tag],100*T[L,tag][0]/T[L,tag][1]) for L in ('92','87','174','188')},'tout %d/%d=%.1f'%(*s,100*s[0]/s[1]))
json.dump(K5,open('KEY-SYSA-v5.json','w'),ensure_ascii=False,indent=1,sort_keys=True); open('DECODE-v5.txt','w').write('\n'.join(out)+'\n')
