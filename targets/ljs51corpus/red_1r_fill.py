"""Fill the unread signs of 1r.2 (f. 1r) with an Arabic character model, from a transcription TSV.

python targets/ljs51corpus/red_1r_fill.py <transcription.tsv> [--divider space|alif] [--beam 400]

Each sign takes: its read gloss (fixed when 'sure', else a strong prior), else the letter its type takes elsewhere
(the most frequent read gloss of the type), else any letter. Dotless glosses (ٮ, ں) allow ب ت ث ن ي. The alif-with-
three-dots marks are tried as word spaces or as alif. A beam search over the whole text under ar-mamluk (lang/)
gives the best fillings; letters fixed by a sure gloss never change.
"""
import argparse, csv, collections, math, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lang import lm

LET = list('ابتثجحخدذرزسشصضطظعغفقكلمنهوية')
DOTLESS = {'ٮ': 'بتثني', 'ں': 'ني'}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tsv'); ap.add_argument('--divider', default='space'); ap.add_argument('--beam', type=int, default=400)
    a = ap.parse_args()
    rows = [r for r in csv.DictReader((l for l in open(a.tsv, encoding='utf-8') if not l.startswith('#')), delimiter='\t')]
    bytype = collections.defaultdict(collections.Counter)
    for r in rows:
        g = r['gloss'].strip()
        if g and g != '?' and r['type'] != 'X':
            bytype[r['type']][g] += 1
    m = lm.load('ar-mamluk')
    norm = lambda s: lm.norm(s, 'arabic')
    # per position: list of (letter, logprior)
    seq = []
    for r in rows:
        if r['div_before'] == '1':
            seq.append(([(' ', 0.0)] if a.divider == 'space' else [('ا', 0.0)], 'div'))
        g = r['gloss'].strip(); conf = r.get('conf', '').strip()
        opts = {}
        if g and g != '?':
            for ch in DOTLESS.get(g, g if len(g) == 1 else g[0]):
                opts[ch] = 0.0
            for ch in LET:
                opts.setdefault(ch, -9.0 if conf == 'sure' else -4.0)
        elif r['type'] != 'X' and bytype[r['type']]:
            tot = sum(bytype[r['type']].values())
            for ch, n in bytype[r['type']].items():
                for c2 in DOTLESS.get(ch, ch):
                    opts[c2] = max(opts.get(c2, -99), math.log(n / tot))
            for ch in LET:
                opts.setdefault(ch, -3.0)
        else:
            opts = {ch: -1.0 for ch in LET}
        seq.append((sorted(opts.items(), key=lambda x: -x[1]), r['sign']))
    # beam over the text; the model scores characters with spaces kept between words
    beam = [('', 0.0)]
    for opts, sid in seq:
        nb = []
        for txt, sc in beam:
            for ch, pr in opts:
                t = txt + ch
                lp = m.score(norm(t[-6:])) - (m.score(norm(t[-6:-1])) if len(t) > 1 else 0)
                nb.append((t, sc + lp + pr))
        nb.sort(key=lambda x: -x[1]); beam = nb[:a.beam]
    for t, sc in beam[:8]:
        print(round(sc, 1), t)


if __name__ == '__main__':
    main()
