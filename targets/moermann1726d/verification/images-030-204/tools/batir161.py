# settled transcription, unedited decryption, key, counts ; batir161.py v160|v161 ; adapted from batir160.py
import re,sys
from collections import Counter
V=sys.argv[1]; exec(open(f'{V}/lieux.py',encoding='utf-8').read())
K={}
for l in open('corpus/key-gelee.tsv',encoding='utf-8').read().splitlines()[1:]:
    r=l.split('\t'); K[r[0]]=[r[1],r[2],r[3]]
for l in open(f'{V}/ajouts.tsv',encoding='utf-8').read().splitlines()[1:]:
    n,v,g,b=l.split('\t'); assert n not in K,n; K[n]=[v,g,b]
SRC={}
for f in LOTS:
    for z in 'ab':
        for l in open(f'copies/{f}-{z}.txt',encoding='utf-8'):
            m=re.match(r'^W'+VOL+r'_(\d{3}[GD]\.\w+): ?(.*)$',l.rstrip('\n'))
            if m: SRC.setdefault(z,{})[m[1]]=re.sub(r'\s*\((appel de la|en regard de la|en tête de|haut de)[^)]*\)','',m[2])
used=set()
H='# BayHStA, Gesandtschaft Wien '+VOL+'. {}\n{}\n# L, R: left and right page of the image; m: marginal line.\n'
S1='# Settled from two blind copies; the lying knot is written 8. [+ ...] inserted, [struck: ...] cancelled, (cancelled) line inside a passage crossed out as a whole, [margin] sign for the marginal text, {n} date, sheet number or plain figure, not cipher.'
if V=='v161': S1+=' On image 067 a number is followed by "=" and the value written above it.'
S2='# Unedited output of the key. "clear text", {value} grade D, <number> without value; syllables are parted by spaces; (cancelled) as in the transcription.'
T=re.compile(r'\{[^}]*\}|\[struck:[^\]]*\]|\[\+|\]|(?<![\w])\d+(?:=\S+)?|[^\s\]\[{]+|\[[^\]]*\]')
occ=Counter(); COM=[]; un=Counter(); DOUT=[]; canc=0
for _,name,t,pages in DOC:
    F=[];G=[];c=Counter()
    for p in pages:
        ks=[k for k in SRC['a'] if k.startswith(p+'.')]; assert ks,p
        im='# image '+p[:3]+(' left' if p[3]=='G' else ' right'); F+=['',im];G+=['',im]
        for k in ks:
            s=SRC['a'][k]
            for i,(z,a,b,_w) in enumerate(PLACES):
                if z==k: assert a in s,(z,a,s); s=s.replace(a,b.replace('[+','[ajout:'),1); used.add(i)
            s=re.sub(r'\s#\s.*$','',s); s=s.replace('[barre:#]','').replace('[~#]','')
            for _ in range(2): s=re.sub(r'\[ajout:\[barre:([^\]]*)\]\]',r'[barre:\1]',s)
            s=s.replace('[barre:','[struck:').replace('[ajout:','[+').replace('[marge]','[margin]').replace('[marge?]','[margin]').replace(',,','=')
            if k in D8 and re.search(r'\d|^w\.?$',s): s=re.sub(r'(?<!\w)([\dw]+)(?!\d)',lambda m:'{'+m[1].replace('w','8')+'}',s)
            s=re.sub(r'(?<![\w{])([\dw?]*\d[\dw?]*)(?=[\]\s.,;:=]|$)',lambda m:m[1].replace('w','8').replace('?',''),s); s=re.sub(r'(?<!\w)www?(?!\w)',lambda m:m[0].replace('w','8'),s)
            q=re.sub(r'\[struck:[^\]]*\]','',s)
            if re.search(r'\d[?(/_]|[(/_]\d|\d_',q): DOUT.append((k,s))
            bar=k in BAR; pre='(cancelled) ' if bar else ''
            lab=k[:3]+('L' if k[3]=='G' else 'R')+k[4:]; F.append(lab+': '+pre+s.strip())
            o=[];cur=[]
            for x in T.findall(s):
                m=re.match(r'^(\d+)(?:=\S+)?$',x.strip('.,;:?')) 
                if m and not x.startswith('{'):
                    n=m[1]
                    if not bar: occ[n]+=1
                    else: canc+=1
                    kk=('open' if n not in K else 'D' if K[n][1]=='D' else 'sure')
                    if not bar: c[kk]+=1
                    if cur: o.append('"'+' '.join(cur)+'"'); cur=[]
                    if kk=='open':
                        o.append(f'<{n}>'); un[n]+=0 if bar else 1
                    elif kk=='D': o.append('{'+K[n][0]+'}')
                    else: o.append(K[n][0].replace(' ','_'))
                elif x.startswith('[struck') or x in('(call','mark)'): pass
                elif x not in('[+',']') and x.strip('.,;:'): cur.append(x.replace('[+','').strip('{}'))
            if cur: o.append('"'+' '.join(cur)+'"')
            G.append(lab+': '+pre+' '.join(o))
    open(f'{V}/fige/{name}.txt','w',encoding='utf-8').write(H.format(t,S1)+'\n'.join(F)+'\n'); open(f'{V}/decode/{name}.txt','w',encoding='utf-8').write(H.format(t,S2)+'\n'.join(G)+'\n')
    COM.append(f'{name}: {sum(c.values())} numbers, {c["sure"]} published or glossed value, {c["D"]} grade D, {c["open"]} open')
COM.append(f'distinct numbers {len(occ)}; without value {dict(un)}; numbers inside passages crossed out as a whole, not counted: {canc}')
open(f'{V}/COMPTES-nombres.txt','w').write('\n'.join(COM)+'\n'); print('\n'.join(COM)); print('unused',[PLACES[i][0] for i in range(len(PLACES)) if i not in used]); print('douteux',*DOUT,sep='\n')
with open(f'{V}/key.tsv','w',encoding='utf-8') as f:
    f.write('number\tvalue\tgrade\tplaces_here\tbasis\n')
    for n in sorted(K,key=int): f.write('\t'.join([n,K[n][0],K[n][1],str(occ[n]),K[n][2]])+'\n')
print(len(K),Counter(v[1] for v in K.values()))
with open(f'{V}/settled-places.tsv','w',encoding='utf-8') as f:
    f.write('line\tcopy_a\tcopy_b\tsettled\twhy\n'); e=lambda s:re.sub(r'(?<![A-Za-zäöüß])[\dw?_(/)]*[\dw][\dw?_(/)]*(?![A-Za-zäöüß])',lambda m:m[0].replace('w','8'),s.replace('barre:','struck:').replace('ajout:','+').replace('marge','margin').replace('# bloc barré','(cancelled)'))
    for z,a,b,w in PLACES: f.write('\t'.join([z[:3]+('L' if z[3]=='G' else 'R')+z[4:],e(a),e(SRC['b'].get(z,'(other line)')),e(b),w])+'\n')
