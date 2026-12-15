"""Rebuild key_build/pairs_v4.json, the EM input of key v3 (3 Dec 2026), from the files of this folder.
Pairs, in order: the four pairs of key v2 (scripts/build_pairs.py: 30 Mar parts 1-2, 8 Apr runs 1-2); 27 Sep 1674
(verification/holdout_v2.txt without breaks, against verification/reference_v2.txt); 7 Sep 1674 copy 1 and copy 2
(transcription/raw/0907_cipher_copy*_RB1.tsv, one reader each, against transcription/raw/0907_translation_RB1.tsv);
6 Sep 1674 (transcription/0906_cipher_settled.tsv against raw/0906_translation_RB2.tsv); 2 Apr 1674, first letter
(transcription/0402a_cipher_settled.tsv against raw/0402a_translation_RB3.tsv). Letter pairs by scripts/letter_pair.py.
Usage (from the target folder): python3 -I scripts/build_pairs_v4.py OUT.json"""
import json, subprocess, sys, tempfile, os
tmp = tempfile.mkdtemp()
subprocess.run([sys.executable, '-I', 'scripts/build_pairs.py', f'{tmp}/v3.json'], check=True, capture_output=True)
P = json.load(open(f'{tmp}/v3.json'))
h = [x for x in open('verification/holdout_v2.txt').read().split() if x not in ('|', '?')]
P.append({'tokens': h, 'plain': open('verification/reference_v2.txt').read().strip()})
R = 'transcription/raw/'
for c, t in ((R + '0907_cipher_copy1_RB1.tsv', R + '0907_translation_RB1.tsv'), (R + '0907_cipher_copy2_RB1.tsv', R + '0907_translation_RB1.tsv'),
             ('transcription/0906_cipher_settled.tsv', R + '0906_translation_RB2.tsv'), ('transcription/0402a_cipher_settled.tsv', R + '0402a_translation_RB3.tsv')):
    out = subprocess.run([sys.executable, '-I', 'scripts/letter_pair.py', '.', c, t], check=True, capture_output=True, text=True).stdout
    P.append(json.loads(out))
json.dump(P, open(sys.argv[1], 'w'))
print([(len(p['tokens']), len(p['plain'])) for p in P])
