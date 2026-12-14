"""Apply key.tsv to transcription.txt, sign by sign, nothing corrected; unknown groups print as [?].
python3 scripts/decrypt.py > decryption.txt  (run from the target folder)"""
import os
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
key = {}
for l in open(os.path.join(here, 'key.tsv')):
    if l.startswith('#') or l.startswith('cipher\t'): continue
    c, p = l.rstrip('\n').split('\t')[:2]
    key[c] = p
for l in open(os.path.join(here, 'transcription.txt')):
    if l.startswith('#') or not l.strip(): continue
    pid, place, groups = l.rstrip('\n').split('\t')
    out = [key.get(g, '[?]') if len(key.get(g, '')) <= 1 else '<' + key[g] + '>' for g in groups.split()]
    print(f'{pid}\t{place}\t' + ''.join(out))
