"""Chance test. Key values only from views 223 and 247-249; scored on the runs of all other views (never used for those
values; SG, ALAd, NM, Os came from other views and are left out). 2,000 shuffles of the values
among the signs. Measure: letters lying in words of 3+ letters from the 20,000 commonest forms, and mean trigram log-probability."""
import sys,csv,random
sys.path.insert(0,'../arabe2357'); import score as z
src=open('decode.py',encoding='utf8').read(); K=eval(src[src.index("K=")+2:src.index("}\n")+1])
for x in ('SG','ALAd','NM','Os','PH I PH'): K.pop(x)
T=[];last=None
for r in csv.DictReader(open('runs.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    if r['view'] in ('223','247','248','249'): last=None; continue
    s=[g.rstrip('?') for g in r['signs_right_to_left'].replace('PH I PH','{}').split() if g!='|']; k=(r['view']+r['page'],int(r['line']) if r['line'].isdigit() else -9)
    if last and k[0]==last[0] and k[1]==last[1]+1 and not r['words_before'] and T: T[-1]+=s      # run goes on to the next line
    else: T.append(s)
    last=k if not r['words_after'] else None
G=[g for t in T for g in t if g in K]; print('runs',len(T),'signs with a value',len(G),'of',sum(g!='{}' and g[0]!='{' for t in T for g in t))
def dec(k): return [p for t in T for p in ''.join(k.get(g,'_') if g[0]!='{' else '|' for g in t).split('|') if p]
def sc(k):
    p=[x.translate(z.CL) for x in dec(k)]; return sum(max(z.cover(q) for q in ({x,x[1:]} if x[0]=='و' else {x})) for x in p),z.lp(p)
real=sc(K); u=sorted(set(G)); v=[K[g] for g in u]; R=random.Random(1224); o=[]
for _ in range(2000): R.shuffle(v); o.append(sc(dict(zip(u,v))))
for i,n in enumerate(('letters in words','trigram')):
    a=[x[i] for x in o]; m=sum(a)/len(a); sd=(sum((x-m)**2 for x in a)/len(a))**.5
    print(n,'real %.3f'%real[i],'shuffled mean %.3f max %.3f'%(m,max(a)),'z %.1f'%((real[i]-m)/sd),'at or above:',sum(x>=real[i] for x in a),'of 2000')
