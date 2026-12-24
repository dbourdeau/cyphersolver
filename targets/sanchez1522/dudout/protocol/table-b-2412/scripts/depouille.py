"""depouille.py CORRIGE JUGE1 JUGE2 : une place compte si les deux juges donnent la même lettre (u=v, i=y=j sauf pour y contre i, c=ç) et aucun « ? »."""
import sys,collections
rd=lambda p:[l.rstrip('\n').split('\t') for l in open(p,encoding='utf-8') if l.strip()]
n=lambda x:{'v':'u','ç':'c','j':'i'}.get(x.strip().lower(),x.strip().lower())
K,a,b=map(rd,sys.argv[1:]); assert len(K)==len(a)==len(b); R=collections.defaultdict(collections.Counter)
for k,x,y in zip(K,a,b):
    assert k[0]==x[0]==y[0]; f=k[3] if k[3] in('gq','xc') else 'leurres'; p,q=n(x[1]),n(y[1])
    R[f]['places']+=1
    if '?' in(p,q): R[f]['indécis']+=1
    elif p!=q: R[f]['désaccord']+=1
    else: R[f]['jugées']+=1; R[f]['comme B' if p==n(k[4]) else 'autre : '+p]+=1
    if f!='leurres' and not(p==q==n(k[4])): print(*k,'|',x[1:],y[1:])
for f,c in R.items(): print(f,dict(c),'%.1f %% comme B'%(100*c['comme B']/max(1,c['jugées'])))
for f in('gq','xc'):
    c=R[f]; j,s=c['jugées'],c['comme B']; print(f,'=','q' if f=='gq' else 'x',':','TROP PEU' if j<5 else 'CONFIRMÉ' if s>=.9*j else 'CONTREDIT' if s<=.5*j else 'OUVERT')
c=R['leurres']; print('contrôle des juges :','VALIDE' if c['comme B']>=.85*c['jugées'] and c['jugées']>=.6*c['places'] else 'NON VALIDE')
