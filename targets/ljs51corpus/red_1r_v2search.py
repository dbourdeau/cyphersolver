"""Verse 2 of 1r.2: every hemistich split, each half searched for real words that scan as tawil.

python targets/ljs51corpus/red_1r_v2search.py <segments.json> [--minn 5] [--cap 200] [--top 12]

segments.json: {"segments": [[slot, ...], ...]} in reading order (a slot = the letters the sign may be, "" = any).
For every split point k the first k segments are searched as hemistich 1 and the rest as hemistich 2 (red_1r_tawil:
vocalised lexicon, scansion, tawil patterns). A split is reported when both halves have metrical fillings; the best
few of each half are printed with their log-count score. One half scanning alone is also reported, more briefly.
"""
import argparse, collections, json, math, pickle, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from red_1r_tawil import phonemes, weights, tawil_set, skeleton, AR, SUN


def candidates(seg, lex, minn, cap):
    p = re.compile('^' + ''.join('[' + (x or AR) + ']' for x in seg) + '$')
    c = []
    for sk, forms in lex.get(len(seg), {}).items():
        if p.match(sk):
            for w, n in forms.most_common(5):
                if n >= minn:
                    c.append((n, w))
    for pre, voc in ((['ا', 'ل'], ''), (['ب', 'ا', 'ل'], 'بِ ')):
        if seg[:len(pre)] == pre and len(seg) > len(pre) + 1:
            base = re.compile('^' + ''.join('[' + (x or AR) + ']' for x in seg[len(pre):]) + '$')
            for sk, forms in lex.get(len(seg) - len(pre), {}).items():
                if base.match(sk) and not sk.startswith('ال'):
                    for w, n in forms.most_common(3):
                        if n < minn or any(t in w for t in 'ًٌٍ'):
                            continue
                        b = w
                        if sk[0] in SUN and 'ّ' not in b[1:3]:
                            b = b[0] + 'ّ' + b[1:]
                        c.append((n, voc + 'ال' + b))
    c.sort(reverse=True)
    return c[:cap]


def search(cands, hem, limit=200000):
    prefixes = {s[:k] for s in hem for k in range(len(s) + 1)}
    res = []
    def rec(i, ph, score, words):
        if len(res) >= limit:
            return
        if i == len(cands):
            for cand in (weights(ph), weights(ph + ['C', 'C'])):
                if cand in hem:
                    res.append((score, ' '.join(words), cand)); return
            return
        for n, wd in cands[i]:
            p2 = ph
            parts = wd.split()
            for part in parts:
                p2 = p2 + phonemes(part, first=(i == 0 and part == parts[0]))
            w = weights(p2)
            if w[:-1] not in prefixes and w not in prefixes:
                continue
            rec(i + 1, p2, score + math.log(n), words + [wd])
    rec(0, [], 0.0, [])
    res.sort(reverse=True)
    return res


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('segments'); ap.add_argument('--minn', type=int, default=5)
    ap.add_argument('--cap', type=int, default=200); ap.add_argument('--top', type=int, default=12)
    a = ap.parse_args()
    segs = json.loads(Path(a.segments).read_text(encoding='utf-8'))['segments']
    raw = pickle.loads((ROOT / 'lang/cache/ar_poetry_vocalised_lexicon.pkl').read_bytes())
    lex = collections.defaultdict(dict)
    for sk, forms in raw.items():
        lex[len(sk)][sk] = forms
    C = [candidates(s, lex, a.minn, a.cap) for s in segs]
    for s, c in zip(segs, C):
        print(len(s), 'slots', len(c), 'forms:', ' | '.join(w for _, w in c[:14]), flush=True)
    hem = tawil_set()
    for k in range(2, len(segs) - 1):
        r1 = search(C[:k], hem); r2 = search(C[k:], hem)
        print(f'\n=== split after segment {k}: hemistich 1 {len(r1)} fillings, hemistich 2 {len(r2)}', flush=True)
        if r1 and r2:
            print('  BOTH HALVES SCAN')
        for r in (r1, r2):
            seen = 0
            for sc, t, w in r[:a.top]:
                print(f'   {sc:6.1f}  {t}'); seen += 1
            if seen:
                print('   --')


if __name__ == '__main__':
    main()
