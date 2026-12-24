"""Arabe 2718: line up the signs with the reading word by word and mark every word that has a fault.
python -X utf8 words_2718.py  -> words_2718.tsv
A fault = a digit that differs, is missing or is extra, or a dot count that gives another letter. A missing dot is no fault (the scribe
leaves many out), so an undotted sign fits every letter of its digit. Of equally good alignments the one with the fewest faulty words is kept."""
import os, re
from functools import lru_cache
H = os.path.dirname(os.path.abspath(__file__)); A = 'ابجدهوزحطيكلمنسعفصقرشتثخذضظغ'
V = {c: (i % 9 + 1, i // 9) for i, c in enumerate(A)}; V['ى'] = (1, 1)
R = {'93R-1': 'بسم الله الرحمن الرحيم', '93R-2': 'وما رميت اذ رميت ولكن الله رمى', '93R-3': 'وليبلى المومنين منه بلا حسنا حسنا حسن', '93R-4': 'اللهم اني اسالك ان تحبو حامل كتابي هذا', '93R-6': 'بحولك وقوتك يا قدير',
     '93L-1': 'اللهم اني اسالك', '93L-2': 'يا حكيم يا قدير ان تكفي', '93L-3': 'حامل كتابي هذا', '93L-4': 'شر شي يوذيه', '93L-5': 'من حاكم ظالم او سلطان جاير', '93L-6': 'اكفيه شرهم واربط السنتهم', '93L-7': 'واعم ابصارهم', '93L-8': 'انك على ما تشا قدير',
     '94Ra-1': 'اسمه العظيم الاعظم', '94Ra-2': 'الذي لم يلد ولم يولد ولم يكن له كفوا احد', '94Rb': 'الف لا حول ولا قوت الا بالله', '202-1': 'الم تر الى الذين خرجوا من ديارهم', '202-2': 'موتوا موتوا موتوا'}
def fit(signs, word):
    """(edits, notes) of the best alignment of some signs with one word."""
    @lru_cache(None)
    def f(i, j):
        if i == len(signs) and j == len(word): return (0, ())
        o = []
        if i < len(signs) and j < len(word):
            d, k = signs[i]; D, K = V[word[j]]; e, n = f(i + 1, j + 1)
            o.append((e, n) if d == D and k in (0, K) else (e + 1.1, (f'{d}{"." * k} for {word[j]}',) + n) if d == D else (e + 1.5, (f'{d} for {word[j]}',) + n))
        if i < len(signs): e, n = f(i + 1, j); o.append((e + 1, (f'extra {signs[i][0]}',) + n))
        if j < len(word): e, n = f(i, j + 1); o.append((e + 1, (f'no sign for {word[j]}',) + n))
        return min(o, key=lambda x: x[0])
    return f(0, 0)
rows = []
for l in open(os.path.join(H, 'passages_2718.tsv'), encoding='utf-8'):
    if l[0] == '#': continue
    p, s = l.split('\t')[:2]; s = tuple((int(x[0]), {'': 0, '.': 1, ':': 2}[x[1:]]) for x in s.split()); w = R[p].split()
    @lru_cache(None)
    def g(i, k):
        if k == len(w): return (0, 0, ()) if i == len(s) else (999, 999, ())
        best = (999, 999, ())
        for m in range(max(i, i + len(w[k]) - 3), min(len(s), i + len(w[k]) + 6) + 1):
            e, n = fit(s[i:m], w[k]); r = g(m, k + 1)
            best = min(best, (round(e + r[0], 2), bool(n) + r[1], ((w[k], s[i:m], n),) + r[2]), key=lambda x: x[:2])
        return best
    rows += [(p, a, ' '.join(str(d) + '.' * k for d, k in b), '; '.join(n)) for a, b, n in g(0, 0)[2]]
if __name__ == '__main__':
    with open(os.path.join(H, 'words_2718.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('passage\tword\tsigns\tfaults\n'); f.writelines('\t'.join(r) + '\n' for r in rows)
    dig = [r for r in rows if re.search('extra|no sign|^\\d for|; \\d for', r[3])]; bad = [r for r in rows if r[3]]
    print(len(rows), 'words;', len(dig), 'with a digit fault;', len(bad) - len(dig), 'with only a wrong dot;', len(rows) - len(bad), 'without fault')
    for r in bad: print(*r, sep=' | ')
