"""Independent rebuild (this session) of the W2 (Mullinahone, 5 Feb 1921) Playfair decode. Text from
output/irish_ciphers_2026-12-14/waterford1921/transcription.txt; split at the typed 'aaa'; a typed gap may hide a lost letter."""
import sys,os
A25='ABCDEFGHIKLMNOPQRSTUVWXYZ'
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
if __name__=="__main__":
    line=[l for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'transcription_w2_2026-12-14.txt')) if l.startswith('W2')][0].split('\t')[1].strip()
    print('typed:',line)
    p1,p2=line.split(' aaa ')
    w=sys.argv[1] if len(sys.argv)>1 else 'YAPOCK';sq=square(w);print(w,' '.join(sq[i:i+5] for i in range(0,25,5)))
    # variants: gaps as typed in p1 'KUES' (4-letter group) and in p2 'L LBH', 'CQL T'
    def variants(p,gaps):
        out=[]
        for mask in range(2**len(gaps)):
            g=p.split(' ');s=''
            for i,x in enumerate(g):
                s+=x
                if i in gaps and mask>>gaps.index(i)&1: s+='?'
            out.append((mask,s))
        return out
    for name,p,gaps in (('part1',p1,[3]),("part2",p2,[6,11])):
        for m,s in variants(p,gaps):
            d=dec(sq,s if len(s)%2==0 else s+'?');print(name,m,len(s.replace('?','')),' '.join(d))
