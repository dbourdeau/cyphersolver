"""Own replay (not the contributor's script). (1) Apply the contributor's F3-only table (nyckel_F3.tsv) to his transcription of
the 26 Jan 1765 letter (F1) and compare with the clear text of that letter filed in the volume (text/F1_dec.txt) by a
character-sequence ratio; (2) apply the full table to the misfiled cipher on 00059R-00060R (his U1, file prefix F2_cip) and
compare it with the clear text of the 3 March 1765 letter (text/F2_dec.txt), which should NOT match if the cipher is a
different letter. Run from the repository root:  python -I targets/fredrik1765/replay/replay_u1.py"""
import re, glob, difflib, unicodedata
H = 'targets/fredrik1765/contributor_kvant/'
def loadkey(f):
    k = {}
    for l in list(open(f, encoding='utf-8'))[1:]:
        p = l.rstrip('\n').split('\t')
        if len(p) > 1 and p[1]:
            k[p[0]] = p[1]
    return k
full, f3 = loadkey(H + 'nyckel_full.tsv'), loadkey(H + 'nyckel_F3.tsv')
def toks(pattern):
    out = []
    for f in sorted(glob.glob(H + pattern)):
        out += re.findall(r'\d+', open(f, encoding='utf-8').read())
    return out
def norm(t):
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z]', '', t)
def dec(tk, k):
    return ''.join(k.get(t, '') for t in tk)
F1, U1 = toks('D/F1_cip_*'), toks('D/F2_cip_*')
f1 = norm(open(H + 'text/F1_dec.txt', encoding='utf-8').read())
f2 = norm(open(H + 'text/F2_dec.txt', encoding='utf-8').read())
def sm(a, b):
    return round(difflib.SequenceMatcher(None, a, b, autojunk=False).ratio(), 4)
print('F1 tokens', len(F1), '| U1 tokens', len(U1))
d = dec(F1, f3); print('F1, F3-only table: coverage %.3f, ratio to the clear text of the volume %s' % (sum(t in f3 for t in F1) / len(F1), sm(d, f1)))
d = dec(F1, full); print('F1, full table (in-sample): coverage %.3f, ratio %s' % (sum(t in full for t in F1) / len(F1), sm(d, f1)))
d = dec(U1, full); print('U1, full table: coverage %.3f, ratio to the 3 March clear text %s (noise level about 0.15-0.19)' % (sum(t in full for t in U1) / len(U1), sm(d, f2)))
print('U1 decoded, first 300 letters:', d[:300])
