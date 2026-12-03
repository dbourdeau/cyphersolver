# How many letters does a real tawil line have, written as the cipher writes (no vowels, no hamza)?
# Lines of the verse corpus are scanned; those that scan as tawil (28 syllables, or 27/26 with kharm) are kept.
import sys, collections
import metre as M
F = ['SL.SL.LSL.SLSL', 'L.SL.LSL.SLSL']
PATS = [a + b[:-1] + '.' for a in F for b in F]
def line_scan(ws):
    seq = ''; end = 'C'
    for w in ws:
        s = M.scan(w)
        if s is None: return None
        wts, wasl, e = s
        if wasl: seq = ('L' + wts) if not seq else seq[:-1] + {'S': 'L', 'V': seq[-1], 'C': 'SL'}[end] + wts
        else: seq += wts
        end = e
    return seq
cnt = collections.Counter(); alif = collections.Counter(); n = 0; kh = 0
V1 = 'بباب امير المومنين غضنفر ذو سوره فاقت علي كل زاير'.replace(' ', '')
for k, l in enumerate(open(M.CORPUS, encoding='utf8')):
    if k > 400000: break
    ws = l.split()
    if not 7 <= len(ws) <= 16: continue
    s = line_scan(ws)
    if not s: continue
    hit = [p for p in PATS if M.fits(s, p, True)]
    if not hit: continue
    b = ''.join(M.bare(w) for w in ws)
    n += 1; cnt[len(b)] += 1; kh += len(hit[0]) < 28
    if len(b) <= 38 and cnt[len(b)] <= 3: print('   short example:', len(b), l.strip()[:90])
tot = sum(cnt.values()); cum = 0
print('tawil lines found', n, 'with kharm', kh)
for L in sorted(cnt):
    cum += cnt[L]
    if L <= 42 or L % 4 == 0: print(L, cnt[L], '%.2f%%' % (100 * cum / tot))
print('verse 1 letters', len(V1), '; verse 2 signs 37')
# second measure: letters other than alif (an alif never carries a syllable of its own)
na = collections.Counter()
for k, l in enumerate(open(M.CORPUS, encoding='utf8')):
    if k > 400000: break
    ws = l.split()
    if not 7 <= len(ws) <= 16: continue
    s = line_scan(ws)
    if not s or not any(M.fits(s, p, True) for p in PATS): continue
    b = ''.join(M.bare(w) for w in ws); na[len(b) - b.count('ا')] += 1
tot = sum(na.values()); cum = 0
print('letters other than alif, tawil lines:')
for L in sorted(na):
    cum += na[L]
    if L <= 36: print(L, na[L], '%.2f%%' % (100 * cum / tot))
print('verse 1:', len(V1) - V1.count('ا'), ' verse 2: 37 - 6 = 31')
