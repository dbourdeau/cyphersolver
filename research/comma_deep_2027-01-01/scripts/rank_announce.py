"""Drops sentences that many books share (textbooks, prayers). usage: rank_announce.py announce.tsv out.tsv
A row is kept with the number of other books that have three words in a row in common with it within 60 letters of the anchor, one word at least of 6 letters. Sorted: fewest books first, then oddness of the lines beside it."""
import sys,collections,re
R=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf8')];G=collections.defaultdict(set);Q=[]
for r in R:
    w=[z[:6] for z in r[9-1][30:170].split() if len(z)>2] if len(r)>8 else [];r.append('') if len(r)<9 else None
    s={' '.join(w[i:i+3]) for i in range(len(w)-2) if max(map(len,w[i:i+3]))>=6};Q.append(s)
    for z in s:G[z].add(r[3])
O=[]
for r,s in zip(R,Q):
    n=max([len(G[z]-{r[3]}) for z in s] or [0]);O.append([n]+r)
O.sort(key=lambda r:(min(r[0],3),-float(r[1])));open(sys.argv[2],'w',encoding='utf8',newline='\n').writelines('\t'.join(map(str,r))+'\n' for r in O)
c=collections.Counter((r[3],'alone' if r[0]==0 else '1-2' if r[0]<3 else '3+') for r in O)
for k in dict.fromkeys(r[3] for r in O):print(k,{z:c[k,z] for z in('alone','1-2','3+')})
