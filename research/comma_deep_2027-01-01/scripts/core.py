"""Shared parts of the CoMMA letter-cipher detector.

Text becomes a uint8 array: 0 = word break, 1-23 = the letters abcdefghiklmnopqrstuxyz (j=i, v=w=u), 24 = any other
sign inside a word (abbreviation marks, brevigraphs, digits), 25 = line break.
"""
import numpy as np, unicodedata
from numba import njit

A = 'abcdefghiklmnopqrstuxyz'
IX = {c: i + 1 for i, c in enumerate(A)}
OTHER, NL = 24, 25


def table():
    t = np.zeros(0x110000, np.uint8)
    for cp in range(0x3000):
        t[cp] = 24 if unicodedata.category(chr(cp))[0] in 'LMN' else 0
    t[0xA720:0xA800] = 24
    t[0xE000:0xF900] = 24
    for c, i in IX.items():
        t[ord(c)] = t[ord(c.upper())] = i
    for c, d in (('j', 'i'), ('v', 'u'), ('w', 'u'), ('ſ', 's')):
        t[ord(c)] = IX[d]
        if c.upper() != c and len(c.upper()) == 1 and c != 'ſ':
            t[ord(c.upper())] = IX[d]
    t[10] = NL
    return t


TAB = table()


def enc(s):
    """codes for the text; one code per character, so positions stay those of the string"""
    return TAB[np.frombuffer(s.encode('utf-32-le', 'replace'), np.uint32)]


# ---- cipher systems: DEC[k][cipher letter] = plain letter
def _map(d):
    m = np.arange(26, dtype=np.uint8)
    for a, b in d.items():
        m[IX[a]] = IX[b]
    return m


def systems(seed=5):
    S = {}
    S['vowel+1'] = _map(dict(zip('bfkpx', 'aeiou')))
    S['vowel-1'] = _map(dict(zip('zdhnt', 'aeiou')))
    S['vowel cycle+1'] = _map(dict(zip('eioua', 'aeiou')))
    S['vowel cycle-1'] = _map(dict(zip('uaeio', 'aeiou')))
    S['vowel mirror'] = _map(dict(zip('uoiea', 'aeiou')))
    for k in (1, 2, 3, -1, -2, -3):
        S['shift%+d' % k] = _map({A[(i + k) % 23]: c for i, c in enumerate(A)})
    S['atbash'] = _map({A[22 - i]: c for i, c in enumerate(A)})
    real = len(S)
    # controls: wrong keys of the same kinds; whatever they find is a false alarm
    r = np.random.default_rng(seed)
    for n, v in (('ctl vowel cglqr', 'cglqr'), ('ctl vowel mszgl', 'mszgl'), ('ctl vowel rcsgm', 'rcsgm')):
        S[n] = _map(dict(zip(v, 'aeiou')))
    for n, v in (('ctl vperm iuoae', 'iuoae'), ('ctl vperm oaiue', 'oaiue')):
        S[n] = _map(dict(zip(v, 'aeiou')))
    for j in range(7):
        p = r.permutation(23)
        S['ctl alphabet%d' % j] = _map({A[p[i]]: c for i, c in enumerate(A)})
    return list(S), np.stack(list(S.values())), real


# ---- word table: document frequency of every word, by hash
H = 1 << 26
P = np.uint64(1099511628211)
O = np.uint64(1469598103934665603)


@njit(cache=True)
def _h(x, i, j):
    h = O
    for k in range(i, j):
        h = (h ^ np.uint64(x[k])) * P
    # two table slots from one 64-bit hash: a word counts only if both agree, so collisions do not pass for words
    h ^= h >> np.uint64(29)
    h *= np.uint64(0xBF58476D1CE4E5B9)
    h ^= h >> np.uint64(32)
    return np.int64(h & np.uint64(H - 1)), np.int64(H) + np.int64((h >> np.uint64(26)) & np.uint64(H - 1))


@njit(cache=True)
def add_doc(x, doc, last, df, tri):
    n = len(x); i = 0; a = 0; b = 0
    while i < n:
        c = x[i] if x[i] != NL else 0
        tri[(a * 25 + b) * 25 + c] += 1
        a, b = b, c
        if c == 0:
            i += 1
            continue
        j = i
        while j < n and x[j] != 0 and x[j] != NL:
            if j > i:
                tri[(a * 25 + b) * 25 + x[j]] += 1
                a, b = b, x[j]
            j += 1
        if 3 <= j - i <= 24:
            for h in _h(x, i, j):
                if last[h] != doc:
                    last[h] = doc
                    if df[h] < 65535:
                        df[h] += 1
        i = j


@njit(cache=True)
def wdf(x, i, j, df):
    a, b = _h(x, i, j)
    return min(df[a], df[b])


@njit(cache=True)
def scan(x, df, lp, DEC, lowdf, highdf, out, maxout):
    """Per line and system: letters in words that are unknown as written but known when deciphered, and the gain of the
    letter model. Row: line start, line end, system, words hit, letters hit, unknown-word letters in line, letters in
    line, gain per trigram * 1000, deciphered score * 1000, weight * 1000."""
    n = len(x); s = 0; m = 0; ns = len(DEC)
    y = np.zeros(64, np.uint8)
    while s < n:
        e = s
        while e < n and x[e] != NL:
            e += 1
        tot = 0
        for i in range(s, e):
            if 0 < x[i] < OTHER:
                tot += 1
        if tot >= 5:
            for k in range(ns):
                D = DEC[k]
                hw = 0; hl = 0; ul = 0; wt = 0.0; g = 0.0; d = 0.0; nt = 0
                i = s
                while i < e:
                    if x[i] == 0:
                        i += 1
                        continue
                    j = i
                    while j < e and x[j] != 0:
                        j += 1
                    L = j - i
                    if 4 <= L <= 24:
                        f0 = wdf(x, i, j, df)
                        if f0 <= lowdf:
                            ul += L
                            ch = 0; di = 0
                            seen = 0
                            for q in range(L):
                                y[q] = D[x[i + q]]
                                if y[q] != x[i + q]:
                                    ch += 1
                                bit = 1 << int(x[i + q])
                                if not seen & bit:
                                    seen |= bit; di += 1
                            if ch >= 2 and di >= 3:
                                f1 = wdf(y, 0, L, df)
                                if f1 >= highdf and f1 > 20 * f0:
                                    hw += 1; hl += L
                                    wt += (L - 3) * np.log10(f1 / (f0 + 1.0))
                    i = j
                # letter model over the line, breaks kept
                a = 0; b = 0
                for i in range(s, e if hw or 2 * ul > tot else s):
                    c = x[i]
                    dc = D[c] if c < 24 else c
                    da = D[a] if a < 24 else a
                    db = D[b] if b < 24 else b
                    if c != 0 or b != 0:
                        g -= lp[(a * 25 + b) * 25 + c]
                        dd = lp[(da * 25 + db) * 25 + dc]
                        g += dd; d += dd; nt += 1
                    a, b = b, c
                if nt and (hw >= 1 or (tot >= 14 and g / nt > 0.45)):
                    if m < maxout:
                        o = out[m]
                        o[0] = s; o[1] = e; o[2] = k; o[3] = hw; o[4] = hl; o[5] = ul; o[6] = tot
                        o[7] = int(1000 * g / nt); o[8] = int(1000 * d / nt); o[9] = int(1000 * wt)
                    m += 1
        s = e + 1
    return m


def logprob(tri):
    t = tri.reshape(25, 25, 25).astype(np.float64)
    uni = t.sum((0, 1)); uni = (uni + 1) / (uni.sum() + 25)
    bi = t.sum(0); bi = (bi + 50 * uni) / (bi.sum(1, keepdims=True) + 50)
    p = (t + 20 * bi[None]) / (t.sum(2, keepdims=True) + 20)
    return np.log(p).astype(np.float32).ravel()


def decode(s, name, DEC, names):
    D = DEC[names.index(name)]
    c = enc(s)
    return ''.join(A[D[v] - 1] if 1 <= v <= 23 else ch for v, ch in zip(c, s))


@njit(cache=True)
def oddness(x, df, lp, out):
    """per line: start, end, letters, letters in words of 4+ letters, of those in words unknown to other books, sum of log prob, trigrams"""
    n = len(x); s = 0; m = 0
    while s < n:
        e = s
        while e < n and x[e] != NL:
            e += 1
        tot = 0; al = 0; ul = 0; lpz = 0.0; nt = 0; a = 0; b = 0; i = s
        for q in range(s, e):
            c = x[q]
            if 0 < c < OTHER:
                tot += 1
            if c or b:
                lpz += lp[(a * 25 + b) * 25 + c]; nt += 1
            a, b = b, c
        while i < e:
            if x[i] == 0:
                i += 1
                continue
            j = i
            while j < e and x[j]:
                j += 1
            if 4 <= j - i <= 24:
                al += j - i
                if wdf(x, i, j, df) <= 2:
                    ul += j - i
            i = j
        o = out[m]; o[0] = s; o[1] = e; o[2] = tot; o[3] = al; o[4] = ul; o[5] = lpz; o[6] = nt
        m += 1; s = e + 1
    return m
