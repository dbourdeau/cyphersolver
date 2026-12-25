"""decode_lot5.py (from lot3/tools/decode_lot3.py; only the keys, labels and seed differ): decryption of the record with the two frozen keys, and neutral reader packs with one decoy each.
Run in lot5/ after the measurements. Same marks as the published decoder: plain = S/P; (x) = T; [code] = no value; [?code] = doubtful.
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
K={'A':load('../../zablocki1780/key/v8/key_v8.tsv'),'B':load('../lot4/key/key_B_v4.tsv')}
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
PACK={'A':[('R101','s358 s359'),('R102','decoy s356 s357'),('R103','s345 s346'),('R104','s360 s361'),('R105','s356 s357')],
      'B':[('R111','s143 s144'),('R112','s92 s93 s94'),('R113','s71 s72'),('R114','decoy s163 s164'),('R115','s163 s164')]}
for sy,labs in PACK.items():
    d=f'{out}/pack{sy}'; os.makedirs(d,exist_ok=True); N3=[];M=[]
    with open(d+'/key.tsv','w') as f: f.write('code\tvalue\tstatus\n'); f.writelines(f'{c}\t{v}\t{s}\n' for c,(v,s) in K[sy].items())
    for lab,spec in labs:
        dcy='decoy' in spec; sc=[x for x in spec.split() if x!='decoy']; key=shuffled(K[sy],20261226) if dcy else K[sy]
        L=[(k,r) for k,r in rec if re.match(r's\d+',k)[0] in sc]
        if dcy: g=[x for _,r in L for x in r]; L=[(f'x{i//13+1:02d}',g[i:i+13]) for i in range(0,len(g),13)]
        fb=set(); pages=[]; o=[f'# {lab}. Plain = S/P value; (x) = T tentative; [code] = no value; [?code] = doubtful group'+('; · = null' if sy=='B' else '')]
        for k,r in L:
            p=k[:-2]; pages+=[p] if p not in pages else []
            n=f'p{pages.index(p)+1}.{k[-2:]}'; txt=' '.join(dec(x,key,sy,fb) for x in r); o.append(n+'  '+txt); M.append(f'{lab}\t{spec}\t{n}\t{k}')
        open(f'{d}/{lab}_DECODE.txt','w').write('\n'.join(o)+'\n'); N3+=[f'{lab}\t{c}' for c in sorted(fb)]
    open(d+'/N3_FALLBACK.tsv','w').write('label\tgroup\n'+'\n'.join(N3)+'\n'); open(f'{out}/MAP_{sy}.tsv','w').write('label\tpiece\tpack_line\tline\n'+'\n'.join(M)+'\n')
