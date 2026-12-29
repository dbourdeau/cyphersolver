#!/usr/bin/env python3
"""Lbs 526 I-VI 8vo f. 137v (1781): the scribe's name in runes, decoded sign by sign from transcription.tsv.

Key (keys/key.tsv): the standard later Icelandic rune row (keys/runes_standard.md), and one variant shape, the staff
with a loop at its foot (RING_FOOT), whose value s comes from the rune row of another manuscript, Lbs 2121 4to
(target lbs2121steingrimsson1745), where three different words fix it (þessa, sjálfur, skrifað).
Run from the target folder: python3 scripts/decode.py      (word count: python3 scripts/recount.py)
"""
import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RUNES = {'ᚠ': 'f', 'ᚢ': 'u', 'ᚦ': 'þ', 'ᚧ': 'ð', 'ᚮ': 'o', 'ᚬ': 'o', 'ᚯ': 'ö', 'ᚱ': 'r', 'ᚴ': 'k', 'ᚵ': 'g',
         'ᚼ': 'h', 'ᚽ': 'h', 'ᚾ': 'n', 'ᚿ': 'n', 'ᛁ': 'i', 'ᛂ': 'e', 'ᛅ': 'a', 'ᛆ': 'a', 'ᛋ': 's', 'ᛌ': 's',
         'ᛐ': 't', 'ᛏ': 't', 'ᛑ': 'd', 'ᛒ': 'b', 'ᛔ': 'p', 'ᛘ': 'm', 'ᛚ': 'l', 'ᛦ': 'y'}
OUTSIDE = {'RING_FOOT': 's'}     # Lbs 2121 4to rune row (keys/key.tsv)
COUNTED_SOURCES = {'std', 'outside'}
WORD_SOURCES = set()             # no value here is recovered from this text
DOCS = {'lbs526-137v': {'label': 'Lbs 526 I-VI 8vo f. 137v', 'readings': ['texts/lbs526_137v_reading.md']}}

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


def value(sign):
    if sign in RUNES:
        return RUNES[sign], 'std'
    if sign in OUTSIDE:
        return OUTSIDE[sign], 'outside'
    return None, 'none'


def units():
    ch = chosen()
    out = []
    for r in load():
        uid = row_prefix(r)
        sign = ch.get(('lbs526-137v', uid), r['sign'])
        v, s = value(sign)
        out.append(dict(id=uid, sign=sign, value=v, source=s))
    return {'lbs526-137v': out}


def main():
    us = units()['lbs526-137v']
    print('== Lbs 526 I-VI 8vo f. 137v: standard runes; RING_FOOT = s from the Lbs 2121 4to row (marked *)')
    for line in ('1', '2', '3'):
        print('  ', ''.join((u['value'] or '?') + ('*' if u['source'] == 'outside' else '') for u in us if u['id'].split('.')[1] == line))


if __name__ == '__main__':
    main()
