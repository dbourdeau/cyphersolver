# Firm letters only, every vowelling allowed (no more syllables than letters): which scansions of each word let the
# whole line scan as tawil?  A proposed word whose scansion is not among them is rejected by the metre.
import collections, io, contextlib, sys
with contextlib.redirect_stdout(io.StringIO()):
    import metre5 as M5
M4 = M5.M4
def ws(sk, cap=None, wasl=False):
    S = M4.word_scans(sk, wasl=wasl); cap = cap or len(sk)
    return {x for x in S if len(x[0]) <= cap}
W4 = {('L' + w, False, e) for (w, _, e) in ws('م..ه')}            # bil- + m..h
SK = [ws('.تي'), ws('شري.'), ws('.ا.'), W4, ws('تلي'), ws('ال.رار.', 6, True), ws('...'), M5.FIX[7], M5.FIX[8]]
PROP = {0: ['SL', 'LL'], 1: ['SLL', 'SLS'], 2: ['LS', 'LL'], 3: ['LSLSS', 'LSLL'], 4: ['SL', 'SSS'], 5: ['LSLL', 'LSLSS', 'LSLLS'], 6: ['SL', 'LS', 'LL'], 8: ['LSS', 'LSL']}
r = M5.test(SK)
print('firm letters, any vowelling:', len(r), 'scanning lines' if r else 'NO line scans')
for i in range(9):
    need = collections.Counter(h[i] for _, _, h in r)
    ok = [p for p in PROP.get(i, []) if p in need]
    print('  word %d %-8s allowed: %-40s proposed %s -> %s' % (i + 1, M5.NAMES[i], ' '.join(sorted(need)), '/'.join(PROP.get(i, ['-'])), 'ok: ' + ' '.join(ok) if ok or i == 7 else 'REJECTED'))
# which pairs of proposed scansions can stand together
print('lines by half-line break:')
brk = collections.Counter()
for p, s, h in r:
    hl = 14 if p.startswith('SL') else 13; acc = 0
    # count syllables up to each word using joined length is not kept; report words' scansion strings instead
    brk[' '.join(h)] += 1
for k, v in list(brk.items())[:25]: print('   ', k)
print('   ... %d distinct' % len(brk))
