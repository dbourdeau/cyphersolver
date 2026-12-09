import math,csv
def load(p):
    return [r for r in csv.reader((l for l in open(p,encoding='utf-8') if not l.startswith('#')),delimiter='\t')]
def need(n): return math.ceil(0.95*n-1e-9)
for doc,base_read,base_n,ledger in [('f.5',46,54,'units/f5_ledger_SP2.tsv'),('f.6v',70,82,'units/f7_ledger_SP2.tsv')]:
    rows=load(ledger)
    d=[r for r in rows if r[-1].startswith('D')]
    dp=[r for r in d if 'probable' in r[-1]]
    o=[r for r in rows if r[-1].startswith('O')]
    print(f'{doc}: base {base_read}/{base_n} = {base_read/base_n:.4f}; need ceil(0.95 x {base_n}) = ceil({0.95*base_n:.2f}) = {need(base_n)}')
    print(f'  ledger rows {len(rows)} = {base_n}-{base_read}; draft-given now {len(d)} (of which probable {len(dp)}), still open {len(o)}')
    a=base_read+len(d); print(f'  second pass: {base_read} + {len(d)} = {a}/{base_n} = {a/base_n:.4f} -> {"PASS" if a>=need(base_n) else "below"}')
    b=a-len(dp); print(f'  without the probable ones: {base_read} + {len(d)-len(dp)} = {b}/{base_n} = {b/base_n:.4f} -> {"PASS" if b>=need(base_n) else "below"}')
signs=[r for r in load('gloss/name_signs_SP2.tsv')]
for doc,tag,a,n in [('f.5','f5',53,54),('f.6v','f6v',78,82)]:
    s=len([r for r in signs if r[0]==tag])
    print(f'{doc} with name signs as units (all {s} valued): ({a} + {s}) / ({n} + {s}) = {a+s}/{n+s} = {(a+s)/(n+s):.4f}; need {need(n+s)}')
