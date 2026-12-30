#!/usr/bin/env python3
"""Rebuild and verify Catalogue 1554 readings (c. 113r and c. 119r).
Modeled directly on targets/ercole1544/opus56_c117/build.py.
Fails if any unmarked word differs from the key's raw output by even one letter, or if any sign is skipped.
Usage: python3 -I build.py
"""
import re, unicodedata, difflib, pathlib, sys

H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H / n).read_text(encoding='utf-8')

K = {}
for l in rd('base_key.tsv').splitlines():
    if l and l[0] != '#':
        p = l.split('\t')
        K[p[0]] = p[1].strip().lstrip('?')

# Accepted values from Aymeloglu / opus56_c117 (see key_values.tsv); proposed/open codes left as <CODE> so they count as holes!
OVER = {
    '55': 'ben',
    '15': 'mm',
    '21': 'uu',
    'L^o': 'imperatore',
    'L^22': 'stato di milano',
    '95': 'pace',
}
K.update(OVER)
OPEN = {'43', '29', 'L^3', 'L^7', 'L^8'}  # proposed or open: MUST be bracketed in reading and counted as holes

def load(name):
    o = []
    for l in rd(name).splitlines():
        if l.strip() and l[0] != '#':
            p = l.split()
            t = []
            for w in p[1:]:
                t += [w] if (w.isdigit() or w.startswith('L^') or w == 'CH') else list(w)
            o.append((p[0], t))
    return o

def val(s):
    v = '' if s in OPEN else K.get(s, '')
    if s == 'L':
        v = 'et'
    return '' if v == 'null' else (v.replace(' ', '') or f'<{s}>')

def norm(w):
    w = unicodedata.normalize('NFD', w.lower().replace('v', 'u').replace('j', 'i'))
    return ''.join(c for c in w if c.isalpha() and not unicodedata.combining(c))

def process_letter(tag, title, trans_file, base_trans_file, src_file, out_prefix):
    mine = load(trans_file)
    pub = load(base_trans_file)
    A = [(ln, s) for ln, t in mine for s in t]
    B = [s for _, t in pub for s in t]
    sm = difflib.SequenceMatcher(None, [s for _, s in A], B, False)
    same = [None] * len(A)
    for b in sm.get_matching_blocks():
        for i in range(b.size):
            same[b.a + i] = b.b + i

    stream, own = '', []
    for i, (_, s) in enumerate(A):
        v = val(s)
        stream += v
        own += [i] * len(v)
    stream = stream.replace('v', 'u').lower()

    pos = 0
    blocks = []
    edits = []
    words = []
    for para in rd(src_file).splitlines():
        if not para.strip() or para[0] == '#':
            continue
        out = []
        b0 = pos
        for tok in para.split():
            m = re.match(r'^([^A-Za-z<]*)(.+?)>(\[.*?\]|[^>]+?)([.,;:»]*)$', tok) if '>' in tok else None
            if m and m[3] != '':
                pre, raw, shown, post = m[1], m[2], m[3], m[4]
                r = raw.lower() if '<' in raw else norm(raw)
                hole = shown[0] == '['
                kind = ('unread' if shown[1] in '.' or shown[1].isdigit() or shown.startswith('[L^') else 'proposed') if hole else 'repaired'
                txt = pre + shown.replace('_', ' ') + ('' if hole else '°') + post
            else:
                r, kind, txt, raw, shown = norm(tok), 'verbatim', tok.replace('_', ' '), '', ''
            got = stream[pos:pos + len(r)]
            if got != r:
                sys.exit(f'[{tag}] MISMATCH at {A[own[pos]][0]}: key gives {stream[pos:pos+30]!r}, reading has {tok!r} (expected {r!r})')
            ix = range(own[pos], own[pos + len(r) - 1] + 1)
            n = 1 + (len(re.findall(r"\w'\w", tok)) if kind == 'verbatim' else 0)
            jj = [same[i] for i in ix if val(A[i][1])]
            nul = {i for i, s in enumerate(B) if K.get(s) == 'null'}
            ok = (None not in jj) and all(set(range(a + 1, b)) <= nul for a, b in zip(jj, jj[1:]))
            words.append((kind, n, ok))
            if kind != 'verbatim':
                edits.append((A[ix[0]][0], raw, shown.replace('_', ' '), kind))
            out.append(txt)
            pos += len(r)
        blocks.append((A[own[b0]][0], A[own[pos - 1]][0], ' '.join(out)))
    if pos != len(stream):
        sys.exit(f'[{tag}] reading stops early at {A[own[pos]][0]}: {stream[pos:pos+30]!r}')

    c = lambda k, strict=False: sum(n for q, n, ok in words if q == k and (ok or not strict))
    tot = sum(n for _, n, _ in words)
    agree = sum(x is not None for x in same)

    # Raw decryption output
    dec = []
    for ln, t in mine:
        s = ''
        for x in t:
            v = '' if x in OPEN else K.get(x, '')
            if x == 'L':
                v = 'et'
            s += '.' if v == 'null' else f'[{x}]' if not v else (
                f'[{v.upper()}]' if x == 'L' or x[:2] == 'L^' or (x.isdigit() and len(v) > 2) or x in ('31',) else v
            )
        dec.append(f'{ln} {s}')
    (H / f'decryption_{out_prefix}.txt').write_text(
        f'# Unedited output of the key on {trans_file}, made by build.py. Nulls as ".", code words in [CAPITALS], proposed/open codes as [code].\n'
        + '\n'.join(dec) + '\n', encoding='utf-8'
    )
    (H / f'reading_{out_prefix}.md').write_text(
        f'# {title}: Italian reading\n\n'
        'An unmarked word is exactly what the key gives for the signs. `word°` is an editorial repair, listed in '
        f'[`editorial_{out_prefix}.md`](editorial_{out_prefix}.md). `[?word]` is a proposed value or contextual restoration, '
        'counted as a hole. `[code]` or `[...]` is open or unread. Made by `build.py`; do not edit by hand.\n\n'
        + '\n\n'.join(f'IT[{a}-{b}]: {t}' for a, b, t in blocks) + '\n', encoding='utf-8'
    )
    (H / f'editorial_{out_prefix}.md').write_text(
        f'# {title}: every departure from the key\'s raw output\n\n'
        'Made by `build.py`.\n\n| Line | Key gives | Reading has | Kind |\n|---|---|---|---|\n'
        + '\n'.join(f'| {l} | `{r}` | {s.strip("[]") if k=="repaired" else "`"+s+"`"} | {k} |' for l, r, s, k in edits) + '\n',
        encoding='utf-8'
    )

    print(f'\n=== {tag} ({title}) ===')
    print('OK: every unmarked word equals the key output, 0 signs left out')
    print(f'  word units: {tot}')
    print(f'  verbatim from our signs: {c("verbatim")} ({c("verbatim")/tot:.1%})')
    print(f'    of which both transcriptions agree ("sure"): {c("verbatim", True)} ({c("verbatim", True)/tot:.1%})')
    print(f'  repaired (°): {c("repaired")} ({c("repaired")/tot:.1%})')
    print(f'  proposed [?..]: {c("proposed")} ({c("proposed")/tot:.1%})')
    print(f'  unread or open code: {c("unread")} ({c("unread")/tot:.1%})')
    print(f'  signs (ours / published / agree): {len(A)} / {len(B)} / {agree} ({agree/max(len(A),len(B)):.1%})')

if __name__ == '__main__':
    process_letter('c. 113r', 'Catalogue 1554, letter 1 (c. 113r)', 'transcription_0113r.txt', 'base_transcription_0113r.txt', 'reading_source_0113r.txt', '0113r')
    process_letter('c. 119r', 'Catalogue 1554, letter 6 (c. 119r)', 'transcription_0119r.txt', 'base_transcription_0119r.txt', 'reading_source_0119r.txt', '0119r')
