"""Stricter look at orders.tsv. usage: rank_orders.py orders.tsv
Kept: no more than 1 known pair forwards, known pairs in the other order for 22% or more of the pairs, 80% of the longer words different, no lists of numbers. Same rule for the controls."""
import sys,re,collections
C=collections.Counter();O=[]
for l in open(sys.argv[1],encoding='utf8'):
    r=l.rstrip('\n').split('\t');k=r[4]
    if 'line' in k:
        if 'up' not in k:continue
    t=[w for w in re.findall(r'[^\W\d_]{3,}',r[10].lower())]
    if len(t)<8 or len(set(t))/len(t)<.8 or float(r[2])>1 or float(r[1])/max(1,float(r[3]))<.22 or float(r[1])<4:continue
    if sum(bool(re.fullmatch('[ixulc]+',w)) for w in t)>.15*len(t):continue
    C[k]+=1;O.append((round(float(r[1])/float(r[3]),2),k,r[7][-26:],r[6],r[8][:10],r[10][:230]))
print(dict(C));O.sort(key=lambda r:-r[0])
for k in('rev words','every second','lines up'):
    print('==',k)
    for r in [o for o in O if o[1]==k][:24]:print(*r)
