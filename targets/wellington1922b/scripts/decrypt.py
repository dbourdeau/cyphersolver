"""Write the transcription and the unedited decryption of each letter (added 28 Nov 2026, after the frozen tests;
it changes nothing they measured). Usage, from this folder:
  python3 -I scripts/decrypt.py scripts settle/groups_settled.tsv key_v1.tsv .
Number-letter groups: each sign through key_v1.tsv ('?' for a sign not in the key).
Red letter runs of DCXXI.7.657.2: plain = cipher shifted back 4, 3, 2, 4, 3, 2, ... in the 27-letter alphabet
(A-N, Ñ, O-Z), the cycle starting at the first letter of each run (PROTOCOL.md, part B).
A sign with a doubt mark is taken at its first reading (scripts/signs.py). Files are written with '\n' line ends."""
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from signs import load, signs
AL = 'ABCDEFGHIJKLMNÑOPQRSTUVWXYZ'
key = {}
for l in open(sys.argv[3], encoding='utf-8'):
    if not l.startswith('#'):
        p = l.rstrip('\n').split('\t'); key[p[0]] = p[1]
out = Path(sys.argv[4])
DOCS = {'L3': 'DCXXI.6.624.1', 'L4': 'DCXXI.7.647.1', 'L5': 'DCXXI.7.657.2'}
rows = load(sys.argv[2])
for pre, doc in DOCS.items():
    tr = [f'# {doc}: settled transcription of the cipher groups (settle/groups_settled.tsv), in the order of the letter.',
          '# columns: group id, image, paragraph, clear words before the group, group, ink']
    de = [f'# {doc}: unedited decryption. columns: group id, system, decryption',
          '# system: NL = number-letter groups, key_v1.tsv; RED = red letter runs, shifts 4-3-2 (PROTOCOL.md part B)']
    for r in rows:
        if not r[0].startswith(pre + '.'): continue
        red = 'red' in r[5].lower() and pre != 'L4'
        s = signs(r[4])
        if red:
            s = [c for c in s if c in AL]
            d = ''.join(AL[(AL.index(c) - (4, 3, 2)[i % 3]) % 27] for i, c in enumerate(s))
        else:
            d = ''.join(key.get(x, '?') for x in s)
        tr.append('\t'.join([r[0], r[1], r[2], r[3], r[4], r[5]]))
        de.append('\t'.join([r[0], 'RED' if red else 'NL', d]))
    (out / f'transcription_{doc}.txt').write_bytes(('\n'.join(tr) + '\n').encode('utf-8'))
    (out / f'decryption_{doc}.txt').write_bytes(('\n'.join(de) + '\n').encode('utf-8'))
    print(doc, len(tr) - 2, 'groups')
