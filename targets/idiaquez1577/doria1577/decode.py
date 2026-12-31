#!/usr/bin/env python3
"""Three letters of Juan Andrea Doria to Philip II, Genoa, September 1577: the Genoa 1577 table. Standard library only.
python decode.py          writes decryption_137.txt, _138, _139: key.tsv over the transcription, sign by sign, nothing corrected
python decode.py count    also sets every cipher word (segmentation_NNN.txt) against that output, checks that the reading has the same words and
                          the same holes, writes words_NNN.tsv and COUNT.txt and prints the count
Status in key.tsv: P = published before (this repository or issue #5492, not marked "?" there); A = added in this folder; A1 = added in this folder and
seen at one place only; T = tentative; U = not read. A word is sure when its letters all come from P, A or A1 values and give the word; u = v, i = j = y,
a double letter counts as a single one."""
import collections
import re
import sys
import unicodedata
from pathlib import Path

H = Path(__file__).resolve().parent
LETTERS = ('137', '138', '139')
CANCEL = '²³⁴†'
_rows = [l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]]
KEY = {k: {r[1]: (r[2], r[4]) for r in _rows if r[0] == k} for k in ('vowel', 'base', 'mark', 'above', 'word')}


def dec(t):
    """Value of a sign ('' = cancelled, '?' = no value) and the statuses of the key entries it uses."""
    t = t.replace('?', '')
    if t[-1] in CANCEL:
        return '', set()
    if t.endswith('~'):
        return t[:-1], {'P'}
    for s in sorted(KEY['word'], key=len, reverse=True):
        if t.startswith(s):
            v, st = KEY['word'][s]
            r = t[len(s):]
            if not re.fullmatch(r'[+°]?[_^]?|[.]', r) or (r == '.' and s[-1] != 'x') or (s.isdigit() and r[:1] not in ('', '+')):
                continue
            if r[:1] == '+':
                v = re.sub('o$', 'a', v)
            if '_' in r:
                v += 'es' if v[-1] == 'r' else 's'
            return v.rstrip('-'), {st}
    m = re.fullmatch(r"(\.?\d+|[A-Za-z])(=?)([+.@°|]?)([\^_v'`:]*)", t)
    if not m:
        raise KeyError(t)
    b, bar, mark, up = m.groups()
    v, st = KEY['vowel'][b] if b in KEY['vowel'] else KEY['base'][b]
    if bar:
        v = v.replace('r', 'l')
    if ':' in up:
        v += v
    v += KEY['mark'][mark][0] if mark else ''
    return v + ''.join(KEY['above'][c][0] for c in up if c != ':'), {st}


def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalnum())
    return re.sub(r'(.)\1+', r'\1', s.replace('v', 'u').replace('j', 'i').replace('y', 'i'))


def lines(f):
    return [l.split(None, 1) for l in (H / f).read_text(encoding='utf-8').splitlines() if l.strip() and l[0] != '#']


def words(letter):
    """[(place, word, signs, what the key gives, class)] in the order of the cipher."""
    flat = [(n, i + 1, t) for n, b in lines(f'transcription_{letter}.txt') for i, t in enumerate(re.sub(r'\{[^}]*\}', '', b).split())]
    out, p = [], 0
    for w in re.sub(r'\{[^}]*\}', ' / ', ' '.join(b for _, b in lines(f'segmentation_{letter}.txt'))).split(' / '):
        w = w.strip(' /')
        if not w:
            continue
        r, s = w.split('=', 1)
        s, flag = s.split(), ''
        if r[0] in '?!#':
            flag, r = r[0], r[1:]
        if [x[2] for x in flat[p:p + len(s)]] != s:
            sys.exit(f'{letter} {flat[p]}: the segmentation has other signs: {w}')
        n, i, _ = flat[p]
        p += len(s)
        d = [dec(t) for t in s]
        txt, st = ''.join(x for x, _ in d), set().union(*(y for _, y in d))
        if flag:
            c = {'?': 'probable', '!': 'restored', '#': 'not read'}[flag]
        elif norm(txt) != norm(r) or st & {'T', 'U'}:
            sys.exit(f'{letter} {n}.{i} {r}: the key gives {txt}; needs a mark')
        else:
            c = 'sure, added at one place' if 'A1' in st else 'sure, added' if 'A' in st else 'sure, published'
        out.append((f'{n}.{i}', r, ' '.join(s), txt, c))
    assert p == len(flat)
    return len(flat), out


def reading_words(letter):
    "the cipher words (bold) of reading_NNN.md, with their marks; [+word] is not in the cipher"
    t = (H / f'reading_{letter}.md').read_text(encoding='utf-8').split('\n## ')[1]
    t = ' '.join(re.findall(r'\*\*(.+?)\*\*', t, re.S))
    return [w for w in re.findall(r'\[[^\]]*\]|V\.Md\.|\w+', t) if not w.startswith('[+')]


def check(letter, ws):
    rd = reading_words(letter)
    want = [(pl, {'probable': '[?%s]', 'restored': '[%s]', 'not read': '[ti]'}.get(c, '%s').replace('%s', x)) for pl, w, _, _, c in ws for x in w.split('_')]
    for (pl, f), r in zip(want, rd):
        if norm(f) != norm(r) or (f[0] == '[') != (r[0] == '[') or (f[:2] == '[?') != (r[:2] == '[?'):
            sys.exit(f'{letter} {pl}: reading has {r}, segmentation {f}')
    if len(rd) != len(want):
        sys.exit(f'{letter}: {len(rd)} words in the reading, {len(want)} in the segmentation')


if __name__ == '__main__':
    for L in LETTERS:
        o = [f'# EST,LEG,1410,{L}: output of key.tsv over transcription_{L}.txt, sign by sign, nothing corrected. {{clear text}}; - = cancelled sign; ? = no value.']
        for n, b in lines(f'transcription_{L}.txt'):
            o.append(n + '\t' + ' '.join(t if t[0] == '{' else dec(t)[0] or '-' for t in re.findall(r'\{[^}]*\}|\S+', b)))
        (H / f'decryption_{L}.txt').write_text('\n'.join(o) + '\n', encoding='utf-8', newline='\n')
    if sys.argv[1:] == ['count']:
        o, tot = [], collections.Counter()
        for L in LETTERS:
            n, ws = words(L)
            check(L, ws)
            (H / f'words_{L}.tsv').write_text('place\tword\tsigns\tkey_gives\tclass\n' + ''.join('\t'.join(x) + '\n' for x in ws), encoding='utf-8', newline='\n')
            c = collections.Counter(x[4] for x in ws)
            tot += c

            def line(name, c, signs=''):
                N, p, a, a1 = sum(c.values()), c['sure, published'], c['sure, added'], c['sure, added at one place']
                return (f'{name}: {signs}{N} cipher words; sure with the values published before {p} ({p / N:.1%}); sure with the values added here too {p + a + a1} '
                        f'({(p + a + a1) / N:.1%}); the same without the values added from one place {p + a} ({(p + a) / N:.1%}); '
                        f"probable {c['probable']}, restored {c['restored']}, not read {c['not read']}")
            o.append(line('1410,' + L, c, f'{n} signs, '))
            o += [f'    {x[4]}: {x[0]} {x[1]} <- {x[2]} = {x[3]}' for x in ws if not x[4].startswith('sure')]
            for k in ('sure, added', 'sure, added at one place'):
                o.append(f'    {k}: ' + ', '.join(f'{x[1]} {x[0]}' for x in ws if x[4] == k))
        o.append(line('all three', tot))
        (H / 'COUNT.txt').write_text('\n'.join(o) + '\n', encoding='utf-8', newline='\n')
        print('\n'.join(o))
