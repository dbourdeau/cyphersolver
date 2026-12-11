#!/usr/bin/env python3
"""Checks behind the 6 Dec 2026 addition to gowna1920 (standard library only).

Run from the repository root:

    python3 targets/gowna1920/addition_2026-12-06/edges.py [WORDLIST]

It reads targets/gowna1920/transcription.tsv as filed and changes nothing.
WORDLIST is optional: a text file with one word to a line, used for the
keyword search. Without it that step is skipped.

What it prints:
  1. the letter counts of the two complete copies and their edge letters;
  2. where each surviving group of the damaged sheet falls if the message
     is 38 groups of five written six to a line;
  3. how far OENTH is from each ordinal of the month;
  4. which words of WORDLIST give the filed table.
"""
import datetime
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.dirname(HERE)
ROW = 'INTERVALBCDFGHKMOPQSUWXYZ'
KEY = dict(zip(ROW, ROW[::-1]))
MORSE = {'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
         'G': '--.', 'H': '....', 'I': '..', 'K': '-.-', 'L': '.-..', 'M': '--',
         'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...',
         'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
         'Z': '--..'}
ORDINALS = ['FIRST', 'SECOND', 'THIRD', 'FOURTH', 'FIFTH', 'SIXTH', 'SEVENTH',
            'EIGHTH', 'NINTH', 'TENTH', 'ELEVENTH', 'TWELFTH']


def rows():
    out = {}
    with open(os.path.join(TARGET, 'transcription.tsv'), encoding='utf-8') as f:
        for line in f.read().split('\n')[1:]:
            if '\t' in line:
                k, v = line.split('\t')[:2]
                out[k] = v
    return out


def joined(r, prefix):
    return ''.join(re.sub(r'[ |]', '', r[k]) for k in sorted(r) if k.startswith(prefix))


def plain(s):
    return ''.join(KEY.get(c, c) for c in s)


def distance(a, b):
    """Edit distance: one letter changed, added or dropped counts one."""
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def one_element(a, b):
    x, y = MORSE[a], MORSE[b]
    if len(x) == len(y):
        return sum(p != q for p, q in zip(x, y)) == 1
    s, l = (x, y) if len(x) < len(y) else (y, x)
    return len(s) + 1 == len(l) and any(l[:i] + l[i + 1:] == s for i in range(len(l)))


def fits(token, groups):
    """Fewest clashes for a surviving piece laid inside one group, and the
    groups that reach it. A piece of five letters is a whole group; a shorter
    piece may stand anywhere inside a group."""
    score = {}
    for gi, g in enumerate(groups):
        for off in range(0, 5 - len(token) + 1):
            clash = sum(c != '?' and g[off + k] != '?' and c != g[off + k]
                        for k, c in enumerate(token))
            score[gi] = min(score.get(gi, 9), clash)
    low = min(score.values())
    return low, [gi for gi, v in score.items() if v == low]


def table_of(word, j):
    w = word.upper()
    w = w.replace('J', '') if j == 'drop' else w.replace('J', 'I')
    seen = []
    for c in w:
        if c not in seen:
            seen.append(c)
    rest = [c for c in 'ABCDEFGHIKLMNOPQRSTUVWXYZ' if c not in seen]
    r = seen + rest
    return dict(zip(r, r[::-1])) if len(r) == 25 else None


def main():
    r = rows()
    lon, gra = joined(r, 'longford'), joined(r, 'granard')
    print('1. Counts, from transcription.tsv as filed')
    for name, s in (('Longford', lon), ('Granard', gra)):
        print(f'   {name}: {len(s)} places = {len(s) // 5} groups of five, rest {len(s) % 5};'
              f' opens {s[:3]} (table gives {plain(s[:3])}),'
              f' closes {s[-3:]} (table gives {plain(s[-3:])})')
    print(f'   first group: Longford {lon[:5]}, Granard {gra[:5]};'
          f' last group: Longford {lon[-5:]}, Granard {gra[-5:]}')

    print('2. The damaged sheet against 38 groups of five, six to a line')
    groups = [lon[i:i + 5] for i in range(0, len(lon), 5)]
    ok = only = total = 0
    for k in sorted(x for x in r if x.startswith('damaged')):
        line = int(k.split('.')[1])
        want = range(6 * (line - 1), min(6 * line, len(groups)))
        got = []
        for token in re.split(r'[ …]+', r[k]):
            token = token.strip()
            if len(token.replace('?', '')) < 2 or len(token) > 5:
                continue
            low, where = fits(token, groups)
            total += 1
            here = [g for g in where if g in want]
            ok += bool(here)
            only += bool(here) and len(where) == 1
            got.append(token + '=' + ('g%d' % (here[0] + 1) if here else
                       'elsewhere(g%d)' % (where[0] + 1)) +
                       ('' if len(where) == 1 else '*') +
                       (f'[{low} clash]' if low else ''))
        print(f'   line {line} (groups {want[0] + 1}-{want[-1] + 1}): ' + ' '.join(got))
    print(f'   {ok} of {total} surviving pieces fit best on the line this layout gives them;'
          f' {only} of them fit nowhere else as well (* marks a piece that fits'
          f' equally well in another group)')

    print('3. The day word: OENTH against the ordinals')
    for o in sorted(ORDINALS, key=lambda o: distance('OENTH', o)):
        print(f'   {o}: {distance("OENTH", o)}')
    cx = KEY['T']
    print(f'   TENTH needs cipher {cx} where both copies have B;'
          f' Morse {cx} {MORSE[cx]}, B {MORSE["B"]};'
          f' one element apart: {one_element(cx, "B")}')
    near = [c for c in sorted(MORSE) if c != 'B' and one_element('B', c)]
    print('   letters one Morse element from B, and the word each would give: ' +
          ', '.join(f'{c}={KEY[c]}ENTH' for c in near))
    names = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')
    print('   weekdays in May 1920 (A69 dates the fire "9th or 10th"; the telegram is of the 12th): ' +
          ', '.join(f'{d} {names[datetime.date(1920, 5, d).weekday()]}' for d in (9, 10, 12)))

    print('4. Keyword')
    t = table_of('CUMBERLAND', 'drop')
    print('   Sharkey\'s example rebuilt the same way: CUMBERLANDFGH / ' +
          ''.join(t[c] for c in 'CUMBERLANDFGH') + ' (printed: ZYXWVTSQPOKIH)')
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding='utf-8', errors='ignore') as f:
            words = sorted({w.strip().upper() for w in f if w.strip().isalpha()})
        hits = [w for w in words if any(table_of(w, j) == KEY for j in ('drop', 'i'))]
        print(f'   {len(words)} words tried; those that give the filed table: ' + ', '.join(hits))
        print('   of these, without a repeated letter: ' +
              ', '.join(w for w in hits if len(set(w)) == len(w)))
    else:
        print('   no word list given; search skipped')


if __name__ == '__main__':
    main()
