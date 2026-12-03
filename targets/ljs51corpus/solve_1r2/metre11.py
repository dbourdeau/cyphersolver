# If one sign of verse 2 stands for lam-alif (two letters), where can it be for the line to scan as tawil?
# Letters-only test as metre8; the sign at the named place is replaced by the two letters lam + alif.
import io, contextlib, collections
with contextlib.redirect_stdout(io.StringIO()):
    import metre8 as M8
M5 = M8.M5; M4 = M8.M4; ws = M8.ws
W = ['.تي', 'شري.', '.ا.', 'بالم..ه', 'تلي', 'ال.رار.', '...', 'ابن', 'ثاير']
POS = {'4.12': (0, 0), '4.14': (0, 2), '5.1': (1, 0), '5.2': (1, 1), '5.4': (1, 3), '5.5': (2, 0), '5.7': (2, 2), '5.10': (3, 2), '5.11': (3, 3),
       '5.12': (3, 4), '6.1': (3, 5), '6.2': (3, 6), '6.4': (4, 1), '6.5': (4, 2), '6.7': (5, 1), '6.8': (5, 2), '6.9': (5, 3), '6.11': (5, 5), '6.12': (5, 6),
       'F': (6, 0), '7.1': (6, 1), '7.2': (6, 2)}
def sets(words):
    S = []
    for i, w in enumerate(words):
        if i == 7: S.append(M5.FIX[7])
        elif i == 8: S.append(M5.FIX[8])
        elif w.startswith('بال') and len(w) > 4: S.append({('L' + x, False, e) for (x, _, e) in ws(w[3:])})
        elif w.startswith('ال'): S.append(ws(w, len(w) - 1, True))
        else: S.append(ws(w))
    return S
print('no lam-alif:', bool(M5.test(sets(W))))
for p, (i, j) in POS.items():
    w = W[:]; w[i] = w[i][:j] + 'لا' + w[i][j + 1:]
    r = M5.test(sets(w))
    if r:
        need = collections.Counter(h[i] for _, _, h in r)
        print('  %-5s -> %-9s SCANS  (word %d as %s)' % (p, w[i], i + 1, ' / '.join(sorted(need))))
    else: print('  %-5s -> %-9s no' % (p, w[i]))
