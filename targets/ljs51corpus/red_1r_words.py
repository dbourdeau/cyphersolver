"""Word solver for 1r.2 (f. 1r): split the sign run into dictionary words that fit the red glosses and sign types.

python targets/ljs51corpus/red_1r_words.py <transcription.tsv> [--fix TYPE=letter ...] [--top 3]

Words come from the Mamluk corpora in lang/corpora (ar-*.txt) and the casebook's plaintexts, with their counts.
The alif-with-three-dots marks are word breaks that no word may cross; a line end is an optional break.
Each slot allows: a sure gloss (a dotless tooth ٮ/ں allows ب ت ث ن ي) — hard; a probable gloss — soft (other
letters cost 2.5); a type with a letter fixed by --fix or by its agreeing glosses (TRUST) — hard; anything else —
free, at a small cost. A dynamic programme over the run picks the words that maximise log count plus slot costs;
unknown stretches may be left as a 'gap' (cost per slot) so one bad slot does not force nonsense on its neighbours.
"""
import argparse, collections, csv, json, math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lang import lm

AR = 'ابتثجحخدذرزسشصضطظعغفقكلمنهوية'
TEETH = 'بتثني'
TRUST = {'B': 'ا', 'C4': 'ل', 'N': 'ب', 'E': 'ر', 'D2': 'و', 'G1': 'ك', 'D3': 'نيت'}


def norm(s):
    return re.sub('[^' + AR + ' ]', ' ', lm.norm(s, 'arabic'))


def vocab():
    c = collections.Counter()
    for f in sorted((ROOT / 'lang/corpora').glob('ar-*.txt')):
        c.update(norm(f.read_text(encoding='utf-8', errors='ignore')).split())
    for ch in json.loads((ROOT / 'targets/ljs51corpus/chains_all.json').read_text(encoding='utf-8')):
        pt = ch.get('plaintext') or {}
        t = pt.get('text') if isinstance(pt, dict) else pt
        if t and t != 'not read':
            c.update({w: 5 for w in norm(t).split()})
    return c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tsv'); ap.add_argument('--fix', nargs='*', default=[]); ap.add_argument('--top', type=int, default=1)
    ap.add_argument('--gap', type=float, default=4.0); ap.add_argument('--alif', action='store_true'); ap.add_argument('--derive', action='store_true'); ap.add_argument('--softdiv', action='store_true')
    a = ap.parse_args()
    rows = [r for r in csv.DictReader((l for l in open(a.tsv, encoding='utf-8') if not l.startswith('#')), delimiter='	')]
    # with --derive a type's letter is what its sure glosses allow in common (a dotless tooth allows any tooth
    # letter); a type whose glosses leave nothing in common stays free
    if a.derive:
        allow = collections.defaultdict(lambda: set(AR))
        for r in rows:
            if r['type'] != 'X' and r['conf'] == 'sure' and r['gloss'] not in ('', '?'):
                g = r['gloss']; allow[r['type']] &= set(TEETH if g in ('ٮ', 'ں') else lm.norm(g, 'arabic'))
        fixed = {t: ''.join(sorted(v)) for t, v in allow.items() if v}
        print('type letters:', fixed)
    else:
        fixed = dict(TRUST)
    fixed.update(dict(f.split('=') for f in a.fix))
    V = vocab(); tot = sum(V.values())
    bylen = collections.defaultdict(list)
    for w, n in V.items():
        if n >= 2 and 1 <= len(w) <= 10:
            bylen[len(w)].append(w)
    words_by_len = {L: '\n'.join(ws) for L, ws in bylen.items()}
    # slots
    slots, hard_break = [], set()
    for r in rows:
        if r['div_before'] == '1' and a.alif:
            slots.append({'id': r['sign'] + 'a', 'allow': 'ا', 'soft': None})   # the mark read as a plain alif
        elif r['div_before'] == '1' and slots and not a.softdiv:
            hard_break.add(len(slots))
        g = r['gloss'] if r['gloss'] not in ('', '?') else None
        allow, soft = None, None
        if g and r['conf'] == 'sure':
            allow = TEETH if g in ('ٮ', 'ں') else lm.norm(g, 'arabic')
        elif g:
            soft = TEETH if g in ('ٮ', 'ں') else lm.norm(g, 'arabic')
        if r['type'] in fixed:
            f = fixed[r['type']]
            allow = ''.join(ch for ch in (allow or AR) if ch in f) or f   # a fixed type wins over a dotless gloss
        if r.get('not'):    # letters the reader ruled out for this sign
            allow = ''.join(ch for ch in (allow or AR) if ch not in r['not'])
        # a soft letter costs by the reader's confidence: probable 3, guess 1.2 (anything else, the default 2.5)
        slots.append({'id': r['sign'], 'allow': allow, 'soft': soft, 'pen': {'probable': -3.0, 'guess': -1.2}.get(r['conf'], -2.5)})
    n = len(slots)

    def cost(i, ch):
        s = slots[i]
        if s['allow'] and ch not in s['allow']:
            return None
        if s['soft'] and ch not in s['soft']:
            return s.get('pen', -2.5)
        return 0.0 if (s['allow'] or s['soft']) else -0.4

    cache = {}

    def cands(i, j):          # dictionary words for slots i..j-1
        if (i, j) in cache:
            return cache[(i, j)]
        L = j - i
        pat = ''.join('[' + (slots[k]['allow'] or AR) + ']' for k in range(i, j))
        out = []
        for w in re.findall('^' + pat + '$', words_by_len.get(L, ''), re.M):
            c = sum(cost(i + k, w[k]) for k in range(L))
            out.append((math.log(V[w] / tot) + c, w))
        out.sort(reverse=True)
        cache[(i, j)] = out[:a.top + 4]
        return cache[(i, j)]

    # DP: best[i] = best parse of slots[:i]
    best = [(-1e9, [])] * (n + 1); best[0] = (0.0, [])
    for j in range(1, n + 1):
        cand = []
        for i in range(max(0, j - 10), j):
            if any(b in hard_break for b in range(i + 1, j)):
                continue   # a word may not cross a divider
            if best[i][0] <= -1e8:
                continue
            for sc, w in cands(i, j)[:a.top]:
                cand.append((best[i][0] + sc, best[i][1] + [(i, j, w)]))
            # a gap: an unread stretch
            cand.append((best[i][0] - a.gap * (j - i) - 3, best[i][1] + [(i, j, '?' * (j - i))]))
        best[j] = max(cand, key=lambda x: x[0])
    sc, parse = best[n]
    line = lambda k: slots[k]['id'].split('.')[0]
    out, cur = [], None
    for i, j, w in parse:
        if line(i) != cur:
            cur = line(i); out.append(f'\nline {cur}: ')
        out.append(('· ' if i in hard_break else '') + w + ' ')
    print(f'score {sc:.1f} over {n} slots ({sc / n:.2f} a slot)', ''.join(out))
    print('words:', ', '.join(f'{slots[i]["id"]}-{slots[j - 1]["id"]}={w}' for i, j, w in parse if '?' not in w))


if __name__ == '__main__':
    main()
