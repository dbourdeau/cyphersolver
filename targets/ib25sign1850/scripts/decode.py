#!/usr/bin/env python3
"""ÍB 25 8vo ff. 2v and 4v ([1850?]): the scribe's note after "ritaði", decoded sign by sign from transcription.tsv.

Keys: words 1 and 3 in ordinary Greek letter values (keys/greek_values.tsv), as Icelandic scribes used them for Icelandic
words; word 2 in the standard later Icelandic rune row (keys/runes_standard.md). Two witnesses of the same note.
Run from the target folder: python3 scripts/decode.py      (word count: python3 scripts/recount.py)
"""
import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RUNES = {'ᚠ': 'f', 'ᚢ': 'u', 'ᚦ': 'þ', 'ᚮ': 'o', 'ᚬ': 'o', 'ᚱ': 'r', 'ᚴ': 'k', 'ᚵ': 'g', 'ᚼ': 'h', 'ᚾ': 'n',
         'ᚿ': 'n', 'ᛁ': 'i', 'ᛂ': 'e', 'ᛅ': 'a', 'ᛆ': 'a', 'ᛋ': 's', 'ᛌ': 's', 'ᛐ': 't', 'ᛏ': 't', 'ᛑ': 'd',
         'ᛒ': 'b', 'ᛘ': 'm', 'ᛚ': 'l'}
GREEK = {'Ι': 'j', 'ω': 'ó', 'ο': 'o', 'ν': 'n', 'σ': 's', 'α': 'a', 'ε': 'e'}
COUNTED_SOURCES = {'std', 'table'}
WORD_SOURCES = set()
DOCS = {'ib25-2v-4v': {'label': 'ÍB 25 8vo ff. 2v and 4v', 'readings': ['texts/ib25_2v_4v_reading.md', 'texts/ib25_4v_reading.md']}}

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


def units():
    ch = chosen()
    out = []
    for r in load():
        uid = row_prefix(r)
        sign = ch.get(('ib25-2v-4v', uid), r['sign'])
        if r['line'] == '2':
            v, s = RUNES.get(sign), 'std'
        else:
            v, s = GREEK.get(sign), 'table'
        out.append(dict(id=uid, sign=sign, value=v, source=s if v else 'none'))
    return {'ib25-2v-4v': out}


def main():
    us = units()['ib25-2v-4v']
    for wit in ('2v', '4v'):
        print(f'== ÍB 25 8vo {wit}: words 1 and 3 Greek letter values, word 2 standard runes; "ritaði" is clear')
        print('   ritaði', ' '.join(''.join(u['value'] or '?' for u in us if u['id'].startswith(f'{wit}.{w}.')) for w in '123'))


if __name__ == '__main__':
    main()
