"""Segment the open rows of T-S NS J479 into Judaeo-Arabic words (19-20 Dec 2026).

Each open row is given sign by sign as a set of letter alternatives (the variant values in tr_hard_rows.md and
tr_turned_rows.md). Every combination is segmented by dynamic programming into words of a Hebrew-letter lexicon built
from the lang/ sources of the `ja-middle-arabic` model (the Nights, al-Tifashi, Mamluk verse, read through the usual
Arabic-to-Hebrew letter mapping), plus the words already read on this sheet. A word scores log10 of its relative
frequency; a run of letters outside the lexicon costs UNK per letter. The best segmentations per row are printed with
their character-model score (ja-middle-arabic, mean log-prob per letter).

Control: the rows that read (S1L01, S1L02, S1L04, S2L02, the Burda lines) are run through the same search with their
gaps removed; the search must give back the reading. Gibberish of the same length is the null.

The null column: share of 200 random shuffles of the same letters that segment at least as well (best combination
only; the open rows pick the best of several variant strings, so their null is optimistic for them).

Usage: python targets/tsnsj479/segment_open.py [--top N] [--he <hebrew word-count file>]
"""
import itertools, math, os, re, sys, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.stdout.reconfigure(encoding='utf-8')
from lang import lm, corpora

FINAL = str.maketrans('ךםןףץ', 'כמנפצ')
UNK = -9.0          # per letter outside the lexicon
MAXW = 12


def lexicon():
    cnt = collections.Counter()
    for sid in ['ar-alf-layla', 'ar-tifashi-nuzha', 'ar-safi-hilli-diwan', 'ar-ibn-nubata-diwan', 'ar-safadi-alhan']:
        txt = open(corpora.fetch(sid), encoding='utf-8').read()
        for w in lm.norm(txt, 'ja').split():
            if 1 <= len(w) <= MAXW:
                cnt[w] += 1
                if w.endswith('א') and len(w) > 2:   # alif maqsura is written י in Geniza spelling
                    cnt[w[:-1] + 'י'] += 0.3
    # words already read on this sheet (the scribe's own spelling), so the control is fair to his orthography
    for w in ('בתאע גואה גוה כסהא רחמה זבי יבכ ויבכ חמאמתי כל הדה כדב אלקער קער אלכס ידכל אלפקיר אסחאק אליהודי '
              'אנא כסתבאן יא כי כלי מן אלהגר גרי דלך פי אכר גמאדי אלתאמי סנת').split():
        cnt[w] += 50
    tot = sum(cnt.values())
    return {w: math.log10(c / tot) for w, c in cnt.items() if c >= 2 or len(w) <= 3}


def he_lexicon(path):
    """Hebrew control lexicon: word counts from the Westminster Leningrad Codex (openscriptures/morphhb, 20 books),
    one word per line with its count (prefixes not split)."""
    cnt = {}
    for l in open(path, encoding='utf-8'):
        w, n = l.rstrip('\n').split('\t'); cnt[w] = int(n)
    tot = sum(cnt.values())
    return {w: math.log10(c / tot) for w, c in cnt.items()}


def null_pct(s, lex, n=200, seed=479):
    """Share of n random shuffles of the same letters that segment at least as well as s."""
    import random
    r = random.Random(seed); sc = segment(s, lex)[0]
    return sum(segment(''.join(r.sample(s, len(s))), lex)[0] >= sc for _ in range(n)) / n


def segment(s, lex):
    n = len(s); best = [(-1e9, None)] * (n + 1); best[0] = (0.0, None)
    for i in range(n):
        if best[i][0] < -1e8:
            continue
        for j in range(i + 1, min(n, i + MAXW) + 1):
            w = s[i:j]
            sc = lex.get(w)
            if sc is None:
                sc = UNK * len(w)
            v = best[i][0] + sc
            if v > best[j][0]:
                best[j] = (v, i)
    out, j = [], n
    while j > 0:
        i = best[j][1]; w = s[i:j]
        out.append(w if w in lex else '{' + w + '}'); j = i
    return best[n][0], ' '.join(reversed(out))


def expand(spec):
    """spec: space-separated slots; a slot is letters joined by '/', '0' = empty."""
    slots = [[('' if a == '0' else a) for a in sl.split('/')] for sl in spec.split()]
    for combo in itertools.product(*slots):
        yield ''.join(combo)


# Sign-by-sign alternatives, scribe's order (gaps ignored; the search places the word breaks).
OPEN = {
    'S1L07 (turned)':        'י/ת/ב/ש/0 ל/נ/צ ק ר ש/ס כ/ג ד/ו ה ד ה א ל פ ר א',
    'S1L08':                 'ט פ ק ר/ג ב/ש/ת ת מ ה/ח/0 ל/מ ח ל כ ל כ א',
    'S1L08 after the hole':  'א כ',
    'S2L10':                 'א ל י ל י כ ה/צ ר/ל ח מ ה כ ב/ס ס ר/ח מ ה',
    'S2L13':                 'ז ת/צ ט/נ/ת ז/כ ו א',
    'S2L13 reversed':        'א ו ז/כ ט/נ/ת ת/צ ז',
    'S2U01 (turned)':        'י/0 ת/ש/ב מ י ב ע ר',
    'S2U01 reversed':        'ר ע ב י מ ת/ש/ב י/0',
    'S1L05 word 1 + next':   'ע כ/ככ/ג/ס/חח/זכ/גג א ל כ ס',
    'S1L06 word 1 + next':   'צ/ח ר/פ ח/ק/צ א ל ח מ ד',
    'S1L13 tail':            'ד/ר/0 ר ס א ב/ת/ש ו',
    'S2L17 last word':       'י ל י ת/צ ב/י א ר ב/י',
    'S2L19 group 3':         'מ/ח/ר פ/ג',
}
CONTROL = {
    'S1L01': 'חמאמתיכלהדהכדב',
    'S1L02': 'אלקערבתאערחמהיבכגואה',
    'S1L04': 'למגואהזביויבכגוהכסהא',
    'S1L05 tail': 'אלכסבתאערחמהידכל',
    'S2L02': 'גרידלךפיאכרגמאדיאלתאמי',
    'S2L09': 'אמןתדכרגיראןבדיסלם',
    'S2L06': 'אםהבתאלריחמןתלקאכאטמה',
}


def main():
    top = int(sys.argv[sys.argv.index('--top') + 1]) if '--top' in sys.argv else 6
    lex = lexicon(); m = lm.load('ja-middle-arabic')
    if '--he' in sys.argv:          # Hebrew hypothesis: same search with a Hebrew lexicon
        lex = he_lexicon(sys.argv[sys.argv.index('--he') + 1])
    print(f'lexicon {len(lex)} words; UNK {UNK}/letter\n')
    print('== controls (rows that read, gaps removed)')
    import random; random.seed(479)
    for k, s in CONTROL.items():
        s = s.translate(FINAL); sc, seg = segment(s, lex)
        g = ''.join(random.sample(s, len(s))); gsc, gseg = segment(g, lex)
        print(f'{k:12s} {sc/len(s):6.2f}/l  {seg}  null {null_pct(s, lex):.2f}\n{"  shuffled":12s} {gsc/len(g):6.2f}/l  {gseg}')
    print('\n== open rows')
    for k, spec in OPEN.items():
        res = {}
        for s in expand(spec):
            if s in res:
                continue
            sc, seg = segment(s, lex)
            res[s] = (sc / max(1, len(s)), seg, m.per_char(s))
        print(f'-- {k}: {len(res)} letter strings')
        for r, (s, (sc, seg, cm)) in enumerate(sorted(res.items(), key=lambda kv: -kv[1][0])[:top]):
            pct = f'  null {null_pct(s, lex):.2f}' if r == 0 and len(s) > 3 else ''
            print(f'   {sc:6.2f}/l  {seg}{pct}')


if __name__ == '__main__':
    main()
