"""Brig. Tipp (O4): lost-letter positions in BWNG and keyword tries. Scores per scored quadgram."""
import sys,json,os
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(HERE,'..','w2'))
from w2_decode import square,dec
Q=json.load(open(os.path.join(HERE,'quadgrams.json')))
QQ=Q['q'];FL=Q['floor']   # English 4-grams, not committed
def sc(t):
    v=[QQ.get(t[i:i+4],FL) for i in range(len(t)-3) if '?' not in t[i:i+4]];return sum(v)/len(v)
CT='TGGDPNDNQGTPFBULKPPCPFUAZSXNGBAQUKQIDPQNMXDPM'   # J read as I
VAR={'typed':CT+'BWNGUREND'}
for i in range(5): VAR['BWNG pos%d'%i]=CT+'BWNG'[:i]+'?'+'BWNG'[i:]+'UREND'
def best(sq):
    r=[]
    for k,v in VAR.items():
        q=v if len(v)%2==0 else v+'?'
        d=''.join(dec(sq,q));r.append((sc(d),k,d))
    return max(r)
if __name__=='__main__':
    if sys.argv[1]=='show':
        sq=square(sys.argv[2])
        for k,v in VAR.items():
            q=v if len(v)%2==0 else v+'?';d=dec(sq,q);print(k.ljust(10),round(sc(''.join(d)),3),' '.join(d))
    else:
        seen={};o=open(sys.argv[2],'w')
        for w in open(sys.argv[1]):
            w=w.strip().upper()
            if not w: continue
            sq=square(w)
            if sq in seen: continue
            seen[sq]=w;s,k,d=best(sq);o.write(f'{s:.3f}\t{w}\t{sq}\t{k}\t{d}\n')
        print(len(seen))
