"""blind_run.py [chains] [sweeps]          solves the letter with no crib, from ../transcription.txt alone
blind_run.py [chains] [sweeps] shuffle  solves six times the same cover words dealt out at random over their places: what the solver makes of a text
                                        without sense. Breaks and runs of graphic signs stay where they are.

The solver sees the cover words of the first copy in their order, a mark for every run of graphic signs, and a break at the end of each page. Words in clear are
not told apart from cover words. The small signs that add an ending (SR, x, mr) are left out. From ../key.json it takes only the list of spellings that belong
to one cover. The values of the key are used at the end, to count the tokens that came out right: the same word, or one that begins with the same four letters."""
import collections, concurrent.futures as cf, json, os, random, re, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
KEY = json.load(open(os.path.join(HERE, '..', 'key.json'), encoding='utf-8'))['covers']

def tokens():
    BY = {s: c for c, e in KEY.items() for s in [*e.get('spellings', []), c]}; L = []; out = []; last = None
    for l in open(os.path.join(HERE, '..', 'transcription.txt'), encoding='utf-8'):
        m = re.match(r'(\d[LR]?)\.(\d+)  (.*)', l.rstrip('\n'))
        if not m: continue
        page, n, t = m.group(1), int(m.group(2)), re.findall(r'\{[^}]*\}|\S+', m.group(3))
        if page == '3R' and n >= 40 or page == '4L' and n < 33: continue                    # the passage copied twice
        if '‡' in t: t = t[t.index('‡') + 1:]
        L.append((page, t))
    for i, (page, ts) in enumerate(L):
        if last not in (None, page): out.append('|')
        last = page
        for t in ts:
            if t.startswith('{'):
                if t[1].isdigit(): out.append('<SYM>')
                continue
            if t in ('.', '‡', 'SR', 'x', 'mr') or t.startswith('='): continue
            if t.endswith('='): t = t[:-1].rstrip('?') + next((x[1:] for x in (L[i + 1][1] if i + 1 < len(L) else []) if x.startswith('=')), '')
            u = t.strip('*'); u = u[:-1] if len(u) > 1 and u.endswith('?') else u
            out.append(BY.get(u) or BY.get(re.sub(r'[\[\]]', '', u)) or u)
    return out

def problem(minf=3, mix=0):
    from wsolve import Model, Problem
    from prep_corpus import key
    T = tokens(); n = collections.Counter(T); clear = {}
    if mix:
        at = [i for i, t in enumerate(T) if t[0] not in '<|']; v = [T[i] for i in at]; random.Random(mix).shuffle(v)
        for i, t in zip(at, v): T[i] = t
    for t in n:                                                    # a rare word may be in clear: small bonus for itself
        k = key(re.sub(r'[^\w]', '', t).replace('_', '').replace('ꝭ', 'es').lower()).split('|')[0] if t[0] not in '<|' else ''
        if len(k) >= 4: clear[t] = (k, 8.0 if n[t] <= 2 else 3.0 if n[t] <= 4 else 0.0)
    return Problem(T, Model(), minf=minf, clear=clear)

def run(a): P = problem(mix=a[2]); return a[0], *P.solve(a[0], sweeps=a[1]), a[2]

def right(w, v):
    from prep_corpus import key
    if w == '<name>': return v[0].isupper() or v.startswith(('rey ', 'la '))
    if v == 'vuestra señoría': return w in ('@VSENORIA', key('vuestra'), key('señoría'))
    K = [x for y in v.split() for x in key(y).split('|')]; return any(w == k or len(k) >= 4 and w[:4] == k[:4] for k in K)

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); ch = int(sys.argv[1]) if len(sys.argv) > 1 else 12; sw = int(sys.argv[2]) if len(sys.argv) > 2 else 200; t = time.time()
    if 'shuffle' in sys.argv:
        with cf.ProcessPoolExecutor(min(6, ch)) as ex: R = list(ex.map(run, [(s, sw, 1 + s % 6) for s in range(1, ch + 1)]))
        for m in sorted({r[3] for r in R}): print(f'random order {m}: best score {max(r[1] for r in R if r[3] == m):9.0f}   chains', '  '.join(f'{r[1]:.0f}' for r in R if r[3] == m))
        sys.exit(print(round(time.time() - t), 's'))
    with cf.ProcessPoolExecutor(min(6, ch)) as ex: R = sorted(ex.map(run, [(s, sw, 0) for s in range(1, ch + 1)]), key=lambda r: -r[1])
    P = problem(); top = [x for x in P.types if x in R[0][2]]; sure = [x for x in top if KEY.get(x, {}).get('grade') == 'sure']; N = sum(P.cnt[x] for x in sure)
    print(len(P.tokens), 'tokens;', len(top), 'cover words with three places or more are solved,', len(sure), 'of them have a sure value in the key')
    for s, sc, tab, _ in R:
        ok = [x for x in sure if right(tab[x], KEY[x]['plain'])]; print(f'chain {s:2d}  score {sc:9.0f}   tokens as in the key {sum(P.cnt[x] for x in ok) / N:.1%}   covers {len(ok)}/{len(sure)}   of the 40 commonest {sum(x in ok for x in sure[:40])}')
    print('best chain, commonest covers: ' + '  '.join(f'{x}={R[0][2][x]}' + ('' if x not in sure or right(R[0][2][x], KEY[x]['plain']) else f' (key: {KEY[x]["plain"]})') for x in top[:60])); print(round(time.time() - t), 's')
