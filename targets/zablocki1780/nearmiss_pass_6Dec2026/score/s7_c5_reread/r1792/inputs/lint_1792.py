# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
"""Lint for the 1792 readings (prereg section 5, 'Lint before measuring'), v1.0 4Dec2026. Written and frozen before
any decode or reading.

    python -I lint_1792.py KEY.tsv CIPHER_No<n>.txt READING.md [LINEMAP.tsv] > LINT_<label>.txt

It rebuilds the decoder's group stream from the frozen copy and key with the rules of scripts/decode.py
(SHA-256 3b1e42e9...), so it knows which groups are S/P, T, unvalued, doubtful, punctuation or N3 fallback.
LINEMAP.tsv (optional) maps the neutral reader line labels to the copy's line labels: '<reader label>\t<copy label>'.

Checks, per reading line:
  1. Banned forms: {+x} {-x} [=x] [x>y] (x) [Word] (a bracketed capitalised word without '?').
  2. Alignment: every decrypted group is used, in order, and every word is either
       - unmarked, and equal (after normalising) to the concatenation of the S/P values of one or more whole groups
         (consecutive unmarked words may share a value written with a space, e.g. 'de la'); or
       - marked (contains '[' ... ']'), and then it may stand for one to six groups of any kind.
     A word built on a T value, an unvalued or doubtful group or an N3 fallback must be marked.
     Punctuation groups (3371-3383) may stand alone or be dropped; they are not words.
  3. Unmarked changes: an unmarked word that matches no run of S/P values is an unmarked change.
  Dropped groups: groups left over when no alignment exists are reported with the line.
Normalising: lower case; accents, apostrophes, hyphens, spaces and punctuation removed; j->i, v->u (README editorial
rule). Clear passages (HTML comments, {..} tokens) are ignored. Output: one line per reading line, then totals and
'LINT CLEAN' or 'LINT FAILS'. Exit 0 if clean, 1 if not.
"""
import re, sys, unicodedata

STOP = {'3375', '3376', '3371', '3377', '3378', '3380', '3381', '3382', '3383', '3374'}
BANNED = [(r'\{\+[^}]*\}', '{+x}'), (r'\{-[^}]*\}', '{-x}'), (r'\[=[^\]]*\]', '[=x]'), (r'\[[^\]]*>[^\]]*\]', '[x>y]'),
          (r'(?<![\w\[])\([^)]*\)', '(x)'), (r'(?<!\w)\[[A-ZÀ-Ý][^\]?]*\](?!\w)', '[Word]')]
MAXG = 6


def norm(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c)).lower()
    s = s.replace('j', 'i').replace('v', 'u')
    return re.sub(r'[^a-z0-9]', '', s)


def load_key(f):
    key = {}
    for l in open(f, encoding='utf-8'):
        if l.startswith('#') or not l.strip():
            continue
        t = l.rstrip('\n').split('\t')
        if t[0] == 'code':
            continue
        key[t[0]] = (t[1], t[2])
    return key


def stream(key, copyf):
    """Per copy line: list of (kind, value, code). kind: SP, T, X (no value), U (doubtful), M (punctuation), N3."""
    lines = {}
    for l in open(copyf, encoding='utf-8'):
        if l.startswith('#') or not l.strip():
            continue
        l = re.sub(r'\{[^}]*\}', ' ', l.split(' #')[0]); t = l.split()
        if not t or t[0].endswith('CW'):
            continue
        row = []
        for g in t[1:]:
            if g == '--':
                continue
            raw = g.replace('^', '').lstrip('~')
            c = raw.replace('?', '').replace('_', '')
            if '?' in raw:
                row.append(('U', '', c)); continue
            base = re.sub(r'[a-z]$', '', c)
            if base in STOP and c == base:
                row.append(('M', '', c)); continue
            own = key.get(c)
            v = None if base == '3078' else (own or (key.get(base) if c != base else None))
            if v and v[1] in ('S', 'P', 'T'):
                if c != base and not own:
                    row.append(('N3', v[0], c))
                else:
                    row.append(('SP' if v[1] != 'T' else 'T', v[0], c))
            else:
                row.append(('X', '', c))
        lines[t[0]] = row
    return lines


def words_of(text):
    text = re.sub(r'<!--.*?-->', ' ', text, flags=re.S)
    text = re.sub(r'\{[^}]*\}', ' ', text)
    out = []
    for w in text.split():
        w2 = w.strip('.,;:!?«»—¶"\'')
        if not w2:
            continue
        out.append(w2)
    return out


def align(groups, words):
    """DP: True if words cover groups exactly under the rules. Returns (ok, unmarked_bad)."""
    n, m = len(groups), len(words)
    marked = ['[' in w and ']' in w for w in words]
    nw = [norm(w) for w in words]
    from functools import lru_cache
    import sys as _s
    _s.setrecursionlimit(10000)

    @lru_cache(None)
    def f(i, j):
        if i == m:
            return all(g[0] == 'M' for g in groups[j:])
        if j < n and groups[j][0] == 'M' and f(i, j + 1):
            return True
        if marked[i]:
            for k in range(1, MAXG + 1):
                if j + k <= n and f(i + 1, j + k):
                    return True
            return False
        # unmarked: words i..i2-1 (all unmarked) == S/P values of groups j..k-1
        for i2 in range(i + 1, min(m, i + 4) + 1):
            if any(marked[x] for x in range(i, i2)):
                break
            target = ''.join(nw[i:i2]); acc = ''
            for k in range(j, n):
                g = groups[k]
                if g[0] == 'M' and acc == '':
                    break
                if g[0] != 'SP':
                    break
                acc += norm(g[1])
                if len(acc) > len(target):
                    break
                if acc == target and f(i2, k + 1):
                    return True
        return False

    ok = f(0, 0)
    bad = []
    if not ok:
        vals = set()
        for a in range(n):
            acc = ''
            for b in range(a, min(n, a + 6)):
                if groups[b][0] != 'SP':
                    break
                acc += norm(groups[b][1]); vals.add(acc)
        bad = [w for w, mk in zip(words, marked) if not mk and norm(w) not in vals]
    return ok, bad


def main():
    keyf, copyf, readf = sys.argv[1:4]
    lmap = {}
    if len(sys.argv) > 4:
        for l in open(sys.argv[4], encoding='utf-8'):
            if l.strip() and not l.startswith('#'):
                a, b = l.rstrip('\n').split('\t')[:2]; lmap[a] = b
    key = load_key(keyf); st = stream(key, copyf)
    text = open(readf, encoding='utf-8').read()
    text_nc = re.sub(r'<!--.*?-->', ' ', text, flags=re.S)
    banned = []
    for pat, name in BANNED:
        for mt in re.finditer(pat, text_nc):
            banned.append((name, mt.group(0)))
    seen = set(); fails = 0; unmarked = 0; dropped = 0; rep = []
    for l in text_nc.splitlines():
        t = l.split(None, 1)
        if not t:
            continue
        lab = lmap.get(t[0], t[0])
        if lab not in st:
            continue
        seen.add(lab)
        ws = words_of(t[1] if len(t) > 1 else '')
        ok, bad = align(tuple(st[lab]), ws)
        if not ok:
            fails += 1; unmarked += len(bad)
            rep.append('%s\tFAIL\tunmarked or unmatched: %s' % (t[0], ' '.join(bad) or '(group count does not fit)'))
        else:
            rep.append('%s\tok' % t[0])
    missing = [k for k in st if k not in seen and any(g[0] != 'M' for g in st[k])]
    for k in missing:
        dropped += sum(1 for g in st[k] if g[0] != 'M')
        rep.append('%s\tMISSING LINE (%d groups dropped)' % (k, sum(1 for g in st[k] if g[0] != 'M')))
    n3 = sum(1 for k in st for g in st[k] if g[0] == 'N3')
    print('# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person. lint_1792.py v1.0')
    print('# reading %s; copy %s' % (readf, copyf))
    print('\n'.join(rep))
    print('banned forms: %d %s' % (len(banned), ' '.join('%s:%s' % b for b in banned[:50])))
    print('lines failing alignment: %d; unmarked or unmatched words: %d; groups in missing lines: %d; N3 groups in copy: %d'
          % (fails, unmarked, dropped, n3))
    clean = not banned and not fails and not missing
    print('LINT CLEAN' if clean else 'LINT FAILS')
    sys.exit(0 if clean else 1)


if __name__ == '__main__':
    main()
