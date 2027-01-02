"""What sylscan.py would catch: real lines with every word's syllables put in reverse order, then 0%, 5% or 10% of letters misread. usage: recall_syl.py data_file vocab_dir
Prints the share of lines with 2+ and 3+ turned words found (a false line with 3+ is rarer than 1 in a million)."""
import sys,gzip,json,re,random,numpy as np
import core,sylscan
f,v=sys.argv[1:3];df=np.load(v+'/df.npy',mmap_mode='r');g=random.Random(4);L=[];out=np.zeros((1000,6),np.int64);form=np.zeros((1000,16),np.uint8)
for n,s in enumerate(gzip.open(f,'rt',encoding='utf8')):
    if n>=80:break
    A=[l[6] for p in json.loads(s)['pages'] for l in p['l'] if 30<=len(l[6])<=70 and re.fullmatch(r'[a-z .]+',l[6])]
    L+=g.sample(A,min(12,len(A)))
def turn(w):
    S=re.findall(r'[^aeiouy]*[aeiouy](?:[^aeiouy]+$|[^aeiouy](?=[^aeiouy]))?',w);return ''.join(S[::-1]) if ''.join(S)==w else w
print(len(L),'lines; e.g.',L[0],'->',' '.join(turn(w) for w in L[0].split()))
for e in(0,.05,.1):
    c=[]
    for l in L:
        t=' '.join(turn(w.strip('.')) for w in l.split());t=''.join(g.choice('aeiounmrtscl') if ch!=' ' and g.random()<e else ch for ch in t)
        k=sylscan.scan(core.enc(t),df,5,out,form);c.append(sum(out[i,2]==0 for i in range(k)))
    c=np.array(c);print(f'misread {e:.0%}: words per line {c.mean():.2f}, lines with 2+ {np.mean(c>=2):.0%}, 3+ {np.mean(c>=3):.0%}')
    for w in(3,6):
        q=np.array([c[i:i+w].sum() for i in range(0,len(c)-w,w)]);print(f'   passages of {w} lines:',', '.join(f'{m}+ words {np.mean(q>=m):.0%}' for m in(4,5,6,7)))
