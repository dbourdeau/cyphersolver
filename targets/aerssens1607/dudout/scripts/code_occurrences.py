"""Every two-digit code of the six views with the 1607 gloss words above it and its decoded context (20 Dec 2026). usage (from dudout/): python3 -I scripts/code_occurrences.py > code_occurrences.tsv"""
import sys, csv, collections, importlib.util
D='.'
spec = importlib.util.spec_from_file_location('al', __file__.replace('code_occurrences.py','rowsload.py')); al = importlib.util.module_from_spec(spec); spec.loader.exec_module(al)
tab = {r['jeton']: r['valeur'] for r in csv.DictReader(open('decode_table_v3.tsv'), delimiter='\t') if r['valeur'] not in ('∅', '') and int(r['n']) >= 2}
P=['a112','a113','a114','a116','a117','a118']
rows={ (p,k):(toks,words) for p,k,toks,letters,words in al.load(D,P)}
for p in P:
    C=collections.defaultdict(list)
    for r in csv.DictReader(open(f'transcription/{p}.tsv'),delimiter='\t'): C[int(r['rangee'])].append(r)
    for k in sorted(C):
        toks=[(al.norm_tok(p,t['jeton']),float(t['x_centre'])) for t in C[k] if not t['jeton'].startswith('«') and t['jeton'] not in al.SEP]
        words=rows.get((p,k),(None,[]))[1]
        for i,(t,x) in enumerate(toks):
            if al.is_num(t):
                g=[w for w,x0,x1 in words if x0-25<=x<=x1+25]
                ctx=''.join(tab.get(tt,'['+tt+']') if not al.is_num(tt) else '['+tt+']' for tt,_ in toks[max(0,i-8):i])+' <'+t+'> '+''.join(tab.get(tt,'['+tt+']') if not al.is_num(tt) else '['+tt+']' for tt,_ in toks[i+1:i+9])
                print(f"{t}\t{tab.get(t,'')}\t{p}r{k:02d}\t{int(x)}\t{' '.join(g)}\t{ctx}")
