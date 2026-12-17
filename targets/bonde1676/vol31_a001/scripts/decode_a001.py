# decode_a001.py: decode vol31_a001 once with KEY_v10 and class each unit S/E/N, with ../despatches/scripts/build.py unchanged.
# Run from anywhere: python3 -I targets/bonde1676/vol31_a001/scripts/decode_a001.py
# Prints the decryption and the ledger; they should equal decryption/dec_a001.txt and ledger/ledger_a001.tsv byte for byte.
import sys, os, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(HERE); T = os.path.dirname(A)
sys.path.insert(0, os.path.join(T, 'despatches', 'scripts'))
import build
KEY = os.path.join(T, 'despatches', 'keys', 'KEY_v10.tsv')
TX = os.path.join(A, 'transcription', 'a001_V31-01.txt')
SEG = os.path.join(A, 'segmentation', 'seg_a001.txt')
md5 = lambda f: hashlib.md5(open(f, 'rb').read()).hexdigest()
assert md5(KEY) == 'f780c0f3008146d4a2f4f1a6563f5047', 'KEY_v10 changed'
assert md5(TX) == '9d3fdb3b1adea06d3061d616bc099d6d', 'frozen transcription changed'
key = build.load_key(KEY)
dec, toks, pieces = build.decode(key, open(TX, encoding='utf-8').read(), 'all')
from collections import Counter
c = Counter(t for _, _, t in toks)
D = '# decode of %s (md5 %s) with KEY_v10 f780c0f3; tiers %s; numbers %d\n' % (os.path.basename(TX), md5(TX), dict(c), len(toks)) + '\n'.join(dec) + '\n'
rows = build.tally(dec, open(SEG, encoding='utf-8').read(), toks)
L = ['unit\tdecoded\tclass\treading\tnumbers (value,tier)']
for i, r in enumerate(rows, 1):
    L.append('%d\t%s\t%s\t%s\t%s' % (i, r['dec'], r['cls'], r['reading'], ' '.join('%s=%s/%s' % toks[j] for j in r['toks'])))
S = sum(r['cls'] == 'S' for r in rows); E = sum(r['cls'] == 'E' for r in rows); N = sum(r['cls'] == 'N' for r in rows); Tn = S + E + N
ctx = sum(1 for r in rows if r['cls'] == 'S' and any(toks[j][2] in 'FPQT' for j in r['toks']))
L.append('# S %d + E %d + N %d = %d; strict S/T = %d/%d = %.2f%%; 65%% line: 0.65*%d = %.2f -> need %d; read units using >=1 context value (F/P/Q/T): %d of %d' % (S, E, N, Tn, S, Tn, 100.0 * S / Tn, Tn, 0.65 * Tn, -(-65 * Tn // 100), ctx, S))
LED = '\n'.join(L) + '\n'
sys.stdout.write(D + '=====\n' + LED)
for f, s in ((os.path.join(A, 'decryption', 'dec_a001.txt'), D), (os.path.join(A, 'ledger', 'ledger_a001.tsv'), LED)):
    print('%s: %s' % (os.path.relpath(f, A), 'identical to filed file' if open(f, encoding='utf-8').read() == s else 'DIFFERS from filed file'))
