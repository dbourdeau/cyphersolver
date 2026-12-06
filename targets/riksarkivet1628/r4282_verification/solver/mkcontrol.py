"""Make a control: Latin plaintext of given length enciphered with a random homophonic key of nsym signs, homophones
picked avoiding the last-used one, with err% sign errors. usage: mkcontrol.py plaintext.txt nletters nsym err seed out"""
import sys,random,collections
import os; sys.path.insert(0,os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','..')))
from lang import lm
src,n,nsym,err,seed,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
rnd=random.Random(seed)
pt=lm.norm(open(src,encoding='utf8').read(),'latin',spaces=False)
st=rnd.randrange(0,max(1,len(pt)-n)); pt=pt[st:st+n]
cnt=collections.Counter(pt); letters=sorted(cnt)
# allocate homophones: 1 each, remainder by largest count per homophone
alloc={l:1 for l in letters}
for _ in range(nsym-len(letters)):
    l=max(letters,key=lambda l:cnt[l]/alloc[l]); alloc[l]+=1
signs=list('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789')[:nsym]; rnd.shuffle(signs)
key={}; i=0
for l in letters: key[l]=signs[i:i+alloc[l]]; i+=alloc[l]
last={}; ct=[]
for ch in pt:
    opts=[s for s in key[ch] if s!=last.get(ch)] or key[ch]
    s=rnd.choice(opts) if rnd.random()<0.85 else rnd.choice(key[ch]); last[ch]=s
    if rnd.random()<err: s=rnd.choice(signs)
    ct.append(s)
open(out,'w').write(''.join(ct)); open(out+'.pt','w').write(pt); open(out+'.key','w').write(repr(key))
print('alloc',alloc)
