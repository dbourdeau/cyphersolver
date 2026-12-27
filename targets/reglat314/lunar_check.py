"""Dream lunar on Vatican Reg. lat. 314 f. 117r against the edited text of Cambridge, CCCC 391 pp. 718-720
(L. S. Chardonnens, Anglo-Saxon Prognostics, thesis Leiden 2006, text 9.2.4/6).

Each row: moons, letters on the leaf (moon number left out), edited wording (psalm verses left out).
Score = length of the longest common subsequence / letters on the leaf. The control shuffles the edited rows.
    python lunar_check.py
"""
import random

ROWS = [
 ("1", "qqu i g cur nh db s nb nm", "quicquid uideris in gaudium conuertitur"),
 ("2-3", "nl ef ho n i an pon nb nm", "nullum effectum habent nec in animo ponas"),
 ("4-5", "ef h s nh nc spm er md e ac h", "effectum habent sed nichil nocent"),
 ("6", "qqu crt er cui eo inc oso to eao npr", "quicquid uideris certissimum cautus es consilio tuo utere"),
 ("7", "qq ud crt e", "certissimum"),
 ("8-9", "c f qq ud or m", "cito fiet que uideris"),
 ("10", "un e qq ud", "effectum habet sed nichil nocet"),
 ("11", "intr d uii f s t c e", "intra dies uii fiet somnum tuum"),
 ("12", "qq ud c e s c e", "quicquid uideris certissimum esse scias caue"),
 ("13", "i d uiiii f s t", "intra dies uiiii fiet"),
 ("14-15", "ef h et br tm pr", "effectum habent et in breui tempore fiet"),
 ("16", "pt ml t f s e d e", "post tempus fiet dolus erit"),
 ("17", "u f", "quicquid uideris fiet"),
 ("18-19", "i d x f s t", "intra dies x fiet"),
 ("20-21", "nl cg ns q u", "ne cogites quid uideris"),
 ("22", "q u c e", "certissimum est quod uideris"),
 ("23-24", "un e n i an p q u irs e", "uanissimum est"),
 ("25-26", "p h pc uig q u i d uiiii f", "intra dies uiiii erit"),
 ("27-29", "ef h n n es ac ft e", "effectum habent non nocent"),
 ("30", "i tri f som q u caue age", "in triduum fiet somnum caue"),
]


def lcs(a, b):
    p = [0] * (len(b) + 1)
    for x in a:
        q = [0]
        for j, y in enumerate(b):
            q.append(p[j] + 1 if x == y else max(p[j + 1], q[j]))
        p = q
    return p[-1]


L = [r[1].replace(" ", "") for r in ROWS]
E = [r[2].replace(" ", "") for r in ROWS]
# chance-corrected for length: subtract each edited row's mean score over all leaf rows
M = [[lcs(a, b) / len(a) for b in E] for a in L]
n = len(L)
col = [sum(M[i][j] for i in range(n)) / n for j in range(n)]
A = [[M[i][j] - col[j] for j in range(n)] for i in range(n)]
true = sum(A[i][i] for i in range(n)) / n
for r, i in zip(ROWS, range(n)):
    rank = 1 + sum(A[i][j] > A[i][i] for j in range(n))
    print(f"moon {r[0]:6} raw {M[i][i]:.2f}  rank of the right row among {n}: {rank}")
rng = random.Random(1)
T = 20000
best = 0
cnt = 0
for _ in range(T):
    p = list(range(n)); rng.shuffle(p)
    s = sum(A[i][p[i]] for i in range(n)) / n
    best = max(best, s); cnt += s >= true
print(f"mean excess score, true order {true:.3f}; best of {T} shuffles {best:.3f}; shuffles at or above true: {cnt}")
