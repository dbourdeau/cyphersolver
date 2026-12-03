"""Metre-aware slot search for 1r.2 verse 2: vowelled corpus forms per word slot, kept only if the line scans as tawil."""
import re, sys, json, math, collections, pickle, os
CORPUS = 'lang/corpora/ar-classical-poetry.txt'
CACHE = 'lex.pkl'
MARKS = set('\u064b\u064c\u064d\u064e\u064f\u0650\u0651\u0652\u0670')
VOW = set('\u064e\u064f\u0650'); TAN = set('\u064b\u064c\u064d'); SHA = '\u0651'; SUK = '\u0652'
TR = str.maketrans('أإآٱىةؤئ', 'ااااي' + 'ه' + 'وي')
LET = re.compile('[\u0621-\u064a]')


def bare(w):
    return ''.join(c for c in w if c not in MARKS and c != '\u0640').translate(TR).replace('ء', '')


def scan(w):
    """-> (weights string of S/L, wasl_start, end type S|V|C) or None"""
    units = []
    for c in w:
        if c in MARKS:
            if units:
                units[-1][1].append(c)
            else:
                units.append(['ء', [c]])
        elif LET.match(c):
            units.append([c, []])
        else:
            return None
    if not units:
        return None
    syl = []      # list of [weight, endtype]
    wasl = False
    i = 0
    n = len(units)
    if units[0][0] in 'اٱ' and n > 1:
        wasl = True
        i = 1
    lead = wasl
    while i < n:
        c, m = units[i]
        ms = set(m)
        nxt = units[i + 1] if i + 1 < n else None
        if c in 'اى' and not (ms & TAN):
            if ms & VOW:          # internal wasl alif with a vowel written
                lead = True
                i += 1; continue
            if syl:
                syl[-1] = ['L', 'V']
            i += 1; continue
        if c == 'آ':
            syl.append(['L', 'V']); i += 1; continue
        if SHA in ms:
            if syl:
                syl[-1] = ['L', 'C']
            elif lead:
                pass
        v = ms & VOW; t = ms & TAN
        if t:
            syl.append(['L', 'C']); lead = False
        elif v:
            syl.append(['S', 'S']); lead = False
        elif SUK in ms:
            if syl:
                syl[-1] = ['L', 'C']
            elif not lead:
                return None
        else:
            # unmarked: long vowel carrier before it?  or coda, or onset of an unwritten vowel before ا و ي
            if nxt and nxt[0] in 'اى' and not nxt[1]:
                syl.append(['L', 'V']); lead = False; i += 2; continue
            if nxt and nxt[0] in 'وي' and not nxt[1] and c not in 'وي':
                syl.append(['L', 'V']); lead = False; i += 2; continue
            if c in 'وي' and syl and syl[-1][1] == 'S':
                syl[-1] = ['L', 'V']
            elif syl:
                syl[-1] = ['L', 'C']
            elif lead:
                pass
            else:
                return None
        i += 1
    if not syl:
        return None
    return ''.join(s[0] for s in syl), wasl, syl[-1][1]


def lexicon():
    if os.path.exists(CACHE):
        return pickle.load(open(CACHE, 'rb'))
    cnt = collections.Counter()
    for l in open(CORPUS, encoding='utf8'):
        for w in l.split():
            cnt[w] += 1
    lex = collections.defaultdict(dict)
    for w, c in cnt.items():
        nm = sum(ch in MARKS for ch in w)
        b = bare(w)
        if not b or nm == 0 and len(b) > 2:
            continue
        s = scan(w)
        if s is None:
            continue
        d = lex[b]
        if s not in d or d[s][0] < c:
            d[s] = (c + (d[s][0] if s in d else 0), w)
        else:
            d[s] = (d[s][0] + c, d[s][1])
    lex = dict(lex)
    pickle.dump(lex, open(CACHE, 'wb'))
    return lex


TAWIL = 'SL.SLLL' + 'SL.SLSL' + 'SL.SLLL' + 'SL.SLS.'
TAWIL2 = 'SL.SL.L' + 'SL.SLSL' + 'SL.SL.L' + 'SL.SLS.'


def fits(seq, pat, final):
    if len(seq) > len(pat) or final and len(seq) != len(pat):
        return False
    return all(p == '.' or p == s for s, p in zip(seq, pat))


def search(slots, lex, pat=TAWIL, K=40, tie=None, top=25, cap=400):
    cands = []
    for rx in slots:
        r = re.compile(rx)
        c = []
        for b, d in lex.items():
            if r.fullmatch(b):
                for (wts, wasl, end), (n, w) in d.items():
                    c.append((math.log(n + 1), b, w, wts, wasl, end))
        c.sort(reverse=True)
        cands.append(c[:cap])
    print('  candidates per slot:', [len(c) for c in cands])
    beam = {('', 'C', None): [(0.0, [])]}
    for si, c in enumerate(cands):
        new = collections.defaultdict(list)
        last = si == len(cands) - 1
        for (seq, end, tv), items in beam.items():
            for sc, b, w, wts, wasl, e2 in c:
                s = seq
                if wasl:
                    if not s:
                        s2 = 'L' + wts if True else wts
                    elif end == 'S':
                        s2 = s[:-1] + 'L' + wts
                    elif end == 'V':
                        s2 = s + wts
                    else:
                        s2 = s[:-1] + 'SL' + wts
                else:
                    s2 = s + wts
                # all but the last syllable are fixed
                if not fits(s2[:-1], pat, False) or len(s2) > len(pat):
                    continue
                if last and not fits(s2, pat, True):
                    continue
                tv2 = tv
                if tie and si == tie[0]:
                    tv2 = b[tie[1]]
                if tie and si == tie[2] and b[tie[3]] != tv:
                    continue
                for sc0, ws in items:
                    new[(s2, e2, tv2)].append((sc0 + sc, ws + [w]))
        beam = {k: sorted(v, key=lambda t: -t[0])[:K] for k, v in new.items()}
        if not beam:
            print('  dead at slot', si + 1, slots[si]); return []
    res = sorted((x for v in beam.values() for x in v), key=lambda t: -t[0])
    for sc, ws in res[:top]:
        print('  %.1f  %s' % (sc, ' '.join(ws)))
    print('  total kept', len(res))
    return res


if __name__ == '__main__':
    lex = lexicon()
    print('lexicon', len(lex))
    for t in ['بِبابِ', 'أَميرِ', 'المُؤمِنينَ', 'غَضَنفَرٌ', 'اِبنَةَ', 'ثائِرِ', 'البَراري', 'يا', 'اِبنَ']:
        print(t, bare(t), scan(t))
    cfg = json.load(open(sys.argv[1], encoding='utf8'))
    for name, c in cfg.items():
        print(name, c['slots'])
        for pat in (TAWIL, TAWIL2):
            search(c['slots'], lex, pat=pat, tie=c.get('tie'), K=c.get('K', 40))
