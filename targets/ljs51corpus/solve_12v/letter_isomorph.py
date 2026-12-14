"""Boundary-free isomorph search: the sign sequence of each chain against the continuous letter stream of a corpus.
A position fits when equal signs fall on equal letters and different signs on different letters (one-to-one).
Word divisions are ignored, so a cipher that splits off wa-/fa- or joins words across a line end is still found."""
import re, sys, numpy as np
CH = {
 '12v.8':  "S1 S2 S3 S4 S5 S6 | S7 S8 S3 S7 S3 | S5 S4 S9 S6 | S3 S10 S11 S12 S7 | S13 S12 S7 S5 | S10 S3 S6 S12 S7 | S7 S5 | S14 S12 S15 S5 | S15 S1 S2 S16 S17 S7",
 '12v.11': "S1 S2 S3 S4 | S5 S4 | S6 S4 | S7 S8 S9 S3 S10 | S11 S12 S13 S13 | S6 S14 S15 | S6 S16 | S7 | S10 S2 S4 S1 | S5 S4 S13 S17 | S9 S14",
}
DIA = re.compile('[ً-ْٰـ]')
TR = str.maketrans('أإآٱىةؤئ', 'ااااي' 'ه' 'وي')
files = sys.argv[1:] or ['lang/corpora/ar-classical-poetry.txt']
for f in files:
    txt = DIA.sub('', open(f, encoding='utf8').read()).translate(TR).replace('ء', '')
    letters = re.sub('[^ا-ي]', '', txt)
    a = np.frombuffer(letters.encode('utf-32-le'), dtype=np.uint32)
    print(f, 'letters', len(a))
    for cid, line in CH.items():
        seq = line.replace('|', ' ').split(); n = len(seq)
        first = {}
        eq = [(first.setdefault(s, i), i) for i, s in enumerate(seq) if first.setdefault(s, i) != i]
        reps = sorted(set(first.values()))
        N = len(a) - n
        ok = np.ones(N, bool)
        for i, j in eq: ok &= a[i:i+N] == a[j:j+N]
        cand = np.nonzero(ok)[0]
        hits = []
        for p in cand:
            vals = [a[p+i] for i in reps]
            if len(set(vals)) == len(vals): hits.append(p)
        print(f'  {cid}: {n} signs, {len(eq)} equalities, {len(cand)} pass equalities, {len(hits)} full isomorphs')
        for p in hits[:20]:
            s = max(0, p-15); print('   ', letters[s:p], '[', letters[p:p+n], ']', letters[p+n:p+n+15])
