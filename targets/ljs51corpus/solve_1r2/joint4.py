"""Joint pass in other metres, 2 Dec 2026 (late). Same lexicon and slot sets as joint2.py; metre5.test is given the
half-line patterns of each metre in turn ('.' = either weight). Word 2 is also run with 5.2 as the l sign.
Run from the main checkout (needs lex.pkl)."""
import sys, io, os, contextlib, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import joint2 as J
M = J.M; AL = J.AL
def alt(*feet):
    return [''.join(c) for c in itertools.product(*feet)]
KA = ['SSLSL', 'LLSL']; WA = ['SLSSL', 'SLLL']
METRES = {
 'tawil': ['SL.SL.LSL.SLSL', 'L.SL.LSL.SLSL', 'SL.SL.LSL.SLL'],
 'basit': ['..SL.SL..SLSSL', '..SL.SL..SLLL'],
 'kamil': alt(KA, KA, KA) + alt(KA, KA, ['SSLL', 'LLL']),
 'wafir': alt(WA, WA, ['SLL']),
 'rajaz': ['..SL..SL..SL', '..SL..SLLLL'],
 'sari': ['..SL..SLLSL', '..SL..SLLL'],
 'ramal': ['.SLL.SLL.SL', '.SLL.SLL.SLL'],
 'khafif': ['.SLL..SL.SLL', '.SLL..SL.SL'],
 'mutaqarib': ['SL.SL.SL.SL', 'SL.SL.SL.S', 'SL.SL.SL.SL.'[:11]],
 'munsarih': ['..SLL.LSLSSL', '..SLL.LSLLL'],
 'madid': ['.SLL.SL.SLL', '.SLL.SL.SL'],
 'hazaj': ['SLL.SLL.', 'SLL.SLLL'],
 'mujtathth': ['..SL.SLL', '.SL.SLL'],
 'mutadarik': ['.SL.SL.SL.SL', 'SSLSSLSSLSSL'],
}
w2x = ['شحصظكل', 'رل', 'ي', 'فبلمق']
CFG = {
 'A1 as called, divider kept': [J.w1n, J.w2, J.w3n, J.w4, ['ي', 'ه'], J.w6, J.w7n, J.w8, J.w9, J.w10],
 'A2 as called, divider ignored': [J.w1n, J.w2, J.w3n, ['ب', 'ا', 'ل', 'م', 'ط', 'ي', 'ه'], J.w6, J.w7n, J.w8, J.w9, J.w10],
 'A3 as A2, word 2 wide (5.2 r or l)': [J.w1n, w2x, J.w3n, ['ب', 'ا', 'ل', 'م', 'ط', 'ي', 'ه'], J.w6, J.w7n, J.w8, J.w9, J.w10],
 'B1 open signs free, divider kept': [J.w1, J.w2, J.w3, J.w4, J.w5, J.w6, J.w7, J.w8, J.w9, J.w10],
 'B2 open signs free, divider ignored': [J.w1, J.w2, J.w3, J.w45, J.w6, J.w7, J.w8, J.w9, J.w10],
}
for m, F in METRES.items():
    M.F = F
    print('==', m, len(F), 'half-line forms')
    for name, slots in CFG.items():
        J.run(m + ' ' + name, slots, show=True)

# The lexicon has no entry for بالمطيه, so the A runs above stop at that slot. Here the word is given its scansions by
# hand (bil-matiyyati, bil-matiyyah, bil-matiyya) and the line as called is tested in every metre, with each scansion shown.
print('\n== line as called, بالمطيه scanned by hand')
MAT = {('LSLSS', False, 'S'), ('LSLL', False, 'C'), ('LSLL', False, 'V')}
def sets(slots):
    out = []
    for p in slots:
        if p == 'MAT': out.append(MAT); continue
        W = J.words(p); out.append(set().union(*[s for _, s in W.values()]) if W else set())
    return out
for nm, slots in [('as called', [J.w1n, J.w2, J.w3n, 'MAT', J.w6, J.w7n, J.w8, J.w9, J.w10]),
                  ('word 2 wide', [J.w1n, w2x, J.w3n, 'MAT', J.w6, J.w7n, J.w8, J.w9, J.w10]),
                  ('word 8 dropped', [J.w1n, J.w2, J.w3n, 'MAT', J.w6, J.w7n, J.w9, J.w10]),
                  ('word 1 free', [[AL] * 3, J.w2, J.w3n, 'MAT', J.w6, J.w7n, J.w8, J.w9, J.w10])]:
    S = sets(slots)
    for m, F in METRES.items():
        M.F = F; r = M.test(S)
        print('%-16s %-10s %s' % (nm, m, ('SCANS %d' % len(r)) if r else 'no scan'))
        for p, s, hist in (r or [])[:3]: print('      ', p, s, ' '.join(hist))

# The lexicon scansions above include forms no reader would use here (حاد as one syllable, ثاير as one), so those
# "scans" are artefacts. Strict test: the hand scansions of metre5.FIX (one or two real vowellings per word).
print('\n== strict test, hand scansions only (metre5.FIX)')
for m, F in METRES.items():
    M.F = F
    r = M.test(M.FIX)
    out = [m, 'SCANS %d' % len(r) if r else 'no scan']
    for i in range(9):
        s = list(M.FIX); s[i] = M.free(i); r2 = M.test(s)
        if r2: out.append('scans with word %d (%s) free' % (i + 1, M.NAMES[i]))
    print('  '.join(out))
    for p, s, hist in (r or [])[:2]: print('      ', p, s, ' '.join(hist))
