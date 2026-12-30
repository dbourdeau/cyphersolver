"""Key replay adapter for targets/moskva1920 (CAW-WBH I.301.8.664/2, catalogue 12220).

Run via docs/_replay.py:
    python docs/_replay.py moskva1920 --check

Or run directly to verify alignment.tsv against transcription.tsv and pencil_receptions.tsv and print word counts:
    python targets/moskva1920/replay.py
"""
import csv, json, pathlib, re

D = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    'key': 'key.json',
    'transcription': 'alignment.tsv (collated from transcription.tsv, pencil_receptions.tsv and pencil_receptions_664_1.tsv)',
    'reading': 'reading_2026-12-26.md',
}

# docs/_replay.py folds to ASCII only (merging v->u, j->i and treating i/y cheaply).
# Encode Cyrillic bijectively as two-letter ASCII pairs from {'a','b'} x 'abcdefghklmnopqr' (no i, j, u, v, y).
CYR = 'абвгдежзийклмнопрстуфхцчшщыьъэюя'
SECOND = 'abcdefghklmnopqr'
C2L = {c: 'ab'[i // 16] + SECOND[i % 16] for i, c in enumerate(CYR)}

def enc_cyr(s):
    return ''.join(C2L[c] for c in s.lower() if c in C2L)

def load_key():
    return json.loads((D / 'key.json').read_text(encoding='utf-8'))['pairs']

def dec_group(g, add, pad, K):
    if not (g.isdigit() and len(g) == 6):
        return '???'
    if pad == 'pad4':
        assert g.endswith('3333'), (g, pad)
        p = '%02d' % ((int(g[:2]) - (add // 10000)) % 100)
        return K.get(p, '·')
    if pad == 'pad2':
        assert g.endswith('33'), (g, pad)
        s = '%04d' % ((int(g[:4]) - (add // 100)) % 10**4)
        return K.get(s[:2], '·') + K.get(s[2:4], '·')
    s = '%06d' % ((int(g) - add) % 10**6)
    return ''.join(K.get(s[i:i+2], '·') for i in (0, 2, 4))

def verify_sources():
    """Assert that every row in alignment.tsv matches the verbatim group in transcription.tsv or pencil_receptions.tsv."""
    K = load_key()
    tmap = {}
    with (D / 'transcription.tsv').open(encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            tmap[f"{r['segment']}/{r['n']}"] = r['group']
    pmap = {}
    with (D / 'pencil_receptions.tsv').open(encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['n'].isdigit():
                pmap[f"664/2 p.{r['page']}/{r['n']}"] = r['group']
    with (D / 'pencil_receptions_664_1.tsv').open(encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            pmap[f"664/1 p.{r['page']}/{r['n']}"] = r['group']
    rows = []
    with (D / 'alignment.tsv').open(encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            src, ref, g, add, pad = r['source'], r['ref'], r['group'], int(r['additive']), r['pad']
            expected_g = tmap[ref] if src == 'typed' else pmap[ref]
            assert g == expected_g, f'group mismatch at {src} {ref}: {g} != {expected_g}'
            calc = dec_group(g, add, pad, K)
            assert calc == r['key_output'], f'decode mismatch at {src} {ref}: {calc} != {r["key_output"]}'
            rows.append(r)
    return rows

def mechanical():
    rows = verify_sources()
    by_seg = {}
    order = []
    for r in rows:
        seg = r['segment']
        if seg not in by_seg:
            by_seg[seg] = []
            order.append(seg)
        by_seg[seg].append(r)
    out = []
    for seg in order:
        units = []
        for r in by_seg[seg]:
            ref = r['ref']
            ko = r['key_output']
            for idx, ch in enumerate(ko):
                u = f'{ref}.{idx+1}'
                if ch in C2L:
                    units.append((u, C2L[ch]))
                else:
                    # Damaged / out-of-range (>29) pair: emit width-2 hole placeholder '##'
                    # (non-None so docs/_replay.py counts it as unread/damaged, not an open code).
                    units.append((u, '##'))
        out.append((seg, [units]))
    return out

HOLE_RE = re.compile(r'\[\s*(?:\.\.+|…)(?:\s+(\d+))?\s*\]')

def tokenize_reading_line(line):
    """Split a marked reading line into word tokens, preserving sized holes '[… N]' as single items."""
    out = []
    pos = 0
    for m in HOLE_RE.finditer(line):
        for tok in line[pos:m.start()].split():
            out.append((tok, 1))
        n = int(m.group(1)) if m.group(1) else 1
        out.append(('[…]', n))
        pos = m.end()
    for tok in line[pos:].split():
        out.append((tok, 1))
    return out

def encode_marked_line(line):
    """Convert a marked Russian reading line into the 2-letter ASCII transport while keeping [ ] and sized [… N] intact."""
    tokens = []
    for tok, n in tokenize_reading_line(line):
        if tok == '[…]':
            tokens.extend(['[…]'] * n)
            continue
        buf = []
        for ch in tok:
            if ch in '[]':
                buf.append(ch)
            elif ch.lower() in C2L:
                buf.append(C2L[ch.lower()])
        s = ''.join(buf)
        if s:
            tokens.append(s)
    return ' '.join(tokens)

def reading_raw():
    text = (D / 'reading_2026-12-26.md').read_text(encoding='utf-8')
    res = {}
    cur = None
    for line in text.splitlines():
        line = line.strip()
        if line.startswith('### '):
            cur = line[4:].strip()
        elif cur and line and not line.startswith('#'):
            res[cur] = (res.get(cur, '') + ' ' + line).strip()
    return res

def reading():
    return {seg: encode_marked_line(txt) for seg, txt in reading_raw().items()}

def count_words():
    raw = reading_raw()
    p57_segs = {'S1', 'S2', 'S3', 'S4', 'S7', 'S8', 'S13', 'S14', 'S10', 'S15'}
    def tally(segs):
        whole = marked = unread = 0
        for s in segs:
            for tok, n in tokenize_reading_line(raw[s]):
                if tok == '[…]':
                    unread += n
                elif '[' in tok or ']' in tok:
                    marked += 1
                else:
                    whole += 1
        return whole, marked, unread
    w_all, m_all, u_all = tally(list(raw.keys()))
    w_p57, m_p57, u_p57 = tally([s for s in raw if s in p57_segs])
    print(f'All 15 segments (Part 4 + Parts 5-7): {w_all+m_all+u_all} words -> {w_all} whole ({100*w_all/(w_all+m_all+u_all):.1f}%), {m_all} marked, {u_all} unread')
    print(f'Parts 5-7 without S5 (S1-S4, S7-S8, S13-S15): {w_p57+m_p57+u_p57} words -> {w_p57} whole ({100*w_p57/(w_p57+m_p57+u_p57):.1f}%), {m_p57} marked, {u_p57} unread')

if __name__ == '__main__':
    rows = verify_sources()
    print(f'Verified {len(rows)} rows in alignment.tsv against transcription.tsv and pencil_receptions.tsv.')
    count_words()
