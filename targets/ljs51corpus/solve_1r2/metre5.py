# Which words of the verse 2 proposal does the metre reject?  Each word is held to the scansions of its proposed
# readings; then one word, or two, is freed (any vowelling of that many letters) and the line is tested as tawil
# (full or with kharm in either half; the half-line must end at a word end).
import itertools, collections, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import metre4 as M4
NAMES = ['.تي', 'شريف', '.اد', 'بالمطيه', 'تلي', 'ال.راري', '.ي.', 'ابن', 'ثاير']
FIX = [
 {('SL', False, 'C'), ('SL', False, 'V'), ('LL', False, 'V')},                 # fatan, mata/fata/ata, hatta
 {('SLL', False, 'C'), ('SLS', False, 'S')},                                   # sharifun, sharifu
 {('LS', False, 'S'), ('LL', False, 'C')},                                     # jada/ada, hadin
 {('LSLSS', False, 'S'), ('LSLL', False, 'C')},                                # bil-matiyyati, -yyah
 {('SL', False, 'V'), ('SSS', False, 'S')},                                    # tali, taliya
 {('LSLL', True, 'V'), ('LSLSS', True, 'S'), ('LSLLS', True, 'S')},            # ad-darari, -riya, -riyyi
 {('SL', False, 'V'), ('LS', False, 'S'), ('LL', False, 'C')},                 # fa-ya, khayru/bayna, khayrun
 {('LS', True, 'S')},                                                          # (i)bni
 {('LSS', False, 'S'), ('LSL', False, 'C')},                                   # tha'iri, tha'irun
]
NL = [3, 4, 3, 7, 3, 7, 3, 3, 4]
def free(i):
    if i == 5: return M4.word_scans('ال' + '.' * 5, wasl=True)
    if i == 3: return M4.word_scans('ب' + 'ال' + '.' * 4) | M4.word_scans('.' * 7)
    return M4.word_scans('.' * NL[i])
F = ['SL.SL.LSL.SLSL', 'L.SL.LSL.SLSL']
def test(sets):
    sols = []
    for a in F:
        for b in F:
            p = a + b[:-1] + '.'; h = len(a)
            beam = {('', 'C', False): ()}
            for i, S in enumerate(sets):
                new = {}; last = i == len(sets) - 1
                for (seq, end, flag), hist in beam.items():
                    for w, wasl, e in S:
                        s2 = M4.join(seq, end, w, wasl)
                        if len(s2) > len(p): continue
                        if not M4.fit(s2 if last else s2[:-1], p, last): continue
                        if len(seq) < h < len(s2) and not (wasl and len(seq) == h): 
                            if len(seq) != h and not flag: continue          # a word straddles the half-line
                        f2 = flag or len(s2) == h or len(seq) == h
                        new.setdefault((s2, e, f2), hist + (w,))
                beam = new
                if not beam: break
            sols += [(p, s, hist) for (s, e, f), hist in beam.items() if f]
    return sols
base = test(FIX); print('all words as proposed:', 'scans' if base else 'does not scan')
print('free one word:')
for i in range(9):
    if i in (7,): continue
    S = FIX[:]; S[i] = free(i); r = test(S)
    need = sorted({h[i] for _, _, h in r})
    print('  word %d %-8s %s %s' % (i + 1, NAMES[i], 'SCANS' if r else 'no', ('needs ' + ' / '.join(need[:8])) if r else ''))
print('free two words:')
for i, j in itertools.combinations([0, 1, 2, 3, 4, 5, 6, 8], 2):
    S = FIX[:]; S[i] = free(i); S[j] = free(j); r = test(S)
    if r:
        need = collections.Counter((h[i], h[j]) for _, _, h in r)
        print('  words %d+%d %s + %s: SCANS, e.g. %s' % (i + 1, j + 1, NAMES[i], NAMES[j], '; '.join('%s+%s' % k for k in list(need)[:5])))
    else: print('  words %d+%d: no' % (i + 1, j + 1))
