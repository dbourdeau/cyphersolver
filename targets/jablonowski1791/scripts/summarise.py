"""Print the results table from results/*_score.json with full arithmetic (pooled = sum of hits / sum of scored)."""
import json, glob, os
rows=[]
for f in sorted(glob.glob('results/*_score.json')):
    r=json.load(open(f)); n=os.path.basename(f)[:-11]
    c1=r.get('controls_seed20261112',{}); c2=r.get('controls_seed7',{})
    rows.append((n,r['SP_min1']['hits'],r['SP_min1']['scored'],r['SP_min3']['hits'],r['SP_min3']['scored'],c1.get('key_rank'),c1.get('cipher_rank'),c2.get('key_rank'),c2.get('cipher_rank'),c1.get('key_shuffle_max'),c1.get('cipher_shuffle_max'),c2.get('key_shuffle_max'),c2.get('cipher_shuffle_max')))
print('name\tSP hits/scored\tR\tlong(>=3) hits/scored\trank key/ciph seed20261112\trank key/ciph seed7\tmax shuffle key/ciph s20261112\ts7')
for n,h,s,h3,s3,a,b,c,d,e,f,g,hh in rows: print(f'{n}\t{h}/{s}\t{h/s:.3f}\t{h3}/{s3}\t{a}/{b}\t{c}/{d}\t{e}/{f}\t{g}/{hh}')
P=[r for r in rows if 'pair' in r[0]]
if P:
    H=sum(r[1] for r in P); S=sum(r[2] for r in P); H3=sum(r[3] for r in P); S3=sum(r[4] for r in P)
    print(f"pooled pairs: ({' + '.join(str(r[1]) for r in P)}) / ({' + '.join(str(r[2]) for r in P)}) = {H}/{S} = {H/S:.3f}; long values {H3}/{S3} = {H3/S3:.3f}")
