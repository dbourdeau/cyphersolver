import csv,re,sys,glob,os
key={}
for l in open('<workdir>/zablocki1780/key/key_v6_4.tsv',encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    t=l.rstrip('\n').split('\t')
    if t[0]=='code': continue
    key[t[0]]=(t[1],t[2])
STOP={'3375':'(','3376':')','3371':'¶','3377':',','3378':'.','3380':';','3381':'.','3382':'«','3383':'»','3374':'—'}
out=['despatch\tgroups\tS\tP\tT\tN_or_none\tunsure\tmarks\tSP_share']
_latest={}
for _f in sorted(glob.glob('<workdir>/zab_read_b1/CIPHER_No*.txt')+glob.glob('<workdir>/zablocki1780/stamp_read_b2_final/CIPHER_No*.txt')+glob.glob('<workdir>/zablocki1780/stamp_read_b3_*/CIPHER_No*.txt'), key=os.path.getmtime): _latest[os.path.basename(_f)]=_f
for f in [_latest[k] for k in sorted(_latest)]:
    n=os.path.basename(f)[9:-4]; cnt=dict(g=0,S=0,P=0,T=0,X=0,U=0,M=0); text=[]
    for l in open(f,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        l=re.sub(r'\{[^}]*\}',' [clear] ',l.split(' #')[0]); t=l.split()
        if t[0].endswith('CW'): continue
        row=[]
        for g in t[1:]:
            if g=='[clear]': row.append('{clear}'); continue
            if g=='--': continue
            cnt['g']+=1; raw=g.replace('^','').lstrip('~'); unsure='?' in raw; c=raw.replace('?','').replace('_','')
            if unsure: cnt['U']+=1; row.append(f'[?{c}]'); continue
            base=re.sub(r'[a-z]$','',c)
            if base in STOP and c==base: cnt['M']+=1; row.append(STOP[base]); continue
            v=None if base=='3078' else (key.get(c) or (key.get(base) if c!=base else None))
            if v and v[1] in ('S','P','T'):
                cnt[v[1]]+=1; row.append(v[0] if v[1]!='T' else f'({v[0]})')
            else: cnt['X']+=1; row.append(f'[{c}]')
        text.append(t[0]+'  '+' '.join(row))
    w=cnt['g']-cnt['M']
    out.append(f"{n}\t{cnt['g']}\t{cnt['S']}\t{cnt['P']}\t{cnt['T']}\t{cnt['X']}\t{cnt['U']}\t{cnt['M']}\t{(cnt['S']+cnt['P'])}/{w}={100*(cnt['S']+cnt['P'])/w:.1f}%")
    open(f'<workdir>/zab_decode_v64/DECODE_No{n}.txt','w',encoding='utf-8').write('# Decoded with key_v6_4.tsv (md5 6a3f58f3...). Plain = S/P value; (x) = T tentative; [code] = no value; [?code] = doubtful group; {clear} = clear text in the original. PRIVATE.\n'+'\n'.join(text)+'\n')
open('<workdir>/zab_decode_v64/COVERAGE.tsv','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
