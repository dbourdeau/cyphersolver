"""Strict word counts for the four paired pages (NOT FROZEN; made after both held-out tests).

For each cipher page with a decipherment of the time, the round-3 decode (nucci_round3/table_r3_frozen.json,
decoded by nucci_round3/scripts/r3_decode.py) is aligned letter by letter to the reviewed decipherment
(decipherments_reviewed/), and every word of the decipherment is marked:
  read  - the decoded letters aligned to the word spell it exactly (no '?', no wrong or missing letter,
          no extra decoded letter inside it);
  hole  - anything else (a word with one supplied, changed or unknown letter is a hole).
Open figures (strict rule, added after the cold check of 28 Nov 2026): the settled transcriptions mark figures
the settling helper could not choose as [a/b] (also [a/?] for a figure cut at the gutter, [0/00] for one or two
figures). The decoder takes the first alternative. A word is also a hole if any of its decoded letters comes from
a symbol that would change if any such figure took another of its alternatives: the symbol containing the figure,
and any later symbols of the line cut differently because of it (a figure 1, 3 or 8 opens a pair), up to the
point where the cut falls in step again. These words are marked open_figure=yes in word_counts.tsv, and the
count before this rule is given as an aside in word_counts.txt.
Before comparing, both sides are normalised the way the writer spells: h dropped, doubled letters written once,
j->i, v->u, y->i, k->c; the word signs che/per and the titles (V.S., S. Ex., V. Ecc.a, Ecc.a V.) are written
che, per, vs. Numerals written as figures in the decipherment (45, 60) have no letters and are not counted.
The unit is the word of the decipherment, not of the cipher. The cipher is not word-divided.
Caveats: 394 A cc. 1150r and 1152r and 395 c. 130r were build pages, so their counts are fitted, not tested;
only 395 c. 130v was held out from the round-3 table. One reader (the packaging AI agent) wrote this rule;
no person has checked it.

Run: python3 targets/nucci1549/scripts/word_counts.py   (writes word_counts.tsv and word_counts.txt; the
txt also shows the round-3 decode of 413 c. 625v with the letters resting on open figures in capitals, for the
hand count in reading_413_625v_words.tsv)
Packaging agent (Claude Opus 5.5), 28 Nov 2026."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
sys.path.insert(0, str(TARGET / 'nucci_round3' / 'scripts'))
import r3_decode as D  # noqa: E402

# Addendum of 1 Dec 2026 (decision by Daniel Bourdeau): pairs added on top of the frozen round-3 table, which
# stays unchanged. table_addendum_2026-12-01.json holds 4^ 0 = non (supported 2 of 2 on a held-out portion, #1070).
import json as _json  # noqa: E402
ADDENDUM = TARGET / 'table_addendum_2026-12-01.json'
_frozen_load = D.load


def _load_with_addendum(fn=None):
    table, rules = _frozen_load(fn)
    table, rules = dict(table), dict(rules)
    if ADDENDUM.exists():
        add = _json.load(open(ADDENDUM, encoding='utf-8'))
        table.update(add.get('table', {}))
        rules.update(add.get('pair_rules', {}))
    return table, rules


D.load = _load_with_addendum
D.EXP.setdefault('NON', 'non')

SPLIT_WORD = 'tornare'  # 130r ends at "ci uole|re"; 130v begins "re tornare" (nucci_round3/PROTOCOL_round3.md)

PAGES = [
    ('S_394A_1150r', 'decipherments_reviewed/slip_394A_1151r.txt', None),
    ('S_394A_1152r', 'decipherments_reviewed/slip_394A_1153r.txt', None),
    ('S_395_130r_full', 'decipherments_reviewed/slip_395_131r.txt', 'head'),
    ('S_395_130v', 'decipherments_reviewed/slip_395_131r.txt', 'tail'),
]
TITLES = [r"V\[ostra\]\s*Ecc\[ellenti\]a", r"Ecc\[ellenti\]a\s*V\.", r"V\.\s*Ecc\[ellenti\]a", r"S\.\s*Ex\[cellen\]tia",
          r"S\.\s*Ex\w*", r"V\.\s?S\."]


def norm(s):
    s = s.lower().replace('j', 'i').replace('v', 'u').replace('y', 'i').replace('k', 'c').replace('h', '')
    return re.sub(r'(.)\1+', r'\1', s)


def slip_words(path):
    text = '\n'.join(l for l in open(TARGET / path, encoding='utf-8').read().split('\n') if not l.startswith('#'))
    text = text.replace('(?)', '').replace('[= posso]', '')
    for t in TITLES:
        text = re.sub(t, ' VSIGN ', text)
    text = re.sub(r'-\n', '', text)          # words broken at the line end
    text = text.replace('[', '').replace(']', '')
    words = []
    for w in re.findall(r"[A-Za-z]+", text):
        words.append((w, norm('vs') if w == 'VSIGN' else norm(w)))
    return [(w, n) for w, n in words if n]


MARK = re.compile(r'\[([0-9?])/([^\]]*)\]')
TOK = re.compile(r'[138]\^?[0-9?]\^?|[0-9?]\^?')


def _clean(s):
    """The cleaning steps of r3_decode.line_tokens, applied to a stretch with no [a/b] mark in it."""
    s = re.sub(r'\[corr:[^>]*>([^\]]*)\]', r'\1', s)
    s = re.sub(r'\[del:[^\]]*\]', '', s)
    s = re.sub(r'\[\?(\d+)\]', lambda m: '?' * int(m.group(1)), s)
    s = re.sub(r'\[[^\]]*\]', '?', s)
    return re.sub('[^0-9?^]', '', s)


def _cut(s):
    return [(x.start(), x.end(), x.group(0).replace('^', '') + ('^' if '^' in x.group(0) else '')) for x in TOK.finditer(s)]


def open_lines(page):
    """[(line, tokens, flags)]: tokens as r3_decode.line_tokens gives them; flags[i] is True when token i would
    change if an open figure [a/b] of the line took another alternative (see the docstring)."""
    res = []
    for l in open(D.L.path(page)):
        m = re.match(r'^(L\d+):(.*)', l)
        if not m:
            continue
        s = re.sub(r'\{[^}]*\}', '', m.group(2))
        pieces, alts, last = [], [], 0          # cleaned text between marks, and each mark's alternatives
        for mk in MARK.finditer(s):
            pieces.append(_clean(s[last:mk.start()]))
            alts.append([mk.group(1)] + [a for a in mk.group(2).split('/') if a] if mk.group(2) else [mk.group(1)])
            last = mk.end()
        pieces.append(_clean(s[last:]))

        def build(choice):
            out, spans = pieces[0], []
            for i, a in enumerate(alts):
                v = a[choice.get(i, 0)]
                spans.append((len(out), len(out) + len(v)))
                out += v + pieces[i + 1]
            return out, spans

        base, bspans = build({})
        toks = _cut(base)
        flags = [False] * len(toks)
        for i, a in enumerate(alts):
            for c in range(1, len(a)):
                alt, aspans = build({i: c})
                astarts = {t[0] for t in _cut(alt)} | {len(alt)}
                m0, m1 = bspans[i]
                shift = aspans[i][1] - m1
                bstarts = sorted({t[0] for t in toks if t[0] >= m1} | {len(base)})
                resync = next(b for b in bstarts if b + shift in astarts)
                for k, (t0, t1, _) in enumerate(toks):
                    if t1 > m0 and t0 < resync:
                        flags[k] = True
        res.append((m.group(1), [t for _, _, t in toks], flags))
    return res


def decode_flags(page):
    """The normalised decode of decode_text() with, for each letter, whether it rests on an open figure."""
    table, rules = D.load()
    toks, fl = [], []
    for ln, ts, fs in open_lines(page):
        toks += ts
        fl += fs
    chars = []
    k = 0
    while k < len(toks):
        if k + 1 < len(toks) and f'{toks[k]} {toks[k + 1]}' in rules:
            u, f, k = rules[f'{toks[k]} {toks[k + 1]}'], fl[k] or fl[k + 1], k + 2
        else:
            u, f, k = table.get(toks[k], '?'), fl[k], k + 1
        chars += [(c, f) for c in D.EXP.get(u, u)]
    out = []
    for c, f in chars:                       # the same normalisation as norm(), keeping the flags
        c = c.lower().replace('j', 'i').replace('v', 'u').replace('y', 'i').replace('k', 'c')
        if c == 'h':
            continue
        if out and out[-1][0] == c:
            out[-1] = (c, out[-1][1] or f)
        else:
            out.append((c, f))
    return out


def decode_text(page):
    table, rules = D.load()
    toks = [t for _, ts in D.line_tokens(page) for t in ts]
    return norm(D.text(toks, table, rules).replace('?', '#')).replace('#', '?')


def align(dec, ref):
    """Global alignment, unit costs; free end gaps on the reference side. Returns ref index -> list of dec chars."""
    n, m = len(dec), len(ref)
    INF = 10 ** 9
    D_ = [[0] * (m + 1) for _ in range(n + 1)]
    B = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        D_[i][0] = i
        B[i][0] = 2
    for j in range(1, m + 1):
        D_[0][j] = 0
        B[0][j] = 3
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            sub = D_[i - 1][j - 1] + (0 if dec[i - 1] == ref[j - 1] and dec[i - 1] != '?' else 1)
            dl = D_[i - 1][j] + 1
            ins = D_[i][j - 1] + 1
            best = min(sub, dl, ins)
            D_[i][j] = best
            B[i][j] = 1 if best == sub else (2 if best == dl else 3)
    j = min(range(m + 1), key=lambda k: D_[n][k])
    i = n
    got = [None] * m          # what the decode puts at each reference letter (None = nothing)
    gidx = [None] * m         # and the index of that decoded letter
    extra = [0] * (m + 1)     # decoded letters inserted before reference position j
    while i > 0 or j > 0:
        b = B[i][j]
        if i > 0 and j > 0 and b == 1:
            got[j - 1] = dec[i - 1]
            gidx[j - 1] = i - 1
            i -= 1
            j -= 1
        elif i > 0 and (j == 0 or b == 2):
            extra[j] += 1
            i -= 1
        else:
            j -= 1
    return got, extra, gidx


def main():
    rows = ['page\tword_no\tword\tnormalised\tdecoded\tstatus\topen_figure']
    summary = []
    tot_w = tot_r = tot_old = 0
    for page, slip, part in PAGES:
        words = slip_words(slip)
        if part:
            k = [i for i, (w, _) in enumerate(words) if w == SPLIT_WORD][0] - 1   # the 're' of 'uolere'
            # 'uolere' is split across the pages: the head ends at 'uole', the tail begins with 're'
            uw, un = words[k]
            assert un == 'uolere', un
            words = words[:k] + [('uole', 'uole')] if part == 'head' else [('re', 're')] + words[k + 1:]
        ref = ''.join(n for _, n in words)
        dec = decode_text(page)
        df = decode_flags(page)
        assert ''.join(c for c, _ in df) == dec, page
        got, extra, gidx = align(dec, ref)
        pos = 0
        nread = nold = 0
        for k, (w, n) in enumerate(words):
            span = got[pos:pos + len(n)]
            inside = sum(extra[pos + 1:pos + len(n)])
            decoded = ''.join(c or '_' for c in span)
            old = decoded == n and inside == 0
            openf = any(g is not None and df[g][1] for g in gidx[pos:pos + len(n)])
            ok = old and not openf
            nold += old
            nread += ok
            rows.append(f'{page}\t{k + 1}\t{w}\t{n}\t{decoded}\t{"read" if ok else "hole"}\t{"yes" if openf else ""}')
            pos += len(n)
        summary.append(f'{page}: {len(words)} words of the decipherment, {nread} read, {len(words) - nread} holes, share {nread / len(words):.3f}'
                       f' (aside, before the open-figure rule: {nold} read, {nold / len(words):.3f})')
        tot_w += len(words)
        tot_r += nread
        tot_old += nold
    summary.append(f'all four pages: {tot_w} words, {tot_r} read, {tot_w - tot_r} holes, share {tot_r / tot_w:.3f}'
                   f' (aside, before the open-figure rule: {tot_old} read, {tot_old / tot_w:.3f})')
    summary.append('413 c. 625v, round-3 decode by line, letters resting on an open figure in capitals:')
    table, rules = D.load()
    for ln, ts, fs in open_lines('S_413_625v'):
        k, line = 0, ''
        while k < len(ts):
            if k + 1 < len(ts) and f'{ts[k]} {ts[k + 1]}' in rules:
                u, f, k = rules[f'{ts[k]} {ts[k + 1]}'], fs[k] or fs[k + 1], k + 2
            else:
                u, f, k = table.get(ts[k], '?'), fs[k], k + 1
            u = '[' + u.lower() + ']' if len(u) > 1 else u
            line += u.upper() if f else u
        summary.append(f'  {ln} {line}')
    with open(TARGET / 'word_counts.tsv', 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(rows) + '\n')
    with open(TARGET / 'word_counts.txt', 'w', encoding='utf-8', newline='\n') as f:
        f.write('# made by scripts/word_counts.py (rule in its docstring); not frozen; not checked by a person\n' + '\n'.join(summary) + '\n')
    print('\n'.join(summary))


if __name__ == '__main__':
    main()
