# word-by-word cutting; every "sure" word is decoded again from the unchanged table and must equal the text letter for letter
from measure import key
import re
k=key('key_rumpf1676_repo.tsv')
seq=[]
for l in open('transcription.txt',encoding='utf-8'):
    if l[0]=='#': continue
    seq+=[t.strip('?') for t in re.findall(r'\{[^}]*\}|\S+',l)[1:] if t[0]!='{']
# (number of groups, reading, status, raw decode when not sure)
P="""die 3 s|hier 3 r|soo 3 s|langh 5 s|d'overhandt 10 s|gehadt 6 s|hebbende 8 s|fransche 8 s|factie 6 s|haer 4 s|credyt 6 r|meest 5 s|verlooren 9 s|hebbende 8 s|dees 4 s|croon 5 s|licht 5 s|in 2 s|der 3 s|geallieerden 12 s|partey 6 s|interesse 9 s|te 2 s|trecken 7 r|schynt 6 s|te 2 s|syn 3 s|987 1 o|t'eerder 7 s|tot 3 s|meer 4 s|reckelyckheyt 13 s|te 2 s|brengen 7 s|brieven 7 s|van 3 s|d'uyterste 9 s|consequentie 12 p|deese 5 s|croon 5 s|die 3 s|graeve 6 s|Bengt 5 s|Oxenstern 9 s|aen 3 r|305 1 o|aen 3 s|Co: 1 s|geschreeven 11 s|heeft 5 s|fransche 8 s|menees 6 s|verduystert 11 p|[g] 1 x|geworden 8 s|de 2 s|fransce 7 s|factie 6 s|nu 2 s|geschooven 10 s|op 2 s|eenen 5 s|Griepennhelm 12 s|die 3 s|meede 5 s|oorsaecke 9 s|soude 5 s|syn 3 s|hollantsche 11 s|contante 8 p|effecten 8 s|coopluyden 10 s|alhieer 7 s|vrywilligh 10 p|afgeparst 9 p|syn 1 s|geworden 8 s"""
i=0;cnt={};out=[]
for w in P.split('|'):
    a,n,st=w.rsplit(' ',2);n=int(n);g=seq[i:i+n];i+=n
    d=''.join(k.get(x) if k.get(x) is not None else '(%s)'%x for x in g)
    nn=lambda s:re.sub('[^a-z]','',s.lower()).replace('v','u').replace('j','i')
    if st=='s': assert nn(d)==nn(a),(a,d,g)
    cnt[st]=cnt.get(st,0)+1;out.append((a,st,d,' '.join(g)))
assert i==len(seq),(i,len(seq))
for o in out: print('\t'.join(o))
tot=sum(v for q,v in cnt.items() if q!='x')
print('#',cnt,'groups',len(seq),'words',tot,'sure %.3f'%(cnt['s']/tot))
print('# different numbers',len(set(seq)),'without value',sorted({x for x in seq if x not in k}))
