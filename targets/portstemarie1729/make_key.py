# Writes texts/key.md from the glossed pairs (pairs_A.tsv, pairs_B.tsv, pairs_C.tsv) and the inferred rows (pairs_zinf.tsv).
# 19 Dec 2026. Values ordered by number of attestations; inferred rows only for groups with no gloss.
import csv,collections
def load(files):
    K=collections.defaultdict(collections.Counter); src=collections.defaultdict(set)
    for f in files:
        for r in csv.reader(open(f,encoding='utf8'),delimiter='\t'):
            if len(r)<4 or not r[2].strip().isdigit(): continue
            p=r[3].strip()
            if p and p!='?': K[r[2].strip()][p]+=1; src[r[2].strip()].add(f)
    return K,src
K,src=load(['pairs_A.tsv','pairs_B.tsv','pairs_C.tsv'])
Z,_=load(['pairs_zinf.tsv'])
notes={'1118':'inferred, 0 attestations here; mssBLA 194 (HDL 60893 l. 14) glosses "tain" in retouched ink, which does not read in the report',
       }
stop_note={'1250':'a stop, not a word: glossed with a dash on HDL 60907 l. 4 and l. 15, where the clear copy (60903) has a full stop','1243':'a stop, glossed with a dash'}
rows=[]
for c in sorted(set(K)|set(Z),key=int):
    if c in K:
        n=sum(K[c].values()); v=' / '.join(x for x,_ in K[c].most_common())
        note=stop_note.get(c) or ('only in pairs_C.tsv (HDL 61081, 61122, 60893, 60907; read 19 Dec 2026)' if src[c]=={'pairs_C.tsv'} else '')
        rows.append(f'| {c} | {v} | {n} | {note} |'.replace('|  |','| |'))
    else:
        v='—' if c=='1250' else '[?'+Z[c].most_common(1)[0][0]+']'
        rows.append(f'| {c} | {v} | 0 | {notes.get(c,"inferred, 0 attestations")} |')
head=f"""# Port Sainte-Marie code 1729: table rebuilt here

From the glossed siblings: mssBLA 187-191 (pairs_A.tsv, pairs_B.tsv) and, since 19 Dec 2026, the cipher sheet filed in mssBLA 185 (HDL 61081, the coded passages of the letter of 11 Aug 1729), mssBLA 179 p. 6 (HDL 61122) and mssBLA 194 l. 5 (HDL 60893) (pairs_C.tsv); {len(K)} glossed values. Rows marked [?] were inferred for p. 5 from the sense and the alphabetical order (pairs_zinf.tsv): they have no attestation and count as holes (strict count). Count = attestations. The value column holds the value only; remarks are in the note column. Written by make_key.py.

| code | value | n | note |
|---|---|---|---|
"""
open('texts/key.md','w',encoding='utf8').write(head+'\n'.join(rows)+'\n')
print(len(K),'glossed;',len([c for c in Z if c not in K]),'inferred rows')
