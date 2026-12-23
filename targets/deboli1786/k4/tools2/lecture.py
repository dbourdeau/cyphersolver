"""CHOIX.txt + decodage/*.tsv -> lecture/<piece>.tsv (ligne, groupe, classe, valeur) et .txt ; comptes par groupes."""
import collections,glob,os,re
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C={}
for l in open(W+'/lecture/CHOIX.txt'):
    if l[0]=='#' or not l.strip(): continue
    p=l.split()
    for x in p[1:]:
        g,v=x.split('=',1); g,_,n=g.partition('#'); c,_,t=v.partition(':'); C[p[0],g,int(n or 1)]=[c,t,0]
T=collections.Counter()
for f in sorted(glob.glob(W+'/decodage/B*.tsv')):
    b=os.path.basename(f)[:-4]; seen=collections.Counter(); n=collections.Counter(); o=open(W+'/lecture/'+b+'.tsv','w'); L=collections.OrderedDict()
    for l in open(f):
        a,g,v,s=l.rstrip('\n').split('\t'); seen[a,g]+=1; k=(a,g,seen[a,g])
        if k in C: c,t,_=C[k]; C[k][2]=1
        elif s=='N' or (s=='K' and not v): c,t='N',''
        elif s=='K': c,t='S',v
        else: c,t='U',''
        n[c]+=1; o.write('%s\t%s\t%s\t%s\n'%(a,g,c,t)); m={'S':t,'P':t+'~' ,'R':('_' if t[:1]=='_' else '')+'<'+t.lstrip('_')+'>','U':'_[...]','N':''}[c]
        L[a]=L.get(a,'')+m
    o.close()
    with open(W+'/lecture/'+b+'.txt','w') as h:
        h.write('# valeur sure ; probable~ ; <restituee> ; [...] irresolue\n'); [h.write(a+' | '+t.replace('_',' ').strip()+'\n') for a,t in L.items()]
    u=sum(n.values())-n['N']; T+=n; print(b,dict(n),'S+P = %d/%d = %.3f'%(n['S']+n['P'],u,(n['S']+n['P'])/u))
u=sum(T.values())-T['N']; print('total',dict(T),'S+P = %d/%d = %.3f'%(T['S']+T['P'],u,(T['S']+T['P'])/u))
print('non utilises',[k for k,v in C.items() if not v[2]])
