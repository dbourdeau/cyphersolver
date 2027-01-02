"""Lines with three or more unmarked words of 4+ letters and no vowel at all (a e i o u y), not Roman numerals, not one word repeated; or two of 6+ letters, or five of 4+ within three lines. usage: bare2.py flat_dir out.tsv workers"""
import fl,re,sys
W=re.compile(r'(?<![^\s.,·:;/])[bcdfghjklmnpqrstxz]{4,14}(?![^\s.,·:;/])')
NO=re.compile(r'[ixlcdmjs]+$|.*(.)\1\1|(?:scdm|qntl|spms|nrms|dnms|xpst|qdms|ndlr|mgfr|srcs)$')
def work(f):
    R=[]
    for b in fl.books(f):
        t='\n'.join(b.L).lower();H={}
        for m in W.finditer(t):
            if NO.match(m.group()):continue
            H.setdefault(b.line(m.start()),[]).append(m.group())
        u=-9
        for n in sorted(H):
            q=[w for k in range(n,n+3) for w in H.get(k,[])] ;s=set(H[n]);a=len(s)>=3 or sum(len(w)>=6 for w in s)>=2;c=len(set(q))>=5
            if (a or c) and n>u and len(set(''.join(q)))>=7:
                u=n+2;R.append((len(set(q)),sum(map(len,set(q))),*b.head(),b.PG[n],n,' / '.join(b.L[n:n+3])[:260]))
    return R
if __name__=='__main__':fl.run(work,sys.argv[1],sys.argv[3],sys.argv[2],key=lambda r:(-r[0],-r[1]))
