# Verse 2 with the divider at the end of line 5: word 4 = 5.8-5.12, a new two-sign word = 6.1-6.2.
# Letters-only test (firm letters, any vowelling), then the allowed scansion of each word.
import io, contextlib, collections, pickle, re, math
with contextlib.redirect_stdout(io.StringIO()):
    import metre8 as M8
M5 = M8.M5; M4 = M8.M4; ws = M8.ws
def bil(rest): return {('L' + x, False, e) for (x, _, e) in ws(rest)}
NAMES = ['.تي', 'شري.', '.ا.', 'بالم.', '.ه', 'تلي', 'ال.رار.', '...', 'ابن', 'ثاير']
def build(w4, w5):
    return [ws('.تي'), ws('شري.'), ws('.ا.'), w4, w5, ws('تلي'), ws('ال.رار.', 6, True), ws('...'), M5.FIX[7], M5.FIX[8]]
for lab, w4 in (('word 4 as bil-m.', bil('م.')), ('word 4 as b-a-l-m-. (any)', ws('بالم.') | bil('م.'))):
    for lab5, w5 in (('.ه', ws('.ه')),):
        r = M5.test(build(w4, w5))
        print(lab, '+', lab5, '->', len(r), 'scanning patterns' if r else 'NO line scans')
        if r:
            for i in range(10):
                need = collections.Counter(h[i] for _, _, h in r)
                print('   word %2d %-8s %s' % (i + 1, NAMES[i], ' / '.join(sorted(need))))
            for p, s, h in r[:6]: print('    e.g.', ' '.join(h))
