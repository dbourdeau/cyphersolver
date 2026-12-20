# Scoring for the Kurrent reader exam (prague1611 decipherer's hand). kurrent_exam, Claude Opus 5.5, 18 Dec 2026.
# Frozen with EXAM_PLAN.md. Ground truth notation: letters in parentheses are an editor's expansion of an abbreviation;
# a reader is right with or without them. A token starting with '?' is uncertain on the image and is not scored.
import re, unicodedata

def strip_marks(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')

def fold_word(w):
    """PREREG.md folding: lower case; umlauts to base; v->u; j,y->i; ß, long s -> s; doubled letters single;
    hyphens and abbreviation marks dropped; dz/ds -> das."""
    w = w.lower().replace('ß', 's').replace('ſ', 's')
    w = strip_marks(w)
    w = re.sub(r'[^a-z]', '', w)
    w = w.replace('v', 'u').replace('j', 'i').replace('y', 'i')
    w = re.sub(r'(.)\1+', r'\1', w)
    if w in ('dz', 'ds'):
        w = 'das'
    return w

def fold_chars(s):
    """For CER: lower case, marks dropped, ß/ſ->s, v->u, j/y->i, punctuation dropped, spaces collapsed."""
    s = s.lower().replace('ß', 's').replace('ſ', 's')
    s = strip_marks(s)
    s = re.sub(r'[^a-z ]', ' ', s)
    s = s.replace('v', 'u').replace('j', 'i').replace('y', 'i')
    return re.sub(r'\s+', ' ', s).strip()

def lev(a, b):
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]

def gt_variants(text):
    """Two readings of the ground truth: expansions kept, expansions dropped. '?' tokens removed."""
    toks = [t for t in text.split() if not t.startswith('?')]
    t = ' '.join(toks)
    return re.sub(r'[()]', '', t), re.sub(r'\([^)]*\)', '', t)

def gt_words(text):
    """List of (forms, display) for scored words; forms = folded variants accepted."""
    out = []
    for tok in text.split():
        if tok.startswith('?'):
            out.append((None, tok))
            continue
        a = fold_word(re.sub(r'[()]', '', tok)); b = fold_word(re.sub(r'\([^)]*\)', '', tok))
        if a:
            out.append(({a, b}, tok))
    return out

def cer(gt, hyp):
    """Character error rate of one line: min over the two ground-truth variants; returns (edits, length)."""
    h = fold_chars(hyp)
    best = None
    for v in gt_variants(gt):
        g = fold_chars(v)
        e = lev(g, h)
        if best is None or e / max(1, len(g)) < best[0] / max(1, best[1]):
            best = (e, len(g))
    return best

def align_words(gt_list, hyp_words):
    """Word alignment by dynamic programming. Substitution cost = normalised edit distance of folded forms
    (0 if any accepted form matches); insertion/deletion cost 1. Returns for each gt word the hyp word or None."""
    G = gt_list; H = [fold_word(w) for w in hyp_words]
    n, m = len(G), len(H)
    def sub(i, j):
        forms = G[i][0]
        if forms is None:
            return 0.5
        return min(lev(f, H[j]) / max(len(f), len(H[j]), 1) for f in forms)
    D = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): D[i][0] = i
    for j in range(1, m + 1): D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i - 1][j] + 1, D[i][j - 1] + 1, D[i - 1][j - 1] + sub(i - 1, j - 1))
    res = [None] * n; i, j = n, m
    while i > 0 and j > 0:
        if abs(D[i][j] - (D[i - 1][j - 1] + sub(i - 1, j - 1))) < 1e-9:
            res[i - 1] = j - 1; i -= 1; j -= 1
        elif abs(D[i][j] - (D[i - 1][j] + 1)) < 1e-9:
            i -= 1
        else:
            j -= 1
    return res

def score_line(gt, hyp):
    """Returns dict: cer edits, cer length, list of (gt display, folded forms, hyp word or '', right?)."""
    G = gt_words(gt)
    hw = [w for w in re.split(r'\s+', hyp.strip()) if fold_word(w)]
    al = align_words(G, hw)
    # reader words aligned to an uncertain ('?') ground-truth word are left out of the CER as well
    skip = {j for (forms, _), j in zip(G, al) if forms is None and j is not None}
    e, L = cer(gt, ' '.join(w for k, w in enumerate(hw) if k not in skip))
    words = []
    for (forms, disp), j in zip(G, al):
        if forms is None:
            continue
        hwj = hw[j] if j is not None else ''
        words.append((disp, sorted(forms), hwj, fold_word(hwj) in forms))
    return {'edits': e, 'len': L, 'words': words}

def is_short(forms):
    n = min(len(f) for f in forms)
    return 2 <= n <= 6
