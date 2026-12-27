"""The tests: python3 -I scripts/heldout.py
1 the two transcriptions compared sign by sign   2 the frozen key of letter F on letter M, with 1,000 shuffled keys
3 the same key on the one ciphered word of 10/20 April 1675 in the States General's register, which has no gloss."""
import os,re,random,difflib,hashlib
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fz=open(D+'/verification/key_F_frozen.tsv','rb').read();print('sha256 of the frozen key',hashlib.sha256(fz).hexdigest())
K={l.split('\t')[0]:l.split('\t')[1] for l in fz.decode().splitlines()}
W=[l.rstrip('\n').split('\t') for l in open(D+'/clerk_glosses.tsv',encoding='utf-8')][1:]
a=[s for w in W for s in w[2].split()];b=[]
for l in open(D+'/verification/second_transcription.tsv',encoding='utf-8').read().splitlines()[1:]:
    for run in re.findall(r'\{(.*?)\}',l.split('\t')[4]): b+=[re.sub(r'\?.*','',t) for t in run.split() if not t.startswith('/')]
same=sum(m.size for m in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks())
print('signs: first copy',len(a),'second copy',len(b),'the same',same)
def score(k):
    ok=n=w=0
    for d,line,s,g in W:
        if d!='M':continue
        s=s.split();v=''.join(k.get(x,'?') for x in s);g=g.replace('v','u')
        ok+=sum(m.size for m in difflib.SequenceMatcher(None,v,g,autojunk=False).get_matching_blocks());n+=len(s);w+=v==g
    return ok,n,w
ok,n,w=score(K);print(f'letter M, frozen key: {ok} of {n} signs agree with the clerk ({ok/n:.3f}); {w} of {sum(x[0]=="M" for x in W)} words letter for letter')
best=0
for i in range(1000):
    v=list(K.values());random.Random(i).shuffle(v);best=max(best,score(dict(zip(K,v)))[0])
print(f'best of 1,000 shuffled keys: {best} of {n} ({best/n:.3f})')
print('register, 10/20 April 1675: 27 11 41 31 19 6 21 49 ->',''.join(K[x] for x in '27 11 41 31 19 6 21 49'.split()))
