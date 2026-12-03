# Control for metre8: the same test (letters only, any vowelling) on verse 1 and on real tawil lines of the corpus.
import io, contextlib, sys, random
with contextlib.redirect_stdout(io.StringIO()):
    import metre5 as M5
M4 = M5.M4
sys.path.insert(0, '.')
import metre as M
def ws(sk):
    wasl = sk.startswith('ال') or sk in ('ابن', 'اسم', 'امري')
    cap = len(sk) - (1 if wasl else 0)
    return {x for x in M4.word_scans(sk, wasl=wasl) if len(x[0]) <= cap}
def can(words): return bool(M5.test([ws(w) for w in words]))
v1 = 'بباب امير المومنين غضنفر ذو سوره فاقت علي كل زاير'.split()
print('verse 1 skeleton scans:', can(v1))
F = ['SL.SL.LSL.SLSL', 'L.SL.LSL.SLSL']; PATS = [a + b[:-1] + '.' for a in F for b in F]
def line_scan(wl):
    seq = ''; end = 'C'
    for w in wl:
        s = M.scan(w)
        if s is None: return None
        wts, wasl, e = s
        if wasl: seq = ('L' + wts) if not seq else seq[:-1] + {'S': 'L', 'V': seq[-1], 'C': 'SL'}[end] + wts
        else: seq += wts
        end = e
    return seq
ok = n = 0; short_ok = short_n = 0; bad = []
for k, l in enumerate(open('C:/Users/dbour/cypher/' + M.CORPUS, encoding='utf8')):
    if k > 120000: break
    wl = l.split()
    if not 7 <= len(wl) <= 14: continue
    s = line_scan(wl)
    if not s or not any(M.fits(s, p, True) for p in PATS): continue
    b = [M.bare(w) for w in wl]
    if any(len(x) == 0 for x in b): continue
    L = sum(map(len, b))
    if L > 39 and random.random() > 0.03: continue
    c = can(b); n += 1; ok += c
    if L <= 38: short_n += 1; short_ok += c
    if not c and len(bad) < 6: bad.append(l.strip()[:80])
print('real tawil lines passing the letters-only test: %d of %d; lines of 38 letters or fewer: %d of %d' % (ok, n, short_ok, short_n))
for x in bad: print('  missed:', x)
