"""Apply key.tsv to transcription.txt: python3 -I scripts/decode.py  -> decryption.txt and the count.
A cipher word is read when every sign is legible and has a value in key.tsv."""
import os,re
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K={}
for l in open(D+'/key.tsv',encoding='utf-8'):
    if l[0]=='#' or l.startswith('sign\t'):continue
    a,b=l.split('\t')[:2];K[a]=b
G=[l.rstrip('\n').split('\t') for l in open(D+'/clerk_glosses.tsv',encoding='utf-8')][1:]
out=['# Unedited output of scripts/decode.py. _ = sign that cannot be read. The last column is the clerk\'s word of 1675, for comparison.',
     '# doc | line | signs | the key gives | the clerk wrote']
n={};words=[];cur=None
for l in open(D+'/transcription.txt',encoding='utf-8'):
    if l[0]=='#':continue
    d,line,t=l.rstrip('\n').split(' | ',2)
    for run in re.findall(r'\{(.*?)\}',t):
        go=run.endswith('-')
        parts=run.rstrip('-').split('/')
        for i,p in enumerate(parts):
            s=p.split()
            if cur: cur[2]+=s
            else: cur=[d,line,s]
            if go and i==len(parts)-1: break
            words.append(cur);cur=None
assert len(words)==len(G)
for (d,line,s),g in zip(words,G):
    assert s==g[2].split(),(line,s,g)
    v=''.join(K.get(x,'_') for x in s)
    c=n.setdefault(d,[0,0,0]);c[0]+=1;c[1]+='_' not in v;c[2]+=len(s)
    out.append(f"{d} | {line} | {' '.join(s)} | {v} | {g[3]}")
open(D+'/decryption.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
for d,c in n.items(): print(d,'cipher words',c[0],'read',c[1],'signs',c[2])
t=[sum(c[i] for c in n.values()) for i in range(3)]
print('all',t[1],'of',t[0],'= %.4f'%(t[1]/t[0]),'signs',t[2])
