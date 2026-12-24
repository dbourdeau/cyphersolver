"""Writes key.tsv, transcription/ and decryption/ from copy 1 (with the figures settled in key.py) and values.txt.
A value is 'seen' at a place when the clear text of 1757 on that line or a neighbouring one holds it. This is a check of consistency on the text the key comes from, not a test."""
import sys,os,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from key import *
here=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out=sys.argv[1]
st=stream(here+'/copies/g1.txt'); raw=load(here+'/copies/g1.txt')
L=collections.OrderedDict()
for l,t,x in st:
    e=L.setdefault(l,{'s':[],'G':''})
    if t=='G': e['G']=x
    else: e['s'].append((t,x))
ks=list(L); cnt=collections.Counter(); seen=collections.defaultdict(list)
for i,l in enumerate(ks):
    win=norm(' '.join(L[k]['G'] for k in ks[max(0,i-1):i+2]))
    for t,n in L[l]['s']:
        if t=='N':
            cnt[n]+=1
            if n in V and any(a in win for a in forms(n)): seen[n].append(l)
def grade(n): return 'C' if V[n].endswith('?') or not seen[n] else 'A' if len(seen[n])>1 else 'B'
G={n:grade(n) for n in V if cnt[n]}
for d in ('transcription','decryption'): os.makedirs(out+'/'+d,exist_ok=True)
with open(out+'/key.tsv','w',encoding='utf-8') as f:
    f.write('# Munich to Paris, January 1757, BayHStA Gesandtschaft Paris 16, images 13-15 and 22-28. Values cut from the clear text written between the lines in 1757, on two copies of the full-size images. Not tested itself: the key tested is verification/cle-test.tsv.\n')
    f.write('# A = value seen in the clear text at two places or more; B = one place; C = doubtful, not counted. places = times on the pages / times the value is seen in the clear text of the place. (..) = ending the number leaves open.\n')
    f.write('number\tgrade\tvalue\tplaces\twhere\n')
    for n in sorted(G,key=int): f.write('\t'.join([n,G[n],V[n].rstrip('?')+('[?]' if V[n].endswith('?') else ''),'%d/%d'%(cnt[n],len(seen[n])),' '.join(seen[n][:3])])+'\n')
DOC={'24jan':['013L','013R','014L'],'25jan':['014R','015L'],'26jan':['022R','023L','023R','024L','024R','025L','025R','026L','026R','027L','027R','028L']}
SOFT={('013L-08','87'),('023L-27','1040'),('025R-17','57'),('027L-45','97'),('027L-45','1019'),('027R-07','413'),('013R-05','1097')}
import re
for d,hs in DOC.items():
    tr=[];de=[];N=0;K=set()
    for l in ks:
        if l[:4] not in hs: continue
        a=[];b=[]
        for t,x in L[l]['s']:
            if t=='T':
                x=re.sub(r'\[([^\]]*)\]',r'(\1)',x); a.append('{'+x+'}'); b.append('{'+x+'}'); continue
            N+=1;K.add(x); a.append(x+('~' if (l,x) in SOFT else ''))
            b.append(re.sub(r' \(1030.*','',V[x]) if G.get(x) in('A','B') else '['+x+']')
        tr.append(l+'\t'+' '.join(a)); de.append(l+'\t'+' '.join(z if z[0]=='{' else z.replace(' ','_') for z in b))
    open(f'{out}/transcription/{d}.txt','w',encoding='utf-8').write('# From the full-size images. {words}: clear text on the line. n~: doubtful figure. ? : figure not settled. Struck numbers are left out (see verification/fullsize/copies). Line labels: image, half, line.\n'+'\n'.join(tr)+'\n')
    open(f'{out}/decryption/{d}.txt','w',encoding='utf-8').write('# key.tsv, grades A and B, applied by program. [n]: no value of grade A or B. _ joins the words of one value; a,b: the number stands for either.\n'+'\n'.join(de)+'\n')
    print(d,'numbers',N,'distinct',len(K))
c=collections.Counter(G.values()); print('values',dict(c),'places',sum(cnt.values()),'distinct',len(cnt))
print('places with value A or B',sum(k for n,k in cnt.items() if G.get(n) in('A','B')),'value seen in the clear text of the place',sum(len(v) for n,v in seen.items() if G[n]!='C'))
print('no value A or B:',' '.join(sorted((n for n in cnt if G.get(n) not in('A','B')),key=lambda z:int(z.replace('?','0')))))
print('not seen at every place:',' '.join(f'{n}={V[n]}({len(seen[n])}/{cnt[n]})' for n in sorted(G,key=int) if len(seen[n])<cnt[n]))
