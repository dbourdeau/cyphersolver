"""python3 build.py : writes key.tsv, transcription_*, contemporary_* and decryption_* from the first readings in verification/."""
import json,pathlib
from collections import Counter
H=pathlib.Path(__file__).resolve().parent; V=H/'verification'; F=V/'frozen'
K=json.load(open(F/'cle-v194.json')); LATE={'41':'x'}; ALL={**K,**LATE}
SRC={'N45':[F/'n45-v194.txt',V/'n45-v195.txt'],'N53':[F/'n53-lecture-A.txt']}
cnt={}
for d,fs in SRC.items():
    L=[[t.split(':') for t in l.split()] for f in fs for l in open(f) if l.strip() and l[0]!='#']
    cnt[d]=Counter(n.rstrip('?') for l in L for n,g in l if n!='1675')
    (H/f'transcription_{d}.txt').write_text('# numbers, one line per manuscript line; ? = doubtful or cut by the edge\n'+''.join(' '.join(n for n,g in l)+'\n' for l in L))
    (H/f'contemporary_{d}.txt').write_text('# letters written above the numbers at the time, as they stand; - = none, ? = not legible\n'+''.join(' '.join(g for n,g in l)+'\n' for l in L))
    (H/f'decryption_{d}.txt').write_text('# unedited output of key.tsv, one line per manuscript line; <..> = number without a value\n'+''.join(''.join(n if n=='1675' else ALL.get(n.rstrip('?'),f'<{n}>') for n,g in l)+'\n' for l in L))
    print(d,'numbers',sum(cnt[d].values()),'distinct',len(cnt[d]))
with open(H/'key.tsv','w') as f:
    f.write('number\tvalue\tin_N45\tin_N53\tstatus\n')
    for n in sorted(set(cnt['N45'])|set(cnt['N53'])):
        s='from the period letters of N45, f. 175r, before the test' if n in K else 'from the sense of N53 (dexteritati), after the test; no period letter' if n in LATE else 'no value: after the signature of N45'
        f.write(f"{n}\t{ALL.get(n,'?')}\t{cnt['N45'][n]}\t{cnt['N53'][n]}\t{s}\n")
