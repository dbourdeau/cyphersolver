import re,random,collections
exec(open('ar4089_transcription.py',encoding='utf8').read())
t=T.split()
val={'L':'t','N':'t','M':'t','O':'t','D':'t','X':'t','U':'t','A':'h','G':'h','T':'t'}
def cls(x): return '?' if x=='?' else 'S' if x=='S' else val.get(x,'u')
def test(t,show=False):
    s=' '.join(t).split(' S ') ; ok=n=0
    for seg in s[1:-1]:
        x=seg.split()
        if '?' in x or not x: continue
        c=''.join(cls(k) for k in x); n+=1
        g=bool(re.fullmatch(r'h?t?u?u',c)); ok+=g
        if show: print(('ok  ' if g else 'NO  ')+seg)
    return ok,n
print(test(t,True))
random.seed(1); base=test(t); r=[]
idx=[i for i,x in enumerate(t) if x not in('S','?')]
for _ in range(5000):
    q=[t[i] for i in idx]; random.shuffle(q); u=t[:]
    for i,x in zip(idx,q): u[i]=x
    r.append(test(u)[0])
print(base, 'shuffled mean',sum(r)/len(r),'p',sum(x>=base[0] for x in r)/len(r))
