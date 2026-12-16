from layout import *
from string import ascii_lowercase as abc
import random,re
def clip(T,k=0,r=False,split=False):
    a=[]
    for t in T:
        t=t[k:]
        i=next((x for x in range(len(t))if t[x:x+2]==[43,34]),None)
        if split and i is not None:
            rows=[t[:i],t[i+2:]]
        else:rows=[t]
        a.extend([(u[::-1]if r else u)for u in rows])
    return a
def write(dest,T):
    Path(dest+'.tok').write_text(''.join(fmt(t)+'\n'for t in T))
def main():
 for name,T in [('photo',p),('wff',w)]:
    for k in [0,4]:
        for r in [False,True]:
            for split in [False,True]:
                write(name+str(k)+('r' if r else 'f')+('s'if split else 'n'),clip(T,k,r,split))
 for i,lang in enumerate(['fr','en','de']):
    ans=''.join(Path(lang+'.answer').read_text().split())
    rng=random.Random(i+165)
    tlist=[];keylist=sorted(set(sum(p,[])));rng.shuffle(keylist)
    n=0
    for j,(t,v)in enumerate(zip(p,m)):
        pre=(''.join(abc[x%26]for x in v)+'pzti')[:4]
        pos=next((x for x in range(len(t))if t[x:x+2]==[43,34]),len(t)//2)
        text=ans[n:n+len(t)-10];n+=len(text)
        tlist.append(pre+text[:pos-8]+str(1825+j*8).rjust(4,'0')+'--'+text[pos-8:])
    # Two equal delimiters are two tokens. Make all 10 digits and 24 letters
    # occur while maintaining the length and the four-letter prefix.
    preletters=[chr(i+97) for i in range(26) if chr(i+97) not in 'xz']
    data=(''.join(tlist)).replace('x','s').replace('z','s')
    missing=sorted(set(preletters+list('0123456789'))-set(data))
    texts=[];f=Counter(data)
    for t in tlist:
        t=t.replace('x','s').replace('z','s')
        s=''
        for j,c in enumerate(t):
            if j<4 and missing and f[c]>1:
                f[c]-=1;c=missing.pop()
            s+=c
        texts.append(s)
    assert not missing and len(set(''.join(texts)))==35 and list(map(len,texts))==list(map(len,p))
    key=dict(zip(sorted(set(''.join(texts))),keylist))
    assert len(key)==35
    for k in [0,4]:
        write('control'+lang+str(k),[[key[c]for c in t[k:]]for t in texts])
        Path('control'+lang+str(k)+'.ans').write_text(' '.join(re.sub('[0-9]','#',t[k:]).replace('-','_')for t in texts))
if __name__=='__main__':main()
