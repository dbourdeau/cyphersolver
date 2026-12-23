"""W2 keyword hunt (22 Dec 2026). Every candidate keyword -> Playfair square (keyword, then the rest, I=J).
Scored on part 2 (VPZFI...UZSTX, lost letters at the typed gaps 'L LBH' and 'CQL T') and on part 1 with its best lost-letter
position inside or after KUES (4 positions), English quadgrams per scored quadgram. Writes every try with its score."""
import sys,json,os
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
from w2_decode import square,dec
Q=json.load(open(os.path.join(HERE,'quadgrams.json')))
QQ=Q['q'];FL=Q['floor']   # English 4-grams (quadgrams.json), not committed, as in work/README.md
def sc(t):
    v=[QQ.get(t[i:i+4],FL) for i in range(len(t)-3) if '?' not in t[i:i+4]];return sum(v),len(v)
P2='VPZFIAWRABSFTLMRMBUYFFDSYSFOCAL?LBHLWHUNPVPAGRECTICQL?TUZSTX'
P1=['YPXBXLPQAMLSOBP'+g+'ZYFUZ' for g in ('?KUES','K?UES','KU?ES','KUE?S','KUES?')]
def score(sq):
    d2=''.join(dec(sq,P2));s2,n2=sc(d2)
    best=None
    for p in P1:
        q=p if len(p)%2==0 else p+'?'
        d1=''.join(dec(sq,q));s1,n1=sc(d1)
        if best is None or s1/n1>best[0]: best=(s1/n1,d1)
    return (s2+best[0]*0)/n2, best[0], d2, best[1]
if __name__=='__main__':
    words=[w.strip().upper() for w in open(sys.argv[1]) if w.strip()]
    seen={};out=open(sys.argv[2],'w')
    for w in words:
        sq=square(w)
        if sq in seen: continue
        seen[sq]=w;a,b,d2,d1=score(sq)
        out.write(f'{a:.3f}\t{b:.3f}\t{w}\t{sq}\t{d1}\t{d2}\n')
    print(len(words),len(seen))
