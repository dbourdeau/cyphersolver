"""Compare the frozen reading (reading_f34-63.tsv) with the printed text (print_cheruel.txt), word by word.
The clear parts of the leaves are used only to keep the two texts aligned; only cipher words are counted.
Run: python print_check.py    (standard library only)"""
import contextlib, difflib, io, os, re, runpy
from collections import Counter
H = os.path.dirname(os.path.abspath(__file__))
with contextlib.redirect_stdout(io.StringIO()): R = runpy.run_path(os.path.join(H, 'read_f34-63.py'))
norm, rd = R['norm'], R['rd']
def fold(w):                                  # spelling only: accents, i/j/y, u/v, final z, doubled letters, ct = t
    w = re.sub(r'(ait|ais|aient)$', lambda m: 'o' + m[1][1:], w) if w not in ('fait', 'mais') else w
    w = re.sub(r'(.)\1+', r'\1', norm(w).replace('ct', 't').replace('sc', 'c')); return re.sub('z$', 's', w)
def split(t):                                 # elided words and titles as in the print
    t = re.sub(r'S\. ?A\. ?R\.', 'SAR', t).replace('’', "'")
    t = re.sub(r'\bvo\.', 'vous', t); t = re.sub(r'\bpo\.', 'pour', t); t = re.sub(r'\b(vre)\b', 'vostre', t); t = re.sub(r'\bMr\b', 'M.', t)
    return [x for x in re.findall(r"<[^>]*>|[^\s'\-.,;:()?/]+", t)]
clear = {r[0]: ((r[3] if len(r) > 3 else ''), (r[2] if len(r) > 2 else '')) for r in rd(H, 'blind_transcription_f34-63.txt')}
by = {}
for i, w, c, s in R['words']: by.setdefault(i, []).append((w, c, s))
def leafof(i): return '34v' if i[:3] == '34v' else '35r' if i[:3] == '35r' else '50r-52r' if i[0] == '5' else '63r.01-07' if i < '63r.08' else '63r.08-63v'
tot = Counter(); seen = set(); LAB = 'ABCDE'
for title, leaf, text in rd(H, 'print_cheruel.txt'):
    mine = []                                 # (folded, shown, class or None for clear text, run)
    for i in by:
        if leafof(i) != leaf: continue
        for x in split(clear[i][0]): mine.append((fold(x), x, None, i))
        for w, c, s in by[i]:
            for x in split(re.sub(r'\{.*\}', '', w)): mine.append((x if x[0] == '<' else fold(x), x, c, i, s))
        for x in split(clear[i][1]): mine.append((fold(x), x, None, i))
    pr = split(text); P = [fold(x) for x in pr]; n = Counter(); same = Counter(); near = Counter(); diff = []
    for x in mine:
        if x[2] is not None: n[x[2]] += 1
    for op, a, b, c, d in difflib.SequenceMatcher(None, [x[0] for x in mine], P, autojunk=False).get_opcodes():
        A = mine[a:b]; ci = [x for x in A if x[2] is not None]
        if op == 'equal':
            for x in ci: same[x[2]] += 1; seen.update(x[4])
        elif ci:
            if len(A) == d - c and all(difflib.SequenceMatcher(None, x[0], y).ratio() >= .74 for x, y in zip(A, P[c:d])):
                for x in ci: near[x[2]] += 1; seen.update(x[4])
                k = 'spelling'
            else: k = 'DIFFERS '
            diff.append('   %s %s  %s | print: %s' % (k, ci[0][3], ' '.join('%s[%s]' % (x[1], LAB[x[2]]) if x[2] is not None else '(' + x[1] + ')' for x in A), ' '.join(pr[c:d]) or '-'))
        elif op == 'insert' and mine[max(a - 1, 0)][2] is not None and mine[min(a, len(mine) - 1)][2] is not None:
            diff.append('   ONLY PRINT %s after %s: %s' % (mine[a - 1][3], mine[a - 1][1], ' '.join(pr[c:d])))
    print('\n' + title + ' = f. ' + leaf); N = sum(n.values()); print('cipher words %d: same %d, spelling only %d, other %d' % (N, sum(same.values()), sum(near.values()), N - sum(same.values()) - sum(near.values())))
    print('  by class (same + spelling / words):', ', '.join('%s %d/%d' % (LAB[k], same[k] + near[k], n[k]) for k in range(5) if n[k])); print('\n'.join(diff))
    for k in range(5): tot[k, 0] += same[k] + near[k]; tot[k, 1] += n[k]
print('\nall printed parts, by class:', ', '.join('%s %d/%d' % (LAB[k], tot[k, 0], tot[k, 1]) for k in range(5)))
ctx = R['ctx']; plain = {t for t in ctx if ctx[t][0]}; ok = {t for t in plain if t in seen}
print('context values met in a word that agrees with the print: %d of %d; never: %s' % (len(ok), len(plain), ', '.join(sorted(plain - ok)) or 'none'))
