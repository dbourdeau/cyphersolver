#!/usr/bin/env python3
"""JS 61 4to f. 42r (1849): the rest of a verse and the signatures, in a number alphabet, decoded from transcription.tsv.

Key (keys/number_alphabet.tsv): a=1 without j (a b c d e f g h i k l m n o p q r s t u v x y z = 1..24); 4 stands for d
and ð. 13 with an overline = nn; 12 with an overline = m (the m-stroke). Some initials stay in clear (S, U = v, k, m, K, u).
The variant was chosen among the standard ones by fit (python3 scripts/decode.py --variants, which needs an Icelandic
word list; NOTES.md, Limits).
Unit ids: witness.line.token.k (k counts the numbers and clear letters of a token; tokens are separated by spaces).
Run from the target folder: python3 scripts/decode.py [--variants]      (word count: python3 scripts/recount.py)
"""
import os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(HERE))
COUNTED_SOURCES = {'table', 'clear'}
WORD_SOURCES = set()
DOCS = {'js61-42r': {'label': 'JS 61 4to f. 42r and signatures', 'readings': ['texts/js61_42r_reading.md']}}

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


def num_alpha(with_j=False, alphabet=None):
    al = alphabet or ('abcdefghijklmnopqrstuvxyz' if with_j else 'abcdefghiklmnopqrstuvxyz')
    return {str(i + 1): c for i, c in enumerate(al)}


NUM = num_alpha(False)


def num_value(shape, table=NUM):
    """Value of one number sign: '13̄' = nn, '12̄' = m, '1+1' = 2."""
    over = shape.endswith('\u0304')
    n = shape.replace('\u0304', '')
    if '+' in n:
        n = str(sum(int(x) for x in n.split('+')))
    if not n.isdigit():
        return None
    c = table.get(n)
    if c and over and n == '13':
        return c + c
    return c


def tokens(row):
    """Units of one transcription row: [(id, shape, is_clear)]."""
    out = []
    toks = [t for t in row['sign'].split() if t not in ('—', '|')]
    for ti, tok in enumerate(toks, 1):
        t = tok.rstrip('.,=')
        k = 0
        for part in t.split('.'):
            for m in re.finditer(r'\d+(?:\+\d+)*\u0304?|D|[^\d.]', part):
                k += 1
                s = m.group(0)
                clear = not (s[0].isdigit() or s == 'D')
                out.append((f"{row['wit']}.{row['line']}.{ti}.{k}", s, clear))
    return out


def units(table=NUM):
    ch = chosen()
    out = []
    for r in load():
        for uid, shape, clear in tokens(r):
            if clear:
                out.append(dict(id=uid, sign=shape, value=shape.lower(), source='clear', in_words=False))
                continue
            shape = ch.get(('js61-42r', uid), shape)
            v = num_value(shape, table)
            out.append(dict(id=uid, sign=shape, value=v, source='table' if v else 'none'))
    return {'js61-42r': out}


def words_of(us):
    """Group units into the scribe's tokens (for printing): {witness.line.token: text}."""
    g = {}
    for u in us:
        key = u['id'].rsplit('.', 1)[0]
        g[key] = g.get(key, '') + (u['value'] or '?')
    return g


def main():
    us = units()['js61-42r']
    print('== JS 61 4to, number alphabet a=1 without j; clear letters in lower case; each group is one token of the manuscript')
    for k, v in words_of(us).items():
        print(f'   {k:10} {v}')
    if '--variants' in sys.argv:
        sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'docs'))
        from lang import lm
        import _check_reading
        lex = set(_check_reading.lexicon('is'))
        if not lex:
            sys.exit('No Icelandic word list (lang/lexicons/is.json.gz, from the lang source is-1830-1920): see NOTES.md, Limits.')
        ice = lambda w: lm.norm(w.replace('d', 'ð'), 'early') in lex or lm.norm(w, 'early') in lex
        variants = {'a=1 no j': num_alpha(False), 'a=1 with j': num_alpha(True),
                    'Icelandic order': num_alpha(alphabet=list('aábdðeéfghiíjklmnoóprstuúvxyýþæö')),
                    'a=0 no j': {str(i): c for i, c in enumerate('abcdefghiklmnopqrstuvxyz')}}
        print('== variants: share of the 11 cipher words of the verse (words.tsv) that are Icelandic word forms')
        verse = []
        for line in open(os.path.join(HERE, 'words.tsv'), encoding='utf-8'):
            f = line.rstrip('\n').split('\t')
            if line.startswith('#') or f[0] != 'js61-42r' or not f[1].isdigit():
                continue
            if all(u.startswith(('42r.1.', '42r.2.', '42r.3.1.', '42r.3.2.')) for u in f[2].split()):
                verse.append(f[2].split())
        for name, t in variants.items():
            U = {u['id']: u for u in units(t)['js61-42r']}
            ws = [''.join(U[i]['value'] or '?' for i in w) for w in verse]
            hit = sum(1 for w in ws if ice(w))
            print(f'   {name:16}: {hit}/{len(ws)}  {" ".join(ws)}')


if __name__ == '__main__':
    main()
