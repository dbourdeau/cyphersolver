"""Rebuild key_build/pairs_v3.json, the EM input of key v2, from the settled files of this folder.
Pairs: 30 Mar 1674 cipher parts 1 and 2 (transcription/0330_cipher_settled.tsv, column 'settled', made into tokens by
verification/prep_tokens.py; part 1 = first 287 tokens, the clear sentence ending "... al Comis. Van Ophem" falls
between the parts) against the Duke of Villahermosa's decipherment (transcription/0330_decipherment_cipherparts.txt,
letters in braces = supplied at the gutter); 8 Apr 1674 runs 1 and 2 (verification/holdout_v1.txt, split at '|')
against verification/reference_v1.txt (split at letter 1010, where the postscript "El Comis[ari]o Van Ophem" starts).
Usage (from the target folder): python3 -I scripts/build_pairs.py OUT.json ; compare with key_build/pairs_v3.json."""
import json, os, re, sys, unicodedata
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
sys.path.insert(0, os.path.join(root, 'verification'))
from prep_tokens import prep
def normp(s):
    s = re.sub(r'\{[^}]*\}', lambda m: m.group(0)[1:-1].replace('?', ''), s)
    s = s.lower().replace('ç', 'c').replace('ñ', 'n')
    s = ''.join(ch for ch in unicodedata.normalize('NFD', s) if unicodedata.category(ch) != 'Mn')
    s = s.replace('v', 'u').replace('j', 'i')
    return re.sub(r'[^a-z]', '', s)
rows = [l.rstrip('\n').split('\t')[2] for l in open(os.path.join(root, 'transcription/0330_cipher_settled.tsv'), encoding='utf-8')][1:]
t30 = [x for x in (prep(a) for a in rows) if x and x != '|']
plain = [l.rstrip('\n') for l in open(os.path.join(root, 'transcription/0330_decipherment_cipherparts.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
h = open(os.path.join(root, 'verification/holdout_v1.txt')).read().split()
runs, cur = [], []
for t in h + ['|']:
    if t == '|':
        if cur: runs.append(cur); cur = []
    else:
        cur.append(t)
ref = open(os.path.join(root, 'verification/reference_v1.txt')).read().strip()
pairs = [{'tokens': t30[:287], 'plain': normp(plain[0])}, {'tokens': t30[287:], 'plain': normp(plain[1])},
         {'tokens': runs[0], 'plain': ref[:1010]}, {'tokens': runs[1], 'plain': ref[1010:]}]
json.dump(pairs, open(sys.argv[1], 'w'))
print([(len(p['tokens']), len(p['plain'])) for p in pairs])
