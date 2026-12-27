"""Builds keys/K_B2B3.tsv from keys/K_B2_v2.tsv (B2, checked by a second agent) and keys/B3_words_from_alignment.tsv.
Letters (unmarked groups 1-240 with a one-letter value) are left out: B3 shows the same number for different letters.
Fix from B3 applied to B2: b155 is 'nader' and 2915 'hand' (B2 'zal nader hand de tijd zien', read on the B2 clear copy)."""
import collections,os
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V=collections.defaultdict(list); S=collections.defaultdict(set)
for l in open(H+'/keys/K_B2_v2.tsv').read().splitlines()[1:]:
    g,v=l.split('\t')
    if g[0]=='n' and int(g[1:])<=240 and len(v.strip())==1: continue
    if g=='b155': v='nader'
    V[g].append(v); S[g].add('B2')
V['2915'].append('hand'); S['2915'].add('B2')
for l in open(H+'/keys/B3_words_from_alignment.tsv').read().splitlines()[1:]:
    i,g,v,c,n=(l.split('\t')+['',''])[:5]
    g=g.rstrip('?-')
    if v not in V[g]: V[g].append(v)
    S[g].add('B3')
with open(H+'/keys/K_B2B3.tsv','w') as f:
    f.write('group\tvalue\tsource\n')
    for g in sorted(V,key=lambda x:(x[0] if x[0].isalpha() else '1'+x[0],int(x[1:]) if x[0].isalpha() else int(x[1:]))):
        f.write(f"{g}\t{'/'.join(dict.fromkeys(V[g]))}\t{'+'.join(sorted(S[g]))}\n")
print(len(V),'entries')
