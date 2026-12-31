#!/usr/bin/env python3
"""Five cipher letters of 1585 and 1586 to Philip II in the general cipher Cg.12. Standard library only.
python decode.py          writes decryption_NNN.txt: key.tsv over transcription_NNN.txt, sign by sign, nothing corrected
python decode.py count    also sets every cipher word (words_NNN.tsv: place, word with its mark, signs) against that output, checks that the signs are those of
                          the transcription and that the reading has the same words and the same holes, fills the other columns, writes COUNT.txt and prints it
Status in key.tsv: K = the published key; L = published rules (next letter, 25 = cl, dot below = m); C = code word or syllable published by others or before;
P = proposed only. A word is sure when all its signs have a K, L or C value, the signs give the word, and no mark stands against it. u = v, i = j = y, c = z,
m = n, and a double letter counts as a single one. Marks of a word: ? probable, [ab] letters supplied, * the signs are clear but not understood,
! accepted although the strings differ (reasons in NOTES.md, "Accepted by hand")."""
import collections
import re
import sys
import unicodedata
from pathlib import Path

H = Path(__file__).resolve().parent
LETTERS = ('46', '79', '80', '83', '145')
_rows = [l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]]
KEY = {k: {r[1]: (r[2], r[4]) for r in _rows if r[0] == k} for k in ('base', 'letter', 'mark', 'coda', 'alone', 'syllable', 'word')}
SIGN = re.compile(r"(\d+|[A-Za-zΔ{]+?)([|e+.@]?)([*:'^,;=]*)")


def dec(t, key=KEY):
    """Value of a sign ('' = cancelled, '?' = no value) and the statuses of the key entries it uses."""
    t = t.replace('?', '')
    if '°' in t:
        return '', set()
    if t.endswith('~'):
        return t[:-1], {'K'}
    s = t.replace('J', 'j')
    for k in (s, s.rstrip("^,':")):
        if k in key['word']:
            v, st = key['word'][k]
            return v + ('s' if '^' in s[len(k):] else ''), {st}
    m = SIGN.fullmatch(t)
    if not m or '=' in m[3]:
        return '?', set()
    b, mark, codas = m.groups()
    if b + mark in key['syllable']:
        v, st = key['syllable'][b + mark]
        st = {st}
    elif not mark and b in key['alone']:
        v, st = key['alone'][b]
        st = {st}
    elif b in key['base'] or b in key['letter']:
        v, st = key['base'][b] if b in key['base'] else key['letter'][b]
        st = {st}
        if mark:
            v += key['mark'][mark][0]
    else:
        return '?', set()
    if '*' in codas and v[0] in 'lrsfn':
        v = v[0] + v
    for c in codas:
        if c != '*':
            v += key['coda'][c][0]
            st.add(key['coda'][c][1])
    return v, st


def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('ñ', 'nn')) if c.isascii() and c.isalnum())
    return re.sub(r'(.)\1+', r'\1', s.translate(str.maketrans('vjymc', 'uiinz')))


def lines(f):
    "[(place, [sign or <clear text> or [[closing signs]]])]"
    out = []
    for l in (H / f).read_text(encoding='utf-8').splitlines():
        if l.strip() and l[0] != '#':
            n, b = l.split(None, 1)
            out.append((n, re.findall(r'\[\[.*?\]\]|<[^>]*>|\S+', b)))
    return out


def clear(t):
    return t[0] == '<' or t[:2] == '[['


def words(letter):
    """(number of signs, [[place, word, signs, what the key gives, class with K and L, class with K, L and C]])"""
    flat = [(n, t) for n, b in lines(f'transcription_{letter}.txt') for t in b if not clear(t) and '°' not in t]
    out, p = [], 0
    for l in (H / f'words_{letter}.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        place, w, s = l.split('\t')[:3]
        s = s.split()
        if [x[1] for x in flat[p:p + len(s)]] != s or flat[p][0] != place:
            sys.exit(f'{letter} {flat[p]}: the transcription has other signs: {l}')
        p += len(s)
        d = [dec(t) for t in s]
        txt, st = ' '.join(x for x, _ in d), set().union(*(y for _, y in d))
        fits = norm(txt) == norm(w) and w[-1] not in '?*' and '[' not in w or w[-1] == '!'
        if w[-1] == '*':
            c = 'not understood'
        elif fits and not st & {'P', 'U'} and '?' not in txt:
            c = 'sure'
        elif w[-1] == '?' or '[' in w or 'P' in st:
            c = 'probable'
        else:
            sys.exit(f'{letter} {place} {w}: the key gives {txt}; needs a mark')
        out.append([place, w, ' '.join(s), txt, 'sure' if c == 'sure' and 'C' not in st else 'not sure', c])
    assert p == len(flat)
    return len(flat), out


def shown(w, c):
    "how a word stands in the reading"
    w = w.rstrip('!?*').replace('_', ' ')
    return w if c == 'sure' or '[' in w else f'[?{w}]'


def check(letter, ws):
    t = (H / f'reading_{letter}.md').read_text(encoding='utf-8').split('\n## ')[1]
    t = ' '.join(re.findall(r'\*\*(.+?)\*\*', t, re.S))
    plain = lambda s: re.sub(r'\s+', ' ', re.sub(r"[^\w\[\]? ]", '', s)).strip()
    a, b = plain(t).split(), plain(' '.join(shown(x[1], x[5]) for x in ws)).split()
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            sys.exit(f'{letter}: the reading has {" ".join(a[i - 3:i + 3])}, the words table {" ".join(b[i - 3:i + 3])}')
    if len(a) != len(b):
        sys.exit(f'{letter}: {len(a)} words in the reading, {len(b)} in the table')


def pct(a, b):
    return f'{a} ({int(1000 * a / b) / 10} %)'


if __name__ == '__main__':
    for L in LETTERS:
        o = [f'# EST,LEG,1418,{L}: output of key.tsv over transcription_{L}.txt, sign by sign, nothing corrected. <clear text>; - = cancelled sign; [[closing signs, not words]].']
        for n, b in lines(f'transcription_{L}.txt'):
            o.append(n + '\t' + ' '.join(t if t[0] == '<' else '[[' + ' '.join(dec(x)[0] or '-' for x in t[2:-2].split()) + ']]' if t[:2] == '[[' else dec(t)[0] or '-' for t in b))
        (H / f'decryption_{L}.txt').write_text('\n'.join(o) + '\n', encoding='utf-8', newline='\n')
    if sys.argv[1:] == ['count']:
        o = ['Cipher words only. Percentages are cut, not rounded.']
        for L in LETTERS:
            n, ws = words(L)
            check(L, ws)
            (H / f'words_{L}.tsv').write_text('place\tword\tsigns\tkey_gives\tpublished_key_and_letter_rule\twith_published_code_words\n'
                                              + ''.join('\t'.join(x) + '\n' for x in ws), encoding='utf-8', newline='\n')
            N, a, b = len(ws), sum(x[4] == 'sure' for x in ws), sum(x[5] == 'sure' for x in ws)
            c = collections.Counter(x[5] for x in ws)
            o.append(f"1418,{L}: {n} signs, {N} cipher words; sure with the published key and the letter rule {pct(a, N)}; sure with the published code words too "
                     f"{pct(b, N)}; probable {c['probable']}, not understood {c['not understood']}")
            o += [f'    {x[5]}: {x[0]} {x[1]} <- {x[2]} = {x[3]}' for x in ws if x[5] != 'sure']
        (H / 'COUNT.txt').write_text('\n'.join(o) + '\n', encoding='utf-8', newline='\n')
        print('\n'.join(o))
