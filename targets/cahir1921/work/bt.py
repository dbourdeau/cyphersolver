"""Brig. Tipp (O4): lost-letter positions in BWNG and keyword tries. Scores per scored quadgram.
usage: python3 bt.py show PAKSTER   or   python3 bt.py tries wordlist_all.txt OUT   (needs quadgrams.json; see README.md)"""
import sys,json,os
A25='ABCDEFGHIKLMNOPQRSTUVWXYZ'
HERE=os.path.dirname(os.path.abspath(__file__))
def square(w):
    o=[]
    for c in w.upper().replace('J','I'):
        if c in A25 and c not in o:o.append(c)
    return ''.join(o+[c for c in A25 if c not in o])
def dec(sq,ct):
    pos={c:divmod(i,5) for i,c in enumerate(sq)};o=[]
    for i in range(0,len(ct)-1,2):
        a,b=ct[i],ct[i+1]
        if '?' in (a,b): o.append('??');continue
        (ra,ca),(rb,cb)=pos[a],pos[b]
        if ra==rb:o.append(sq[ra*5+(ca-1)%5]+sq[rb*5+(cb-1)%5])
        elif ca==cb:o.append(sq[((ra-1)%5)*5+ca]+sq[((rb-1)%5)*5+cb])
        else:o.append(sq[ra*5+cb]+sq[rb*5+ca])
    return o
QG=os.path.join(HERE,'quadgrams.json')   # English 4-grams, not committed; needed for scores only
Q=json.load(open(QG)) if os.path.exists(QG) else None
def sc(t):
    if Q is None: sys.exit('quadgrams.json is not here: see README.md')
    QQ=Q['q'];FL=Q['floor']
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
