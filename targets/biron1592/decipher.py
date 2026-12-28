"""Decipher Biron's figures with the 1592 key (key.md).

    python targets/biron1592/decipher.py <figures.txt>

figures.txt: one manuscript line per text line, numbers separated by spaces. Optional "L<page>.<n>:" prefix.
A number with a breve over it (a doubled letter) is written with a trailing "u" (20u = pp); a name or place code
with its mark is written "#" + number (#9); an unsure number may end in "?". Unknown or unread groups: "[?]".
"""
import sys, re

KEY = {}
for letter, nums in {
    'a': range(90, 100), 'b': (40, 41, 46), 'c': (42, 43, 47), 'd': (44, 45, 48), 'e': range(70, 80),
    'f': (60, 61, 62), 'g': (63, 64, 65), 'h': (66, 67, 68), 'i': range(50, 60), 'l': (80, 81, 82),
    'm': (83, 85, 86), 'n': (87, 88, 89), 'o': range(30, 40), 'p': (100, 101, 102), 'q': (103, 104, 105),
    'r': (106, 107, 108), 's': (109, 110, 111), 't': (112, 113, 114), 'u': range(20, 30), 'x': (115, 118),
    'y': (116, 119), 'z': (117, 120)}.items():
    for n in nums:
        KEY[n] = letter
DOUBLE = {}
for pair, (a, b) in zip('bb dd ff gg ll mm nn oo pp rr ss tt uu'.split(),
                        [(1, 12), (2, 13), (3, 14), (4, 15), (5, 16), (6, 17), (7, 18), (8, 19), (9, 20), (10, 21),
                         (11, 22), (23, 24), (25, 26)]):
    DOUBLE[a] = DOUBLE[b] = pair


def decode(tok):
    t = tok.rstrip('?')
    if t.startswith('#'):
        return '{' + t + '}'
    if t.endswith('u') and t[:-1].isdigit():
        return DOUBLE.get(int(t[:-1]), '[' + tok + ']')
    if t.isdigit():
        n = int(t)
        if n >= 121:
            return ''
        return KEY.get(n, '[' + tok + ']')
    return '[' + tok + ']'


def main(path):
    for line in open(path, encoding='utf8'):
        m = re.match(r'\s*(L\S+:)?\s*(.*)', line.rstrip('\n'))
        lab, body = m.group(1) or '', m.group(2)
        if not body or body.startswith('#!'):
            continue
        print(f'{lab:10} ' + ''.join(decode(t) for t in body.split()))


if __name__ == '__main__':
    main(sys.argv[1])
