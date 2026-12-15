"""Metre test for cipher 1r.2 (Penn LJS 51, f. 1r): is the enciphered text two lines of classical verse, and of which metre?

The same writer's cipher 42v.3 is two verses of about 80 letters. 1r.2 has 79 signs on six lines (16, 15, 14, 12, 12,
10 signs), one sign per letter, no short vowels, and twelve word dividers that mark some (not all) word breaks.

    PYTHONUTF8=1 python targets/ljs51corpus/red_1r_metre.py [--tsv T] [--out DIR] [--orders 4 5]
                                                          [--n-verse 60] [--n-prose 200] [--n-shuffle 100]

Input
  Ashaar (arbml/Ashaar_dataset, Hugging Face): the two parquet files in lang/corpora/_ashaar/ (downloaded there by
  lang/build_ar_poetry.py if missing). Column poem_meter is a class label (0 basit, 1 khafif, 2 rajaz, 3 ramal,
  4 sari', 5 tawil, 6 kamil, 7 mutadarik, 8 mutaqarib, 9 mujtathth, 10 madid, 11 mudari', 12 muqtadab, 13 munsarih,
  14 nathr = prose, 15 hazaj, 16 wafir). poem_verses is a flat list of hemistichs, a verse = two consecutive items.
  Only the pre-modern eras of build_ar_poetry.ERAS are used.
  Ashaar has lost every hamzated alif below (and madda alif): 'إن' appears as 'ِن'. repair() puts an alif back where a
  vowel sign stands at a word start or right after another vowel sign; unvocalised losses cannot be repaired.
  Text is reduced with lm.norm(text, 'arabic'); then ta marbuta is folded to ha (the cipher's ha sign is used
  word-finally, the transcription has no ta marbuta gloss), so the alphabet is space + 28 letters.
  Prose for the controls: OpenITI al-'Umari al-Ta'rif + al-Safadi Alhan al-sawaji' + Kashf al-hal (lang/corpora),
  verse lines (with '%~%' or ' ... ') dropped.
  1r.2: review/transcription_v5b.tsv. gloss = letter when conf 'sure'; 'ٮ' = ب ت ث ن ي; 'ں' = ن ي; '?' = any letter
  except those in 'not'. div_before = 1 is a forced word break; every other letter boundary (line ends included)
  may or may not be a word break.

Stages and outputs (all in --out)
  1. lengths.tsv: per metre with >= 2,000 verses, letters per hemistich and per verse (mean, sd, 5/50/95 %), words
     per hemistich.
  2. fit_counts.tsv: P(79 letters) for 1, 2 (two verses = 4 hemistichs), 3 and 6 hemistichs, from consecutive runs
     inside poems (exact and +-2), and the line-as-hemistich test: share of three-verse runs whose six hemistichs
     match the six line lengths (exact, and each within +-1), plus the log-likelihood of the six counts.
  3. One letter model per metre (lm.DenseLM, orders 4 and 5, space kept), each trained on the same number of
     letters (the size of the smallest), from 90 % of the poems; the other 10 % gives verse controls. A pooled-verse
     model and a prose model of the same size give a verse-vs-prose log-likelihood ratio.
     Scoring: exact forward sum over every filling of the open signs and every optional word break (a pruned
     state set, beam 4000, states 30 nats below the best dropped), so the score is log P(confirmed letters,
     forced breaks). Controls, each masked like 1r.2 (same sure / ٮ / ں / ? positions, twelve forced breaks drawn
     from the true breaks): held-out verse windows of each metre (79 letters from a verse start), prose windows,
     each also with its tokens shuffled (the 'order gain' = how much the letter order adds), and 1r.2 with its
     tokens shuffled (dividers kept in place). scores.tsv holds every score; summary.txt the
     metre ranks, margins, top-1 accuracy on the verse controls and where 1r.2 falls.
  4. breaks.tsv: how many of the twelve divider positions fall on a word break in 79-letter windows (from a verse
     start, per metre, and prose); for exact 79-letter verse pairs the same, how often a word starts at the last
     letter (1r.2 has a divider before its 79th sign), and how often a hemistich boundary falls on a divider.

The parsed corpus is cached in --out/corpus.pkl; delete it to rebuild.
"""
import argparse, collections, csv, math, os, pickle, random, re, sys, time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lang import lm
from lang.build_ar_poetry import ERAS, FILES

ASHAAR = ROOT / 'lang' / 'corpora' / '_ashaar'
TSV = Path('C:/Users/dbour/cypher/output/ljs51/red_1r/review/transcription_v5b.tsv')
OUT = Path('C:/Users/dbour/cypher/output/ljs51/red_1r/metre')
METRES = ['basit', 'khafif', 'rajaz', 'ramal', 'sari', 'tawil', 'kamil', 'mutadarik', 'mutaqarib', 'mujtathth',
          'madid', 'mudari', 'muqtadab', 'munsarih', 'nathr', 'hazaj', 'wafir']
LINES = [16, 15, 14, 12, 12, 10]
N = 79
ALPHA = ' ' + lm.ARABIC.replace('ة', '')
IDX = {c: i for i, c in enumerate(ALPHA)}
LETTERS = ALPHA[1:]
DOTLESS = {'ٮ': 'بتثني', 'ں': 'ني'}


def repair(h):
    h = re.sub(r'(^|\s)(?=[\u064b-\u0652])', r'\1ا', h)
    return re.sub(r'([\u064b-\u0650\u0652])(?=[\u064e-\u0650])', r'\1ا', h)


def nrm(s):
    return lm.norm(s, 'arabic').replace('ة', 'ه')


# ---------------------------------------------------------------- corpus

def load_corpus(out):
    cache = out / 'corpus.pkl'
    if cache.exists():
        return pickle.load(open(cache, 'rb'))
    import pyarrow.parquet as pq
    poems = []                     # (metre id, [normalised hemistich, ...]) with an even number of hemistichs
    for f in FILES:
        t = pq.read_table(ASHAAR / f, columns=['poet_era', 'poem_meter', 'poem_verses']).to_pydict()
        for era, m, vs in zip(t['poet_era'], t['poem_meter'], t['poem_verses']):
            if era not in ERAS or not vs or m is None:
                continue
            hs = [nrm(repair(h)) for h in vs]
            hs = hs[:len(hs) // 2 * 2]
            if hs and all(hs):
                poems.append((m, hs))
    prose = []
    for f in ['ar-umari-tarif', 'ar-safadi-alhan', 'ar-safadi-kashf']:
        for line in open(ROOT / 'lang' / 'corpora' / (f + '.txt'), encoding='utf-8'):
            if '%~%' in line or '...' in line or line.startswith('#META'):
                continue
            s = nrm(line)
            if s:
                prose.append(s)
    pickle.dump((poems, prose), open(cache, 'wb'))
    return poems, prose


def nlet(s):
    return len(s) - s.count(' ')


def pct(a, q):
    return float(np.percentile(a, q)) if len(a) else float('nan')


# ---------------------------------------------------------------- 1r.2

def read_tsv(path):
    rows = [r for r in csv.DictReader((l for l in open(path, encoding='utf-8') if not l.startswith('#')), delimiter='\t')]
    toks, forced, lines = [], set(), []
    for j, r in enumerate(rows):
        g = r['gloss'].strip()
        if r['div_before'].strip() == '1' and j > 0:
            forced.add(j)
        if g in DOTLESS:
            toks.append(('cls', g))
        elif g and g != '?' and r['conf'].strip() == 'sure':
            toks.append(('sure', nrm(g)))
        else:
            toks.append(('open', set(nrm(r['not']).replace(' ', ''))))
        lines.append(r['sign'].split('.')[0])
    return toks, forced, lines


def cands_of(toks):
    out = []
    for kind, v in toks:
        if kind == 'sure':
            out.append(np.array([IDX[v]]))
        elif kind == 'cls':
            out.append(np.array([IDX[c] for c in DOTLESS[v]]))
        else:
            out.append(np.array([IDX[c] for c in LETTERS if c not in v]))
    return out


def mask(letters, breaks, toks, nforced, rng):
    """Constraint sets for a real 79-letter text, shaped like 1r.2's tokens."""
    out = []
    for c, (kind, v) in zip(letters, toks):
        if kind == 'sure':
            out.append(np.array([IDX[c]]))
        elif kind == 'cls':
            s = DOTLESS[v]
            out.append(np.array([IDX[x] for x in s]) if c in s else np.array([IDX[c]]))
        else:
            out.append(np.array([IDX[x] for x in LETTERS if x == c or x not in v]))
    br = sorted(breaks)
    forced = set(rng.sample(br, min(nforced, len(br))))
    return out, forced


def window(text, n=N):
    """First n letters of text: (letters, set of j with a word break before letter j, j > 0)."""
    letters, breaks, sp = [], set(), False
    for ch in text:
        if ch == ' ':
            sp = True
            continue
        if sp and letters:
            breaks.add(len(letters))
        sp = False
        letters.append(ch)
        if len(letters) == n:
            return letters, breaks
    return None


# ---------------------------------------------------------------- scoring

def forward(model, cands, forced, beam=4000, cut=30.0):
    """log P(text consistent with cands, word break at every forced j, optional elsewhere), summed exactly over
    fillings and optional breaks, except states pruned by the beam / cut."""
    A, k = model.A, model.order
    M = A ** (k - 2)
    lp = model.lp
    sp = np.array([0])
    idx = np.array([0], dtype=np.int64)          # context of k-1 spaces = index 0 (space is symbol 0)
    val = np.array([0.0])

    def emit(idx, val, C):
        new = ((idx % M) * A)[:, None] + C[None, :]
        v = val[:, None] + lp[idx[:, None] * A + C[None, :]]
        return group(new.ravel(), v.ravel())

    def group(new, v):
        o = np.argsort(new, kind='stable')
        new, v = new[o], v[o]
        st = np.flatnonzero(np.r_[True, new[1:] != new[:-1]])
        return new[st], np.logaddexp.reduceat(v, st)

    for j, C in enumerate(cands):
        if j > 0:
            if j in forced:
                idx, val = emit(idx, val, sp)
            else:
                i2, v2 = emit(idx, val, sp)
                idx, val = group(np.r_[idx, i2], np.r_[val, v2])
        idx, val = emit(idx, val, C)
        keep = val > val.max() - cut
        idx, val = idx[keep], val[keep]
        if len(idx) > beam:
            t = np.argpartition(-val, beam)[:beam]
            idx, val = idx[t], val[t]
    idx, val = emit(idx, val, sp)
    return float(np.logaddexp.reduce(val))


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--tsv', default=str(TSV)); ap.add_argument('--out', default=str(OUT))
    ap.add_argument('--orders', type=int, nargs='+', default=[4, 5])
    ap.add_argument('--n-verse', type=int, default=60); ap.add_argument('--n-prose', type=int, default=200)
    ap.add_argument('--n-shuffle', type=int, default=100); ap.add_argument('--min-verses', type=int, default=2000)
    ap.add_argument('--seed', type=int, default=1)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    rng = random.Random(a.seed)
    poems, prose = load_corpus(out)
    toks, forced, lines = read_tsv(a.tsv)
    assert len(toks) == N, len(toks)
    log = open(out / 'summary.txt', 'w', encoding='utf-8')

    def say(*x):
        s = ' '.join(str(y) for y in x)
        print(s); log.write(s + '\n'); log.flush()

    say(f'1r.2: {len(toks)} signs; sure {sum(k == "sure" for k, _ in toks)}, dotless class '
        f'{sum(k == "cls" for k, _ in toks)}, open {sum(k == "open" for k, _ in toks)}; forced breaks before '
        f'{sorted(forced)}; line lengths {[lines.count(x) for x in dict.fromkeys(lines)]}')

    # -------- stage 1: lengths
    by = collections.defaultdict(list)
    for m, hs in poems:
        by[m].append(hs)
    metres = [m for m in sorted(by) if sum(len(h) // 2 for h in by[m]) >= a.min_verses and METRES[m] != 'nathr']
    say('\n== 1. letters per hemistich / verse (pre-modern eras; metres with >= %d verses)' % a.min_verses)
    hdr = 'metre verses hem_mean hem_sd hem_p5 hem_p50 hem_p95 verse_mean verse_sd verse_p5 verse_p50 verse_p95 words_per_hem'
    rows1 = [hdr.split()]
    for m in metres:
        H = np.array([nlet(h) for hs in by[m] for h in hs])
        V = H.reshape(-1, 2).sum(1)
        W = np.array([len(h.split()) for hs in by[m] for h in hs])
        rows1.append([METRES[m], len(V), f'{H.mean():.1f}', f'{H.std():.1f}', pct(H, 5), pct(H, 50), pct(H, 95),
                      f'{V.mean():.1f}', f'{V.std():.1f}', pct(V, 5), pct(V, 50), pct(V, 95), f'{W.mean():.2f}'])
    write_tsv(out / 'lengths.tsv', rows1); show(say, rows1)

    # -------- stage 2: fit of the counts
    say('\n== 2. P(79 letters) in runs of h consecutive hemistichs starting at a verse start; lines as hemistichs')
    rows2 = [['metre', 'P1h=79', 'P2v=79', 'P2v79+-2', 'pct_of_79_in_2v', 'P3h=79', 'P3h79+-2', 'P6h=79', 'P6h79+-2',
              'lines_exact', 'lines+-1', 'lines_loglik_per_line']]
    for m in metres:
        H1 = collections.Counter(); runs = {1: [], 4: [], 3: [], 6: []}; six = []
        for hs in by[m]:
            L = [nlet(h) for h in hs]
            for x in L:
                H1[x] += 1
            for s in range(0, len(L), 2):
                for h in runs:
                    if s + h <= len(L):
                        runs[h].append(sum(L[s:s + h]))
                if s + 6 <= len(L):
                    six.append(L[s:s + 6])
        tot = sum(H1.values())
        r = {h: np.array(v) for h, v in runs.items()}
        six = np.array(six)
        dev = np.abs(six - np.array(LINES))
        ll = sum(math.log((H1[x] + 0.5) / (tot + 0.5 * 60)) for x in LINES) / 6
        p = lambda h, w=0: float(np.mean(np.abs(r[h] - N) <= w)) if len(r[h]) else float('nan')
        rows2.append([METRES[m], f'{p(1):.4f}', f'{p(4):.4f}', f'{p(4, 2):.4f}', f'{100 * np.mean(r[4] < N):.0f}',
                      f'{p(3):.4f}', f'{p(3, 2):.4f}', f'{p(6):.4f}', f'{p(6, 2):.4f}',
                      f'{np.mean(dev.max(1) == 0):.5f}', f'{np.mean(dev.max(1) <= 1):.5f}', f'{ll:.2f}'])
    write_tsv(out / 'fit_counts.tsv', rows2); show(say, rows2)

    # -------- stage 4 (model-free part): word breaks at the divider positions
    say('\n== 4. word breaks at all %d divider positions, 79-letter windows from a verse start' % len(forced))
    rows4 = [['source', 'windows', 'mean_dividers_on_breaks', 'P>=9', 'P>=10', 'P>=11', 'P_all12',
              'mean_breaks_in_window', 'exact79_pairs', 'exact79_mean_dividers_on_breaks', 'exact79_break_before_78',
              'hem_bounds_at_divider']]
    hits = lambda b: len(forced & b)
    frac = lambda ws, k: f'{np.mean([hits(b) >= k for _, b in ws]):.4f}'
    for m in metres:
        wins, ex, exd, e78, hb = [], 0, [], 0, collections.Counter()
        for hs in by[m]:
            for s in range(0, len(hs) - 1, 2):
                text = ' '.join(hs[s:s + 8])
                w = window(text)
                if w:
                    wins.append(w)
                if s + 4 <= len(hs) and sum(nlet(h) for h in hs[s:s + 4]) == N:
                    ex += 1
                    w4 = window(' '.join(hs[s:s + 4]))
                    exd.append(hits(w4[1]))
                    e78 += 78 in w4[1]
                    cum = 0
                    for h in hs[s:s + 3]:
                        cum += nlet(h)
                        hb[cum in forced] += 1
        rows4.append([METRES[m], len(wins), f'{np.mean([hits(b) for _, b in wins]):.2f}', frac(wins, 9),
                      frac(wins, 10), frac(wins, 11), frac(wins, 12), f'{np.mean([len(b) for _, b in wins]):.1f}', ex,
                      f'{np.mean(exd):.2f}' if exd else '', e78, f'{hb[True] / max(1, sum(hb.values())):.3f}'])
    pw = [window(' '.join(prose[i:i + 6])) for i in range(0, len(prose) - 6, 3)]
    pw = [w for w in pw if w]
    rows4.append(['prose', len(pw), f'{np.mean([hits(b) for _, b in pw]):.2f}', frac(pw, 9), frac(pw, 10),
                  frac(pw, 11), frac(pw, 12), f'{np.mean([len(b) for _, b in pw]):.1f}', '', '', '', ''])
    write_tsv(out / 'breaks.tsv', rows4); show(say, rows4)

    # -------- stage 3: letter models
    say('\n== 3. letter models per metre, equal training size; exact forward scoring')
    train, held = {}, {}
    for m in metres:
        ps = by[m][:]
        rng.shuffle(ps)
        cut = max(1, len(ps) // 10)
        held[m], train[m] = ps[:cut], ps[cut:]
    texts = {m: ' '.join(' '.join(hs) for hs in train[m]) for m in metres}
    pr = prose[:]
    blocks = [pr[i:i + 20] for i in range(0, len(pr), 20)]
    rng.shuffle(blocks)
    pcut = len(blocks) // 7
    prose_held = [' '.join(b) for b in blocks[:pcut]]
    prose_train = ' '.join(' '.join(b) for b in blocks[pcut:])
    cap = min([nlet(t) for t in texts.values()] + [nlet(prose_train)])
    say(f'training letters per model: {cap:,} (smallest of: ' +
        ', '.join(f'{METRES[m]} {nlet(texts[m]):,}' for m in metres) + f', prose {nlet(prose_train):,})')

    def trunc(t, n):
        c = 0
        for i, ch in enumerate(t):
            if ch != ' ':
                c += 1
                if c == n:
                    return t[:i + 1]
        return t

    pooled = []
    share = cap // len(metres)
    for m in metres:
        pooled.append(trunc(texts[m], share))
    models = [(METRES[m], trunc(texts[m], cap)) for m in metres] + [('VERSE', ' '.join(pooled)),
                                                                    ('PROSE', trunc(prose_train, cap))]

    # samples: (kind, label, cands, forced)
    nforced = len(forced)
    samples = [('1r2', '1r2', cands_of(toks), forced)]
    for m in metres:
        got = 0
        hp = held[m][:]
        rng.shuffle(hp)
        for hs in hp:
            s = 2 * rng.randrange(len(hs) // 2)
            w = window(' '.join(hs[s:s + 12]))
            if not w:
                continue
            c, f = mask(w[0], w[1], toks, nforced, rng)
            samples.append(('verse', METRES[m], c, f))
            samples.append(('verse_shuf', METRES[m], rng.sample(c, len(c)), f))
            got += 1
            if got == a.n_verse:
                break
    ph = prose_held[:]
    rng.shuffle(ph)
    for t in ph[:a.n_prose]:
        w = window(t[rng.randrange(max(1, len(t) // 3)):].split(' ', 1)[-1])
        if w:
            c, f = mask(w[0], w[1], toks, nforced, rng)
            samples.append(('prose', 'prose', c, f))
            samples.append(('prose_shuf', 'prose', rng.sample(c, len(c)), f))
    base = cands_of(toks)
    for _ in range(a.n_shuffle):
        p = base[:]
        rng.shuffle(p)
        samples.append(('shuffle', 'shuffle', p, forced))
    say(f'samples: {collections.Counter(s[0] for s in samples)}')

    names = [n for n, _ in models]
    for order in a.orders:
        S = np.zeros((len(samples), len(models)))
        for mi, (name, text) in enumerate(models):
            t0 = time.time()
            model = lm.DenseLM.build(text, order, ALPHA)
            for si, (_, _, c, f) in enumerate(samples):
                S[si, mi] = forward(model, c, f)
            del model
            print(f'  order {order} {name}: {time.time() - t0:.0f}s', flush=True)
        np.save(out / f'scores_o{order}.npy', S)
        with open(out / f'scores_o{order}.tsv', 'w', encoding='utf-8') as fh:
            fh.write('kind\tlabel\t' + '\t'.join(names) + '\n')
            for (k, l, _, _), row in zip(samples, S):
                fh.write(f'{k}\t{l}\t' + '\t'.join(f'{x:.2f}' for x in row) + '\n')
        report(say, order, samples, S, names, len(metres))
    log.close()


def report(say, order, samples, S, names, nm):
    say(f'\n-- order {order}')
    kinds = np.array([s[0] for s in samples]); labels = np.array([s[1] for s in samples])
    Mt = S[:, :nm]
    rel = Mt - Mt.mean(1, keepdims=True)                      # score relative to the mean over metres
    srt = np.sort(Mt, 1)
    margin = srt[:, -1] - srt[:, -2]
    top = np.array(names)[Mt.argmax(1)]
    llr = S[:, nm] - S[:, nm + 1]                             # pooled verse vs prose
    i0 = 0
    say('1r.2 log P under each model (relative to the mean over metres in brackets):')
    order_m = np.argsort(-Mt[i0])
    say('  ' + ', '.join(f'{names[j]} {Mt[i0, j]:.1f} ({rel[i0, j]:+.1f})' for j in order_m))
    say(f'  VERSE {S[i0, nm]:.1f}  PROSE {S[i0, nm + 1]:.1f}  verse-prose LLR {llr[i0]:+.2f}')
    say(f'  best metre {top[i0]}, margin over second {margin[i0]:.2f} nats')
    v = kinds == 'verse'
    acc = np.mean(top[v] == labels[v])
    say(f'verse controls: top-1 metre accuracy {acc:.3f} (chance {1 / nm:.3f}); per metre: ' +
        ', '.join(f'{n} {np.mean(top[v & (labels == n)] == n):.2f}' for n in names[:nm]))
    for k in ['verse', 'prose', 'shuffle']:
        sel = kinds == k
        if sel.any():
            say(f'  {k:8s} n={sel.sum():4d}  margin best-second median {np.median(margin[sel]):.2f} '
                f'(p90 {np.percentile(margin[sel], 90):.2f}); 1r.2 margin percentile {100 * np.mean(margin[sel] < margin[i0]):.0f}; '
                f'LLR median {np.median(llr[sel]):+.2f} [p10 {np.percentile(llr[sel], 10):+.2f}, p90 {np.percentile(llr[sel], 90):+.2f}]; '
                f'1r.2 LLR pct {100 * np.mean(llr[sel] < llr[i0]):.0f}; '
                f'best-metre logP median {np.median(srt[sel, -1]):.1f}; 1r.2 pct {100 * np.mean(srt[sel, -1] < srt[i0, -1]):.0f}')
    best = srt[:, -1]
    for k in ['verse', 'prose']:
        d = best[kinds == k] - best[kinds == k + '_shuf']
        say(f'  order gain (best-metre logP of the text minus that of the same tokens shuffled): {k} median {np.median(d):+.1f} '
            f'[p10 {np.percentile(d, 10):+.1f}, p90 {np.percentile(d, 90):+.1f}]')
    say(f'  order gain for 1r.2 (minus the median of its shuffles): {best[i0] - np.median(best[kinds == "shuffle"]):+.1f}; '
        f'VERSE-model gain {S[i0, nm] - np.median(S[kinds == "shuffle", nm]):+.1f}, '
        f'PROSE-model gain {S[i0, nm + 1] - np.median(S[kinds == "shuffle", nm + 1]):+.1f}')
    vv, pp = llr[kinds == 'verse'], llr[kinds == 'prose']
    if len(vv) and len(pp):
        auc = np.mean(vv[:, None] > pp[None, :])
        say(f'verse-vs-prose LLR separates masked verse from masked prose with AUC {auc:.3f}')
    sh = kinds == 'shuffle'
    if sh.any():
        say(f'top metre on shuffled 1r.2: ' + ', '.join(f'{n} {c}' for n, c in collections.Counter(top[sh]).most_common(6)))
        say(f'top metre on prose windows: ' + ', '.join(f'{n} {c}' for n, c in collections.Counter(top[kinds == "prose"]).most_common(6)))
    # how often each metre wins on the controls, and 1r.2's z-score per metre against verse controls of that metre
    say('1r.2 relative score per metre vs the same metre\'s relative score on prose windows (z):')
    p = kinds == 'prose'
    say('  ' + ', '.join(f'{names[j]} {(rel[i0, j] - rel[p, j].mean()) / rel[p, j].std():+.1f}' for j in range(nm)))


def write_tsv(path, rows):
    with open(path, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write('\t'.join(str(x) for x in r) + '\n')


def show(say, rows):
    w = [max(len(str(r[i])) for r in rows) for i in range(len(rows[0]))]
    for r in rows:
        say('  '.join(str(x).rjust(w[i]) for i, x in enumerate(r)))


if __name__ == '__main__':
    main()
