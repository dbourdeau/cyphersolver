# Descriptive decoding (after the measurement): table f. 261 + nomenclator f. 259. Segmentation by dynamic programming: cost 0 for an assigned code or a null; 1 for a known nomenclator code; 3 for another 3-digit group; 4 for an unknown 2-digit code; on equal cost, fewer tokens.
# usage: python3 -I lire.py ../test/KEY-f261.json ../nomenclator_f259.json ../test/RELEVE-AVEUGLE-delmonte.tsv > ../decryption.txt
import json,sys
K=json.load(open(sys.argv[1])); N=json.load(open(sys.argv[2]))['codes']
codes=K['codes']; nulls=set(K['nulls']); sp={K['punto_fermo']:'.',K['principio_capitolo']:'§'}
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[3])][1:]
def seg(s):
    n=len(s); best=[None]*(n+1); best[0]=((0,0),None)
    for i in range(n):
        if best[i] is None: continue
        (c0,t0)=best[i][0]; opts=[]
        if s[i]=='3' and s[i:i+2]!='38': opts.append((1,'3',0))
        if i+2<=n:
            t=s[i:i+2]; opts.append((2,t,0 if (t in codes or t in nulls or t in sp) else 4))
        if i+3<=n: t=s[i:i+3]; opts.append((3,t,1 if t in N else 3))
        if i+1==n: opts.append((1,s[i],4))
        for L,t,c in opts:
            k=(c0+c,t0+1)
            if best[i+L] is None or k<best[i+L][0]: best[i+L]=(k,(i,t))
    out=[];j=n
    while j>0: i,t=best[j][1]; out.append(t); j=i
    return out[::-1]
def val(t):
    if t in codes: return codes[t]
    if t in nulls or t=='3': return '·'
    if t in sp: return sp[t]
    if t in N: return '<'+N[t]+'>'
    return '‹'+t+'›'
for r in rows:
    toks=seg(r[5]); print(r[0],r[1],r[2],'#'+r[3],'|',r[4],'[',' '.join(toks),'] =',''.join(val(t) for t in toks),'|',r[7])
