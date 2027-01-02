#!/usr/bin/env python3
"""Test of the key made from Gronsveld's letters of 1747 and 1748 on the letters of Gebler; the same program as y1748.py of gronsveld1747.
gebler.py read FILE          : what the key gives, sign by sign, and how many signs have a value
gebler.py score FILE CLEAR   : cosine of letter 4-grams with the office decipherment, against 500 keys with the letter values and the word values shuffled
Files: 'page.line: signs', ^ caret, _ underline, "clear words"."""
import csv,sys,re,random,unicodedata,math,pathlib,collections
H=pathlib.Path(__file__).resolve().parent
K={r['code']:(r['value'],r['series']) for r in csv.DictReader(open(H/'key.tsv',encoding='utf-8'),delimiter='\t')}
def lines(f):
    for l in open(f,encoding='utf-8'):
        m=re.match(r'(\S+\.\d+): (.*)$',l)
        if m: yield m[1],re.findall(r'"[^"]*"|\S+',m[2])
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if 'a'<=c<='z'); return s.replace('y','ij').replace('ae','aa').replace('z','s').replace('v','u').replace('j','i')
def grams(s): return collections.Counter(s[i:i+4] for i in range(len(s)-3))
def cos(a,b): return sum(a[g]*b[g] for g in a)/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()) or 1)
def signs(f): return [t.strip('.,;:') for _,l in lines(f) for t in l if t[0]!='"' and re.match(r'[\^_]?\d',t)]
def text(S,K): return norm(''.join(K[s][0] if s in K else '' for s in S))
if __name__=='__main__':
    f=sys.argv[2]; S=signs(f); n=sum(s in K for s in S); L=[s for s in S if s.isdigit() and int(s)<=200]; W=[s for s in S if not(s.isdigit() and int(s)<=200)]
    print(f'{len(S)} signs, {len(set(S))} different; with a value {n} ({n/len(S):.1%}); letter signs {len(L)}, with a value {sum(s in K for s in L)}; word signs {len(W)}, with a value {sum(s in K for s in W)}')
    if sys.argv[1]=='read':
        for lab,l in lines(f):
            o=''
            for t in l:
                if t[0]=='"': o+=' {'+t.strip('"')+'} '; continue
                s=t.strip('.,;:'); v=K.get(s)
                o+=f' ({s}) ' if v is None else v[0] if v[1]=='letter' else f' {v[0]} '
            print(lab+': '+re.sub(' +',' ',o).strip())
    else:
        c=grams(norm(re.sub(r'(?m)^#.*$','',open(sys.argv[3],encoding='utf-8').read()))); real=cos(grams(text(S,K)),c); rng=random.Random(1748); null=[]
        a=[k for k,v in K.items() if v[1]=='letter']; b=[k for k,v in K.items() if v[1]!='letter']
        for _ in range(500):
            Q={}
            for g in (a,b):
                x=[K[k] for k in g]; rng.shuffle(x); Q.update(zip(g,x))
            null.append(cos(grams(text(S,Q)),c))
        print(f'cosine {real:.3f}; 500 shuffled keys: mean {sum(null)/500:.3f}, most {max(null):.3f}, at or above {sum(x>=real for x in null)}')
