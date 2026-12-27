# After the glosses of Wien 156 (targets/torring1726). Run in the target folder: python3 -I -B verification/tools/relire156.py
# 1 control: the old key on the transcriptions gives back the published decryption (from a folder given as argument)
# 2 writes decryption/ with key.tsv   3 counts numbers and cipher words   4 compares the braces of the readings with the grade D numbers
import re,sys,glob
from collections import Counter
T=re.compile(r'\{[^}]*\}|\[struck:[^\]]*\]|\[\+|\]|(?<![\w])\d+(?:=[^\s\]]+)?|[^\s\]\[{]+|\[[^\]]*\]')
DR=['16jun1725','1aug1725','aug1725-malknecht','3nov1725']; ALL=DR+['7aug1725-toerring','oct1725-rescript']
def key(p): return {r[0]:r for r in (l.split('\t') for l in open(p,encoding='utf-8').read().splitlines()[1:])}
def decode(name,K):
    G=[];c=Counter();D=Counter();un=Counter()
    for l in open(f'transcription/wien154-{name}.txt',encoding='utf-8').read().splitlines():
        if not re.match(r'^\d{3}[LR]\.\w+:',l): G.append(l); continue
        lab,s=l.split(':',1); o=[];cur=[]
        for x in T.findall(s):
            m=re.match(r'^(\d+)(=.*)?$',x.strip('.,;:?'))
            if m and not x.startswith('{'):
                n=m[1]
                if cur: o.append('"'+' '.join(cur)+'"'); cur=[]
                if n not in K: o.append(f'<{n}>'); c['open']+=1; un[n]+=1
                elif K[n][2]=='D': o.append('{'+K[n][1]+'}'); c['D']+=1; D[n]+=1
                else: o.append(K[n][1].replace(' ','_')); c['sure']+=1
            elif x.startswith('[struck'): pass
            elif x not in('[+',']'): cur.append(x.replace('[+','').strip('{}'))
        if cur: o.append('"'+' '.join(cur)+'"')
        G.append(lab+': '+' '.join(o))
    return G,c,D,un
def body(L): return [l for l in L if re.match(r'^\d{3}[LR]\.\w+:',l)]
O,N=key('verification/key-before-wien156.tsv'),key('key.tsv'); NUM=[]
for d in ALL:
    g,c,D,un=decode(d,O)
    if len(sys.argv)>1:
        p=open(f'{sys.argv[1]}/wien154-{d}.txt',encoding='utf-8').read().splitlines(); bad=[(a,b) for a,b in zip(body(g),body(p)) if a!=b]
        print('control',d,'lines',len(body(p)),len(body(g)),'different',len(bad),bad[:3])
    f=f'decryption/wien154-{d}.txt'; head=open(f,encoding='utf-8').read().split('\n\n',1)[0]
    g,c,D,un=decode(d,N); i=next(i for i,l in enumerate(g) if l.startswith('# image'))
    open(f,'w',encoding='utf-8').write(head+'\n\n'+'\n'.join(g[i:])+'\n')
    NUM.append(f'{d}: {sum(c.values())} numbers, {c["sure"]} published or glossed value, {c["D"]} grade D {dict(D)}, {c["open"]} open {dict(un)}')
print('\n'.join(NUM)); C=[]
for d in DR:
    t=open(f'reading/wien154-{d}.md',encoding='utf-8').read().split('\n\n',2)[2]
    W=[w for x in re.findall(r'\*\*(.+?)\*\*',t,re.S) for w in x.split()]
    o=[w for w in W if '‹' in w]; s=[w for w in W if '[' in w and '‹' not in w]; p=[w for w in W if '{' in w and '[' not in w or re.search(r'^[^{]*\}',w)]
    n=len(W); C.append((d,n,n-len(o)-len(s)-len(p),len(p),len(s),len(o))); print(d,'braces',dict(Counter(p)))
C.append(('together',)+tuple(sum(c[i] for c in C) for i in range(1,6)))
for c in C: print(c[0],'cipher words',c[1],'sure',c[2],'probable',c[3],'supplied',c[4],'open',c[5],'sure share',int(1000*c[2]/c[1])/1000,'with probable',int(1000*(c[2]+c[3])/c[1])/1000)
