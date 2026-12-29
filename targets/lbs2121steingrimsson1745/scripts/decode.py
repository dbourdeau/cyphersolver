#!/usr/bin/env python3
"""Lbs 2121 4to ff. 65r and 115v (1741-45, Jón Steingrímsson) and Lbs 1304 8vo f. 44r (1821, Tómas Jónsson), decoded sign
by sign from transcription.tsv.

Tables:
  L2121    the rune row of Lbs 2121 (65r line A and 115v; keys/lbs2121_rune_row.tsv). Each value has a source:
             std = the value of the shape in the standard later Icelandic rune row (keys/runes_standard.md);
             ana = a shape analogy with a standard rune (ringed staff = dotted i = e, and so on);
             rec = recovered from the words of these two leaves.
           ana and rec values count when at least two different words fix them (scripts/recount.py).
  YRALETR  the reciprocal villuletur table of Lbs 4858 8vo f. 15v (keys/yraletr_lbs4858_15v.tsv): 65r line B and Lbs 1304.
Run from the target folder: python3 scripts/decode.py      (word count: python3 scripts/recount.py)
"""
import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# label -> (value, source, key row)
L2121 = {
 'STAFF': ('i', 'std', 'STAFF'), 'ᛁ': ('i', 'std', 'STAFF'), 'STAFF_BAR2L': ('o', 'std', 'STAFF_BAR2L'),
 'LAMBDA': ('n', 'std', 'LAMBDA'), 'T': ('t', 'std', 'T'), 'R': ('r', 'std', 'R'), 'B': ('b', 'std', 'B'),
 'PSI': ('m', 'std', 'PSI'), 'FEOH': ('f', 'std', 'FEOH'), 'STAR6': ('h', 'std', 'STAR6'), 'K': ('k', 'std', 'K'),
 'STAFF_BAR1L': ('ó', 'ana', 'STAFF_BAR1L'),
 'RING_MID': ('e', 'ana', 'RING_MID/RING_LOW'), 'RING_LOW': ('e', 'ana', 'RING_MID/RING_LOW'),
 'SEVEN_BAR': ('ð', 'ana', 'SEVEN_BAR'), 'THORN_M': ('þ', 'ana', 'THORN_M'),
 'SEVEN': ('ð', 'rec', 'SEVEN'), 'PI_A': ('a', 'rec', 'PI_A'), 'ARCH_FOOT': ('u', 'rec', 'ARCH_FOOT'),
 'LAMBDA_M': ('n', 'rec', 'LAMBDA_M'), 'RING_FOOT': ('s', 'rec', 'RING_FOOT'), 'P_DOT': ('g', 'rec', 'P_DOT'),
 'L_FOOT': ('l', 'rec', 'L_FOOT'), 'DIAMOND_FOOT': ('s', 'rec', 'DIAMOND_FOOT'),
}
_pairs = 'a x b d c e f z g t h k i l m n o þ p q r s u y æ ö'.split()
YRALETR = {}
for _i in range(0, len(_pairs), 2):
    YRALETR[_pairs[_i]] = _pairs[_i + 1]; YRALETR[_pairs[_i + 1]] = _pairs[_i]
COUNTED_SOURCES = {'std', 'table'}
WORD_SOURCES = {'ana', 'rec'}
DOCS = {
 'lbs2121-65r': {'label': 'Lbs 2121 4to f. 65r', 'readings': ['texts/lbs2121_65r_reading.md']},
 'lbs2121-115v': {'label': 'Lbs 2121 4to f. 115v', 'readings': ['texts/lbs2121_115v_reading.md']},
 'lbs1304-44r': {'label': 'Lbs 1304 8vo f. 44r', 'readings': ['texts/lbs1304_44r_reading.md']},
}

# --- shared loader (the same in each of the four Icelandic folders) ---
def load():
    """Rows of transcription.tsv as dicts: note, wit, line, pos, sign, alt, comment."""
    rows = []
    for line in open(os.path.join(HERE, 'transcription.tsv'), encoding='utf-8'):
        if line.startswith('#') or line.startswith('note\t') or not line.strip():
            continue
        f = line.rstrip('\n').split('\t')
        f += [''] * (7 - len(f))
        rows.append(dict(zip(['note', 'wit', 'line', 'pos', 'sign', 'alt', 'comment'], f)))
    return rows


def row_prefix(r):
    return f"{r['wit']}.{r['line']}." if r['pos'] == '*' else f"{r['wit']}.{r['line']}.{r['pos']}"


def chosen():
    """Shapes read where doubts.tsv chooses among the shapes the image allows: {(doc, unit): shape}; '-' = not a sign."""
    out = {}
    for line in open(os.path.join(HERE, 'doubts.tsv'), encoding='utf-8'):
        if line.startswith('#') or line.startswith('doc\t') or not line.strip():
            continue
        f = line.rstrip('\n').split('\t')
        out[(f[0], f[1])] = f[2]
    return out


def doc_of(r):
    return {'L2121': 'lbs2121-' + r['wit'], 'LBS1304': 'lbs1304-44r'}[r['note']]


def units():
    ch = chosen()
    out = {d: [] for d in DOCS}
    for r in load():
        doc = doc_of(r)
        if r['pos'] in (':', 'mono') or r['line'] == 'ANNO':      # dividers, the JS monogram, the clear "Anno 1745"
            continue
        if r['pos'] == '*':                                       # Lbs 1304: one row per line, signs separated by spaces
            shapes = [(f"{r['wit']}.{r['line']}.{i}", s) for i, s in enumerate(r['sign'].split(), 1)]
        else:
            shapes = [(row_prefix(r), r['sign'])]
        for uid, shape in shapes:
            shape = ch.get((doc, uid), shape)
            if shape == '-':                                      # doubts.tsv: not a sign
                continue
            if r['note'] == 'L2121' and r['line'] != 'B':
                v, s, k = L2121.get(shape.strip('[]?'), (None, 'none', None))
                out[doc].append(dict(id=uid, sign=shape, value=v, source=s, keyrow=k))
            else:
                c = shape.strip('[]?').lower()
                v = YRALETR.get(c) if len(c) == 1 else None
                out[doc].append(dict(id=uid, sign=shape, value=v, source='table' if v else 'none'))
    return out


def main():
    U = units()
    for doc, us in U.items():
        print('==', DOCS[doc]['label'], '(65r line A and 115v: L2121 row; 65r line B and Lbs 1304: YRALETR)')
        lines = {}
        for u in us:
            ln = u['id'].split('.')[1]
            v = u['value'] or '?'
            lines.setdefault(ln, ['', ''])
            lines[ln][0] += v
            lines[ln][1] += {'std': 's', 'ana': 'a', 'rec': 'r', 'table': 't'}.get(u['source'], '-') * len(v)
        for ln, (txt, src) in lines.items():
            print(f'   {ln}: {txt}')
            print(f'      {src}')
    print('source row: s = standard rune, a = shape analogy, r = recovered from words of the two leaves, t = Yraletr table, - = no value')


if __name__ == '__main__':
    main()
