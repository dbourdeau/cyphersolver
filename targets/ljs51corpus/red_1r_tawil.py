"""Metre-constrained word search for a verse of 1r.2 (f. 1r): tawil, from a vocalised lexicon.

python targets/ljs51corpus/red_1r_tawil.py <slots.json> [--cap 80] [--top 40]

slots.json: {"segments": [[slot, ...], ...], "rhyme": "..."}; a slot is the string of letters the sign may be (from
its red gloss and its sign group), "" for any letter. Each segment is the run between two word dividers and is
filled by one word, or by two when it is listed as {"slots": [...], "split": k} (a line end falls after slot k).

Words come from the vocalised verse corpus (lang/corpora/ar-classical-poetry.txt): every well-vocalised token, keyed by
its bare skeleton (alif forms to ا, ى to ي, ة to ه, hamza seats to their letter, lone hamza dropped), with its count.
A candidate verse is scanned (short/long syllables from the vowel signs: shadda doubles, tanwin closes, long vowels
lengthen, the article and other wasl alifs elide, sun letters assimilate) and kept only if it is tawil:
faʿulun mafaʿilun faʿulun mafaʿilun twice, with the usual variants (faʿulu, mafaʿilun, kharm of the first foot),
the last syllable of each hemistich free. Results are ranked by the sum of log counts.
"""
import argparse, collections, itertools, json, math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AR = 'ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
HARAKAT = 'ًٌٍَُِّْٰ'
SUN = 'تثدذرزسشصضطظلن'


def skeleton(w):
    w = re.sub('[' + HARAKAT + 'ـ]', '', w)
    w = w.translate(str.maketrans({'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ٱ': 'ا', 'ى': 'ي', 'ة': 'ه', 'ؤ': 'و', 'ئ': 'ي', 'ء': ''}))
    return w


def phonemes(w, first=False):
    """vocalised word -> list of 'C' / 'V' / 'VV' units, as heard inside a line (wasl alifs dropped)"""
    out = []
    i = 0
    w = w.replace('ـ', '')
    # article: ال + sun letter (shadda on it) drops the lam; wasl alif silent unless the word starts the line
    if w.startswith('ال') or w.startswith('ٱل'):
        rest = w[2:]
        body = re.sub('^[' + HARAKAT + ']*', '', rest)
        nxt = body[:1]
        if first:
            out += ['C', 'V']            # 'a-
        if nxt in SUN and len(body) > 1 and 'ّ' in body[1:3]:
            pass                          # lam assimilated; the doubled letter follows
        else:
            out += ['C']                 # l closes the previous syllable
        w = rest.lstrip(HARAKAT)
    chars = list(w)
    n = len(chars)
    while i < n:
        ch = chars[i]
        if ch in HARAKAT:
            i += 1; continue
        marks = ''
        j = i + 1
        while j < n and chars[j] in HARAKAT:
            marks += chars[j]; j += 1
        nxt = chars[j] if j < n else ''
        if ch in 'اٱ' and not marks:
            # bare alif: a long vowel after a consonant+fatha, else a wasl alif (silent inside the line)
            if out and out[-1] == 'V':
                out[-1] = 'VV'
            elif not out and first:
                out += ['C', 'V']
            i = j; continue
        if ch == 'ى' and not marks:
            if out and out[-1] == 'V':
                out[-1] = 'VV'
            i = j; continue
        if ch in 'وي' and not marks and out and out[-1] == 'V' and (nxt == '' or nxt not in HARAKAT):
            # a bare waw/ya after a short vowel: long vowel (or diphthong, also long)
            out[-1] = 'VV'; i = j; continue
        if ch == 'آ':
            out += ['C', 'VV']; i = j; continue
        if 'ّ' in marks:
            out += ['C']                  # the first half closes the previous syllable
        out.append('C')
        if not marks.replace('ّ', '') and nxt in ('ا', 'ى', 'و', 'ي') and nxt != '':
            k = j + 1
            if k >= n or chars[k] not in HARAKAT:      # the vowel letter is itself bare: a long vowel
                out.append('VV'); i = j + 1; continue
        if 'ً' in marks or 'ٌ' in marks or 'ٍ' in marks:
            out += ['V', 'C']
        elif 'َ' in marks or 'ُ' in marks or 'ِ' in marks:
            out.append('V')
        elif 'ٰ' in marks:
            out.append('VV')
        i = j
    return out


def weights(ph):
    """units -> string of S/L: C+V short, C+VV long, a consonant with no vowel closes the syllable before it"""
    w = []
    i, n = 0, len(ph)
    while i < n:
        if ph[i] == 'C' and i + 1 < n and ph[i + 1] in ('V', 'VV'):
            w.append('L' if ph[i + 1] == 'VV' else 'S'); i += 2
        elif ph[i] == 'C':
            if w:
                w[-1] = 'L'
            i += 1
        else:
            i += 1
    return ''.join(w)


def tawil_set():
    f1 = ['SLL', 'SLS', 'LL', 'LS']      # with kharm
    f2 = ['SLLL', 'SLSL']
    f3 = ['SLL', 'SLS']
    f4 = ['SLSL', 'SLSS', 'SLLL']        # last syllable free
    hem = {a + b + c + d for a in f1 for b in f2 for c in f3 for d in f4}
    return hem


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('slots'); ap.add_argument('--cap', type=int, default=80)
    ap.add_argument('--top', type=int, default=40); ap.add_argument('--hem', default='both'); ap.add_argument('--list', action='store_true'); ap.add_argument('--minn', type=int, default=2); ap.add_argument('--grep', default='')
    a = ap.parse_args()
    spec = json.loads(Path(a.slots).read_text(encoding='utf-8'))
    segs = []
    for s in spec['segments']:
        if isinstance(s, dict):
            segs.append(s['slots'][:s['split']]); segs.append(s['slots'][s['split']:])
        else:
            segs.append(s)
    pats = [re.compile('^' + ''.join('[' + (x or AR) + ']' for x in seg) + '$') for seg in segs]
    import pickle
    cache = ROOT / 'lang/cache/ar_poetry_vocalised_lexicon.pkl'
    if cache.exists():
        lex = pickle.loads(cache.read_bytes())
    else:
        lex = collections.defaultdict(collections.Counter)
        tok = re.compile('[' + AR + 'أإآٱىةؤئء' + HARAKAT + ']+')
        for line in (ROOT / 'lang/corpora/ar-classical-poetry.txt').open(encoding='utf-8'):
            for w in tok.findall(line):
                sk = skeleton(w)
                if 1 <= len(sk) <= 9:
                    nv = sum(c in HARAKAT for c in w)
                    if nv >= max(1, len(sk) - 3):
                        lex[sk][w] += 1
        lex = {k: collections.Counter(dict(v.most_common(8))) for k, v in lex.items()}
        cache.parent.mkdir(exist_ok=True); cache.write_bytes(pickle.dumps(lex))
    cands = []
    for seg, p in zip(segs, pats):
        c = []
        for sk, forms in lex.items():
            if len(sk) == len(seg) and p.match(sk):
                for w, n in forms.most_common(6):
                    if n >= a.minn:
                        c.append((n, w))
        # a segment that opens with the article (ال, بال): the bare word from the lexicon, the article put on it
        for pre, voc in ((['ا', 'ل'], ''), (['ب', 'ا', 'ل'], 'بِ ')):
            if seg[:len(pre)] == pre:
                base = re.compile('^' + ''.join('[' + (x or AR) + ']' for x in seg[len(pre):]) + '$')
                for sk, forms in lex.items():
                    if len(sk) == len(seg) - len(pre) and base.match(sk) and not sk.startswith('ال'):
                        for w, n in forms.most_common(4):
                            if n < a.minn or 'ً' in w or 'ٌ' in w or 'ٍ' in w:
                                continue                  # no tanwin on a definite noun
                            b = w
                            if skeleton(b)[0] in SUN and 'ّ' not in b[1:3]:
                                b = b[0] + 'ّ' + b[1:]
                            c.append((n, voc + 'ال' + b))
        c.sort(reverse=True)
        cands.append(c[:a.cap])
        print(len(seg), 'slots:', len(c), 'forms;', ' | '.join(w for _, w in c[:(60 if a.list else 12)]), flush=True)
    if a.list:
        return
    hem = tawil_set()
    full = {x + y for x in hem for y in hem} if a.hem == 'both' else hem
    prefixes = {s[:k] for s in full for k in range(len(s) + 1)}
    res = []
    def rec(i, ph, score, words):
        if i == len(cands):
            w = weights(ph + ['C', 'C'])        # close the last syllable (pausal end)
            wl = weights(ph)
            for cand in (wl, w):
                if cand in full:
                    res.append((score, ' '.join(words), cand)); return
            return
        for n, wd in cands[i]:
            p2 = ph
            for part in wd.split():
                p2 = p2 + phonemes(part, first=(i == 0 and part == wd.split()[0]))
            w = weights(p2)
            if w[:-1] not in prefixes and w not in prefixes:
                continue
            rec(i + 1, p2, score + math.log(n), words + [wd])
    rec(0, [], 0.0, [])
    res.sort(reverse=True)
    if a.grep:
        res = [r for r in res if re.search(a.grep, skeleton(r[1]))]
    print(len(res), 'metrical fillings')
    for sc, t, w in res[:a.top]:
        print(f'{sc:6.1f}  {t}   {w}')


if __name__ == '__main__':
    main()
