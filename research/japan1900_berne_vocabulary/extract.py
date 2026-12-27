"""Ordered word list of the Berne Official Vocabulary (1894) from the text layer of the Google Books PDF.

pdftotext -bbox <book.pdf> bbox.html
python3 -I -B extract.py bbox.html list.tsv
Rank = (page - 1) * 300 + column * 60 + line, unnumbered words included (each page: 5 columns of 60 words, 50 numbered).
Book page p = PDF page - 9 (the first word list page is PDF page 10). Same logic as the frozen run; paths are arguments.
"""
import re, html, sys, unicodedata, statistics as st, bisect
SRC, OUT = sys.argv[1:3]
def norm(w):
    w = unicodedata.normalize('NFKD', w).lower()
    return re.sub('[^a-z]', '', ''.join(c for c in w if not unicodedata.combining(c)))
pages = []; cur = None
rx = re.compile(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>')
for l in open(SRC, encoding='utf-8'):
    if '<page' in l: cur = []; pages.append(cur)
    m = rx.search(l)
    if m: cur.append((float(m[1]), (float(m[2]) + float(m[4])) / 2, float(m[3]), html.unescape(m[5])))
out = {}; stats = []
for pdf in range(10, len(pages) + 1):
    p = pdf - 9; W = pages[pdf - 1]; base = (p - 1) % 4 * 250
    anc = []
    for x0, y, x1, t in W:
        if re.fullmatch(r'\d{3}', t):
            n = int(t) - base
            if 0 <= n < 250: c, r = divmod(n, 50); anc.append((c, r // 10 * 12 + r % 10, x0, y, x1))
    if len(anc) < 40: stats.append((pdf, len(anc), 0)); continue
    cx = {}
    for c in range(5):
        v = [a[4] for a in anc if a[0] == c]
        if len(v) >= 5: cx[c] = st.median(v)
    if len(cx) < 3: stats.append((pdf, len(anc), 0)); continue
    ks = sorted(cx); step = st.median((cx[b] - cx[a]) / (b - a) for a, b in zip(ks, ks[1:]))
    for c in range(5):
        if c not in cx: k = min(ks, key=lambda q: abs(q - c)); cx[c] = cx[k] + (c - k) * step
    good = [a for a in anc if abs(a[4] - cx[a[0]]) < step * .25]
    byc = {}
    for c in range(5):
        A = [a for a in good if a[0] == c] or good
        sl = []
        for i in range(0, len(A)):
            for j in range(i + 8, len(A), 5):
                if A[j][1] != A[i][1]: sl.append((A[j][3] - A[i][3]) / (A[j][1] - A[i][1]))
        b = st.median(sl) if sl else None
        if b is None: continue
        byc[c] = (st.median(a[3] - b * a[1] for a in A), b)
    n = 0
    for x0, y, x1, t in W:
        w = norm(t)
        if len(w) < 2: continue
        c = max((c for c in range(5) if x0 > cx[c] - step * .22), default=None)
        if c is None or c not in byc: continue
        a, b = byc[c]; r = (y - a) / b; k = round(r)
        if not 0 <= k < 60 or abs(r - k) > .49: continue
        key = (p - 1) * 300 + c * 60 + k
        if key in out: out[key] = (out[key][0] + w, 'joined')
        else: out[key] = (w, 'ok'); n += 1
    stats.append((pdf, len(anc), n))
K = sorted(out); L = [out[k][0] for k in K]
tails = []; idx = []; prev = [-1] * len(L)
for i, w in enumerate(L):
    j = bisect.bisect_right(tails, w)
    if j == len(tails): tails.append(w); idx.append(i)
    else: tails[j] = w; idx[j] = i
    prev[i] = idx[j - 1] if j else -1
i = idx[-1]; keep = set()
while i >= 0: keep.add(i); i = prev[i]
with open(OUT, 'w') as f:
    for i, k in enumerate(K): f.write('%d\t%s\t%d\n' % (k, L[i], i in keep))
print('words', len(K), 'last rank', K[-1], 'empty slots', K[-1] + 1 - len(K), 'in order', len(keep), '%.2f %%' % (100 * len(keep) / len(K)), 'joined', sum(v[1] != 'ok' for v in out.values()))
print('weak pages', [s for s in stats if s[2] < 270][:30])
