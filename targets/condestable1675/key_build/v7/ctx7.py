"""ctx7.py CODES... : every aligned occurrence of each code in the key v7 training alignment, its segment in [ ] between the neighbours' segments"""
import sys, collections
rows=[l.rstrip('\n').split('\t') for l in open('em_v7_viterbi.tsv')]
pairs=collections.defaultdict(list)
for r in rows: pairs[r[2]].append((r[0],r[1]))
for c in sys.argv[1:]:
    out=[]
    for p,L in pairs.items():
        for i,(t,s) in enumerate(L):
            if t==c:
                a=''.join(x[1] for x in L[max(0,i-4):i]); b=''.join(x[1] for x in L[i+1:i+5]); out.append(f'{a}[{s}]{b}')
    print(f'{c} ({len(out)}): '+' | '.join(out)); print()
