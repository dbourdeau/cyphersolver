"""Which confirmed red letters of 1r.2 make the text least like Arabic? Leave-one-out under a character model.

python targets/ljs51corpus/red_1r_suspects.py <transcription.tsv> [--model ar-classical-poetry] [--beam 200]

The text is the run of signs (word dividers as spaces). Each slot allows its sure gloss (a dotless tooth ٮ/ں any
tooth letter), its type's letter where the type's sure glosses agree, else any letter, minus the letters the reader
ruled out. A beam search under the model gives the best score of the whole text. Then each sure gloss in turn is
set free (any letter but the ruled-out ones, its type constraint dropped for that slot) and the best score is
recomputed: the gain is how much the text improves without that letter. Large gains mark letters that fight their
neighbours, the likeliest misreadings or mismatched signs; a reader should look at those first.
"""
import argparse, collections, csv, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lang import lm

AR = 'ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
TEETH = 'بتثني'


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('tsv'); ap.add_argument('--model', default='ar-classical-poetry')
    ap.add_argument('--beam', type=int, default=200); a = ap.parse_args()
    rows = [r for r in csv.DictReader((l for l in open(a.tsv, encoding='utf-8') if not l.startswith('#')), delimiter='\t')]
    m = lm.load(a.model)
    scheme = 'arabic28' if a.model == 'ar-classical-poetry' else 'arabic'
    nm = lambda s: lm.norm(s, scheme)
    allow_t = collections.defaultdict(lambda: set(AR))
    for r in rows:
        if r['type'] != 'X' and r['conf'] == 'sure' and r['gloss'] not in ('', '?'):
            g = r['gloss']; allow_t[r['type']] &= set(TEETH if g in ('ٮ', 'ں') else nm(g))
    def opts(r, free=False):
        bad = set(r.get('not') or '')
        if not free and r['conf'] == 'sure' and r['gloss'] not in ('', '?'):
            s = set(TEETH if r['gloss'] in ('ٮ', 'ں') else nm(r['gloss']))
        elif not free and r['type'] != 'X' and allow_t[r['type']] != set(AR):
            s = allow_t[r['type']]
        else:
            s = set(AR)
        return sorted((s - bad) or s)
    def best(free_i=None):
        beam = [('', 0.0)]
        for i, r in enumerate(rows):
            pre = ' ' if r['div_before'] == '1' else ''
            nb = []
            for txt, sc in beam:
                for ch in opts(r, i == free_i):
                    t = txt + pre + ch
                    w = nm(t[-6:]); w0 = nm(t[-6:-1 - len(pre)]) if len(t) > 1 + len(pre) else ''
                    nb.append((t, sc + m.score(w) - (m.score(w0) if w0 else 0)))
            nb.sort(key=lambda x: -x[1]); beam = nb[:a.beam]
        return beam[0]
    base_t, base = best()
    print(f'model {a.model}; best with every confirmed letter: {base:.1f}\n  {base_t}')
    res = []
    for i, r in enumerate(rows):
        if r['conf'] == 'sure' and r['gloss'] not in ('', '?'):
            t, sc = best(i)
            res.append((sc - base, r['sign'], r['gloss'], t))
    res.sort(reverse=True)
    print('confirmed letters, most suspect first (gain when set free; letter the model would rather have):')
    for g, sid, gl, t in res[:15]:
        k = [x['sign'] for x in rows].index(sid)
        # the letter chosen at that slot: rebuild the alignment by walking the text
        pos, out = 0, None
        for j, r in enumerate(rows):
            if r['div_before'] == '1': pos += 1
            if j == k: out = t[pos]; break
            pos += 1
        print(f'  {sid}: red {gl} -> {out}  gain {g:.1f}')


if __name__ == '__main__':
    main()
