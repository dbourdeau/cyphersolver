"""Is the key right, and could chance do as well? Word breaks are ignored and every letter may go s places back or on, in
all notices, so the test is harder on the key than the reading is. Score = share of the letters that French words of four
letters or more can cover. Compared: the 12 shifts, and the right shift on the same letters in 20 shuffled orders."""
import gzip, random, sys, datetime, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from decode import load, run, A, R, mv
import re
T = {}
for w in gzip.open(R/'scripts/words_fr.txt.gz', 'rt', encoding='utf-8').read().split():
    if len(w) > 3:
        t = T
        for c in w: t = t.setdefault(c, {})
        t['.'] = 1
def score(c, s):
    o = [{a, b} for a, b in zip(mv(c, -s), mv(c, s))]; n = len(c); best = [0]*(n+1)
    for i in range(n-1, -1, -1):
        best[i] = best[i+1]; st = [(T, i)]
        while st:
            t, j = st.pop()
            if '.' in t: best[i] = max(best[i], j-i+best[j])
            if j < n: st += [(t[x], j+1) for x in o[j] if x in t]
    return best[0]/n
random.seed(1); N = load(); out = []; right = above = 0; a = b = c = 0
for n in N:
    t = ''.join(x for w in n['W'] if '=' in w and w[0] != '#' for x in w.split('=')[0] if x in A); s = int(n['s'])
    r = {k: score(t, k) for k in range(1, 13)}; sh = [score(''.join(random.sample(t, len(t))), s) for _ in range(20)]
    o = max((v, k) for k, v in r.items() if k != s); right += r[s] > o[0]; above += r[s] > max(sh); a += r[s]; b += o[0]; c += max(sh)
    out.append(f"{n['id']:12}{n['head']:14} shift {s:2}: {r[s]:.2f}   best other shift {o[1]:2}: {o[0]:.2f}   best of 20 shuffles: {max(sh):.2f}")
out.append(f'right shift best of 12 in {right} of {len(N)}; above all 20 shuffles in {above} of {len(N)}; means {a/len(N):.2f} / {b/len(N):.2f} / {c/len(N):.2f}')
D = datetime.date; J = 'lundi mardi mercredi jeudi vendredi samedi dimanche'.split()
out.append('\nWeekdays named in the readings, against the calendar:')
for d, w, q in [(D(1899,7,1),'samedi','1 July 1899: samedi, dimanche, lundi (printed that Saturday)'),(D(1899,10,16),'lundi','11 October 1899: lundi seize'),
                (D(1900,2,11),'dimanche','7 February 1900: dimanche II fév.'),(D(1900,3,7),'mercredi','21 February 1900: mercredi 7 mars'),(D(1900,3,12),'lundi','21 February 1900: lundi douze'),
                (D(1900,3,16),'vendredi','21 February 1900: vendredi 16'),(D(1900,5,21),'lundi','12 and 16 May 1900: lundi vingt et un')]:
    out.append(f"  {q}: {d} was a {J[d.weekday()]} - {'agrees' if J[d.weekday()] == w else 'DISAGREES'}")
M = [12]+list(range(1, 12)); bad = []
for n in N:
    y, m, d = int(n['id'][:4]), int(n['id'][5:7]), int(n['id'][8:10]); h = re.match(r'(?:Elle, )?(\d+)', n['head'])
    if h and int(h[1]) > d: m = m-1 or 12            # a heading later than the printing day is a day of the month before
    if M[m-1] != int(n['s']): bad.append(n['id'])
out.append(f'\nShift = month of writing minus one (January 12): holds for {len(N)-len(bad)} of {len(N)} notices; exceptions: {bad or "none"}')
print('\n'.join(out)); (R/'results/check.txt').write_text('\n'.join(out)+'\n', encoding='utf-8', newline='\n')
