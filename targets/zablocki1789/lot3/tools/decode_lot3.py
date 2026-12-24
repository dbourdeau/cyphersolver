"""decode_lot3.py: decryption of the record with the two frozen keys, and neutral reader packs with one decoy each.
Run in lot3/ after the measurements. Same marks as the published decoder: plain = S/P; (x) = T; [code] = no value; [?code] = doubtful.
Key B: groups 70, 75, 78 and 776-999 are nulls (rule of scorer_B.py), printed as a middle dot; a lettered group with no row of its own has no value.
Key v8: punctuation groups as signs; a lettered group with no row takes the bare number's value (published rule) and is listed in N3_FALLBACK."""
import re,random,os,sys
out=sys.argv[1]
STOP={'3375':'(','3376':')','3371':'¶','3377':',','3378':'.','3380':';','3381':'.','3382':'«','3383':'»','3374':'—'}
def load(f):
    k={}
    for l in open(f,encoding='utf-8'):
        if l[0]=='#' or l.startswith('code\t') or not l.strip(): continue
        t=l.rstrip('\n').split('\t'); k[t[0].replace('_','')]=(t[1],t[2])
    return k
K={'A':load('../../zablocki1780/key/v8/key_v8.tsv'),'B':load('../../jablonowski1791/key/key_B_v3.tsv')}
rec=[(l.split()[0],l.split()[1:]) for l in open('CIPHER_RECORD.txt')]
def dec(g,key,sy,fb):
    c=g.replace('_','')
    if c.endswith('?'): return f'[?{c[:-1]}]'
    base=re.sub('[a-z]$','',c)
    if sy=='A' and c in STOP: return STOP[c]
    if sy=='B' and (int(base) in(70,75,78) or 776<=int(base)<=999): return '·'
    v=key.get(c)
    if v is None and sy=='A' and c!=base and base!='3078':
        v=key.get(base)
        if v: fb.add(c)
    if base=='3078' or not v or v[1] not in('S','P','T') or not v[0]: return f'[{c}]'
    return v[0] if v[1]!='T' else f'({v[0]})'
def shuffled(key,seed):
    r=random.Random(seed); by={}
    for c,(v,s) in key.items(): by.setdefault(s,[]).append(v)
    for v in by.values(): r.shuffle(v)
    it={s:iter(v) for s,v in by.items()}; return {c:(next(it[s]),s) for c,(v,s) in key.items()}
PACK={'A':[('R71','s374'),('R72','s363 s364'),('R73','decoy s354'),('R74','s353'),('R75','s373'),('R76','s354')],
      'B':[('R81','s189 s190'),('R82','s57'),('R83','s301'),('R84','s109'),('R85','decoy s58'),('R86','s300'),('R87','s108'),('R88','s58')]}
for sy,labs in PACK.items():
    d=f'{out}/pack{sy}'; os.makedirs(d,exist_ok=True); N3=[];M=[]
    with open(d+'/key.tsv','w') as f: f.write('code\tvalue\tstatus\n'); f.writelines(f'{c}\t{v}\t{s}\n' for c,(v,s) in K[sy].items())
    for lab,spec in labs:
        dcy='decoy' in spec; sc=[x for x in spec.split() if x!='decoy']; key=shuffled(K[sy],20261224) if dcy else K[sy]
        L=[(k,r) for k,r in rec if re.match(r's\d+',k)[0] in sc]
        if dcy: g=[x for _,r in L for x in r]; L=[(f'x{i//13+1:02d}',g[i:i+13]) for i in range(0,len(g),13)]
        fb=set(); pages=[]; o=[f'# {lab}. Plain = S/P value; (x) = T tentative; [code] = no value; [?code] = doubtful group'+('; · = null' if sy=='B' else '')]
        for k,r in L:
            p=k[:-2]; pages+=[p] if p not in pages else []
            n=f'p{pages.index(p)+1}.{k[-2:]}'; txt=' '.join(dec(x,key,sy,fb) for x in r); o.append(n+'  '+txt); M.append(f'{lab}\t{spec}\t{n}\t{k}')
        open(f'{d}/{lab}_DECODE.txt','w').write('\n'.join(o)+'\n'); N3+=[f'{lab}\t{c}' for c in sorted(fb)]
    open(d+'/N3_FALLBACK.tsv','w').write('label\tgroup\n'+'\n'.join(N3)+'\n'); open(f'{out}/MAP_{sy}.tsv','w').write('label\tpiece\tpack_line\tline\n'+'\n'.join(M)+'\n')
