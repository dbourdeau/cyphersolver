"""Per-line view of the key v3 decode of the settled 1 Sep transcription: code=value for each group (same token rules as scripts/decode.py).
Usage (from the target folder): python3 -I scripts/decode_lines_0901.py key.tsv transcription/0901_cipher_settled.tsv verification"""
import sys, re
sys.path.insert(0, sys.argv[3])
from prep_tokens import prep
key = {}
for l in open(sys.argv[1], encoding='utf-8'):
    if not l.startswith('#'):
        c, v = l.rstrip('\n').split('\t')[:2]; key[c] = v
for l in open(sys.argv[2], encoding='utf-8'):
    f = l.rstrip('\n').split('\t'); out = []
    for t in re.findall(r'\{[^}]*\}|\S+', f[3]):
        p = prep(t)
        if not p: continue
        if p == '?': out.append('[?]')
        elif p not in key: out.append(f'[{p}?]')
        elif key[p] == '': out.append('∅')
        else: out.append(key[p])
    print(f'{f[0]}{f[1]} l{f[2]}: ' + '·'.join(out))
