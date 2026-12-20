"""Replay of what can be replayed for fuente1645 (standard library; run: python3 -I replay_fuente1645.py).
1. Checks the SHA-256 of the files filed here (SHA256SUMS) and of the frozen key against key/KV.sha256.
2. Decodes the cipher postscript (transcription/postscript_cipher_v2.txt) token by token with the frozen key
   key/KV.tsv and reports how many tokens the key covers (lines 9-16, the held-out half: 150 of 164).
3. Counts the words of the blind reading (reading/LECTURE-VENISE.txt) that match the plain copy of folio 10
   (reading/folio10_plain_copy_transcription.txt) by an in-order word alignment (difflib, case-insensitive,
   brackets removed), and the words left as unresolved codes. The blind reading itself was made by sense, not by this script,
   so it cannot be re-run; the reported 107 of 127 is the original count, this alignment gives 106.
The validation scripts of validation/ need a Spanish word corpus that was not kept; they are filed for the record."""
import difflib, hashlib, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); p = lambda n: os.path.join(here, n)
bad = 0
for line in open(p('SHA256SUMS'), encoding='utf-8'):
    if line.strip():
        h, n = line.split(None, 1); n = n.strip()
        g = hashlib.sha256(open(p(n), 'rb').read()).hexdigest(); bad += g != h
        if g != h: print('DIFFERENT', n)
kv = hashlib.sha256(open(p('key/KV.tsv'), 'rb').read()).hexdigest()
print('SHA256SUMS:', 'OK' if not bad else 'MISMATCH', '| frozen key SHA-256', kv[:12], 'matches KV.sha256:', kv in open(p('key/KV.sha256')).read())
key = {}
for l in open(p('key/KV.tsv'), encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    q = l.rstrip('\n').split('\t'); key[q[0]] = q[1]
lines = [l for l in open(p('transcription/postscript_cipher_v2.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
for name, rng in (('lines 1-8 (training half)', lines[:8]), ('lines 9-16 (held-out half)', lines[8:])):
    toks = [t for l in rng for t in l.split() if t not in (',', '✗', '[?]')]
    cov = sum(t in key for t in toks)
    print(f'{name}: {len(toks)} tokens, {cov} covered by the frozen key')
def words(path, strip):
    t = ' '.join(l for l in open(path, encoding='utf-8') if not l.startswith('#'))
    if strip: t = re.sub(r'[\[\]{}‹›]', '', t)
    return [w.lower() for w in t.split()]
a = words(p('reading/LECTURE-VENISE.txt'), True); b = words(p('reading/folio10_plain_copy_transcription.txt'), False)
m = sum(x.size for x in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())
unres = len(re.findall('‹', open(p('reading/LECTURE-VENISE.txt'), encoding='utf-8').read()))
print(f'blind reading {len(a)} words, plain copy {len(b)} words, identical in order {m}; unresolved codes {unres} (so {len(a)-unres} read by sense)')
sys.exit(1 if bad else 0)
