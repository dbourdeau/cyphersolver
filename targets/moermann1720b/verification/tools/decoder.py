# unedited output of the key on the settled transcription + classes per number + key table
import sys,re,glob,os; sys.path.insert(0,'outils')
from cle_finale import PUB,C,S
from collections import Counter,defaultdict
SENS={'632':'heurat','626':'haus','517':'eur churf. drtl','561':'frankreich','573':'gar/ganz','670':'ihro kays. m.','681':'jahr','707':'kein','716':'kayser joseph','1053':'sterben','170':'mu'}
KEEP={'107','50','1121','468','578','861','58','601','715'}
def low(s): return s.strip('?').lower()
K={}
for n,(v,g) in PUB.items(): K[n]=[v,'#3366 '+g,'']
for n in C:
    k=sum(C[n].values()); v=low(C[n].most_common(1)[0][0])
    if n in PUB and (n in KEEP or C[n].most_common(1)[0][0].lower()==PUB[n][0]): K[n][2]=f'confirmed by {k}'; continue
    K[n]=[v,'A' if k>=2 else 'B',('corrects '+PUB[n][0]+'; ' if n in PUB else '')+f'written above the number, {k} place{"s" if k>1 else ""}']
for n,v in SENS.items():
    if n in PUB: continue
    k=sum(S[n].values()) if n in S else 0
    if n in C and n not in('632','626','517','561','670','707','716','1053','573','170','681'): continue
    K[n]=[v,'C',f'written above the number, {k} more place(s) where the copies differ in spelling' if n in C else f'written above the number, {k} place(s), the copies differ in spelling']
for l in open('ajouts.tsv',encoding='utf-8').read().splitlines()[1:]:
    n,v,_,w=l.split('\t'); 
    if n in K and K[n][1] in 'ABC': print('already in key',n,K[n],v); continue
    K[n]=[v,'D',w]
K['720']=['kayserin','C','written above the number, 1 place; "Eleonora" follows in one copy']
K['718'][2]+='; "regierende" at another place'
K['721'][2]+='; "Kayserin Amalia" at three more places, the copies differ'
K['1166'][1]='C'; K['1166'][2]='written above the number, 1 place, pale, both copies with a doubt sign; image 081 left of Wien 151 wants wie'
K['686'][2]+='; image 104 left also has another word above it, not settled'
G152={'853':('ohne','B',1),'81':('i/y','B',1),'108':('bo','A',2),'162':('lo','B',1),'216':('scho','C',1),'763':('littich','B',1),'864':('oesterreich','B',1),'873':('pabst','C',1),'1038':('sohn','B',1),'1050':('schen','C',1),'1112':('teutsch','A',3)}
for n,(v,g,k) in G152.items():
    assert n not in K or n=='853'; K[n]=[v,g,f'written above the number in 1725 (Wien 152), {k} place{"s" if k>1 else ""}'+('; one copy in doubt or spelled otherwise' if g=='C' else '')+('; first proposed here from the context' if n=='853' else '')]
T=re.compile(r'\{[^}]*\}|\[struck:[^\]]*\]|\[\+|\]|(?<![\w])\d+(?:=[^\s\]]+)?|[^\s\]\[{]+|\[[^\]]*\]')
occ=Counter(); 
def go(f):
    cl=Counter(); out=[]; un=Counter()
    for l in open(f,encoding='utf-8').read().splitlines():
        m=re.match(r'^(\d{3}[LR]\.m?\w+): (.*)$',l)
        if not m: out.append(l if not l.startswith('# Settled') else '# Unedited output of the key. "clear text", {value} grade D, <number> without value.'); continue
        o=[];cur=[]
        for t in T.findall(m[2]):
            q=re.match(r'^(\d+)(=.*)?$',t.strip('.,;:?'))
            if q and not t.startswith('{'):
                n=q[1]; occ[n]+=1
                if cur: o.append('"'+' '.join(cur)+'"'); cur=[]
                if n not in K: o.append(f'<{n}>'); cl['open']+=1; un[n]+=1
                elif K[n][1]=='D': o.append('{'+K[n][0]+'}'); cl['D']+=1
                else: o.append(K[n][0].replace(' ','_')); cl['pub' if K[n][1].startswith('#') else 'gloss']+=1
                if q[2]: cl['glossed here']+=1
            elif t.startswith('[struck'): pass
            else: cur.append(t.replace('[+','').strip('{}')) if t not in('[+',']') else None
        if cur: o.append('"'+' '.join(cur)+'"')
        out.append(m[1]+': '+' '.join(o))
    return out,cl,un
if __name__=='__main__':
    os.makedirs('decode',exist_ok=True); tot={}
    for f in sorted(glob.glob('fige/*.txt')):
        o,c,u=go(f); b=os.path.basename(f); open('decode/'+b,'w',encoding='utf-8').write('\n'.join(o)+'\n'); n=sum(v for k,v in c.items() if k!='glossed here'); s=c['pub']+c['gloss']
        print(b,n,dict(c),'valued without grade D',int(1000*s/n)/10,'with grade D',int(1000*(s+c['D'])/n)/10,dict(u)); tot[b]=(n,s,c['D'],c['open'])
    x=[tot[k] for k in tot if 'mar1720' in k]; z=[sum(i) for i in zip(*x)]; print('three letters',z,int(1000*z[1]/z[0])/10,int(1000*(z[1]+z[2])/z[0])/10)
    with open('key.tsv','w',encoding='utf-8') as f:
        f.write('number\tvalue\tgrade\tplaces_here\tbasis\n')
        for n in sorted(K,key=int): f.write('\t'.join([n,K[n][0],K[n][1],str(occ[n]),K[n][2]])+'\n')
    print(len(K),Counter(v[1] for v in K.values()))
