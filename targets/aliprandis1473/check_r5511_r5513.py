"""Checks r5511_segments.txt / r5513_segments.txt against prabal-rje's rows (PR #825), counts words, and
runs a shuffled-key control. No network, no images.   python check_r5511_r5513.py [--control]"""
import random,re,sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf8')
H=Path(__file__).resolve().parent; P=H.parent/'sforza1598'/'outside_prabal-rje_2026-11-19'
# display letters that keep a label apart from the plain letter his key gives it
OV={'R5511':{'AG':'H','AP':'p','AY':'Y','AX':'X','BB':'T'},
    'R5513':{'AA':'H','AH':'L','AK':'I','AI':'J','AT':'P','AU':'T','AX':'X'}}
def key(r): return {a[0]:a[2] for a in (l.rstrip('\n').split('\t') for l in open(P/f'key/{r}_p1_key.tsv',encoding='utf8')) if a[0]!='label'}
def rows(r): return [(a[0],a[1:]) for a in (l.split() for l in open(P/f'transcription/{r}_p1_signs.txt',encoding='utf8')) if a and re.fullmatch(r'C\d\d',a[0])]
def show(r,s,k):
    t=''.join('_' if x=='?' else k[x] for x in s)
    return t.replace('pp','p') if r=='R5511' else t
def segs(r): return {a[0]:a[1:] for a in (l.split() for l in open(H/f'{r.lower()}_segments.txt',encoding='utf8')) if a[0]!='#'}
def check(r):
    k={**key(r),**OV[r]}; S=segs(r); bad=0; c=dict(exact=0,bh=0,proposed=0,open=0)
    for n,s in rows(r):
        want=show(r,s,k); got=''.join(t.split('=')[0] for t in S.get(n,[]))
        if want!=got: bad+=1; print(r,n,'MISMATCH\n rows',want,'\n segs',got)
        for t in S.get(n,[]):
            m,_,v=t.partition('=')
            if v=='?': c['open']+=1
            elif not v: c['exact']+=1
            elif len(m)==len(v) and all(a==b or(a=='H' and b in'bh') for a,b in zip(m.lower().replace('h','H'),v)): c['bh']+=1
            else: c['proposed']+=1
            if not v and re.search('[_HYXTLIJP]',m): print('exact token with weak sign',r,n,t)
    n=sum(c.values()); print(r,'rows mismatched',bad,'tokens',n,c,f"exact {c['exact']/n:.1%}; with proposals {(n-c['open'])/n:.1%}")
def control(r,N=200):
    k={**key(r)}; R=rows(r)
    lex=set(w for w in open(H.parent/'sforza1598/cremona_key_f47/test1_R5516/lex_italian.txt',encoding='utf8').read().lower().split() if len(w)>=5)
    ml=max(map(len,lex))
    def cover(k):
        c=n=0
        for _,s in R:
            t=''.join('_' if x=='?' else k[x] for x in s); b=[0]*(len(t)+1)
            for i in range(1,len(t)+1):
                b[i]=b[i-1]
                for L in range(5,min(ml,i)+1):
                    if t[i-L:i] in lex: b[i]=max(b[i],b[i-L]+L)
            c+=b[-1]; n+=len(t)-t.count('_')
        return c/n
    real=cover(k); rnd=random.Random(1); f=list(k); out=[]
    for _ in range(N): v=[k[x] for x in f]; rnd.shuffle(v); out.append(cover(dict(zip(f,v))))
    print(r,f'letters inside lexicon words of 5+ letters: key {real:.1%}; {N} shuffled keys: mean {sum(out)/N:.1%}, max {max(out):.1%} (lexicon {len(lex)} words)')
for r in OV:
    check(r)
    if '--control' in sys.argv: control(r)
