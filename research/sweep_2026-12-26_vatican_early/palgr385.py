"""Pal. gr. 385 f. 114v, foot: my sign names, in the order written, and the values that read.

Three pieces: a long line, and at its right end two single words, one above the other.
Sign names describe the shape: M3 = m with a tail and a left leg, m3 = the same without the left leg,
CM3 = m3 with a curl before it, 3 = a 3 without a loop, 9 = the same with a closed loop, C3 = c joined to 3,
7^ = the 7 sign with a small n and a grave above, M3< = M3 with < above, M3- = M3 with a bar above.
"""
LINE = ['CM3', 'm3', '3', 'i', '3', '-', 'M3', 'c', 'h', '7^', 'd', 'u', '-', 'd', '-', ',',
        'i', 'h', '-', 'c', 'u', '9', 'n', 'M3<', '7^', '7', '9', 'i', '-', 'd', '-']
UPPER = ['=', 'Z', 'm3', '9', 'n', 'M3-']
LOWER = ['c', 'h', '7', 'c', 'Z', 'c', 'C3', 'i', '-']
KEY = {'m3': 'η', 'i': 'ι', '-': 'α', 'M3': 'μ', 'c': 'ε', 'h': 'ν', '7': 'τ', 'd': 'δ', 'u': 'υ', '9': 'ρ', 'n': 'ω',
       '=': 'π', 'Z': 'λ', 'C3': 'χ', '7^': 'τ(ὴν)', 'M3<': 'μ(εν)', 'M3-': 'μ(α)', ',': ' '}

if __name__ == '__main__':
    for name, s in (('line', LINE), ('upper word', UPPER), ('lower word', LOWER)):
        print(f'{name:11}', ' '.join(KEY.get(x, '?') for x in s))
    signs = [x for x in LINE + UPPER + LOWER if x != ',']
    unread = [x for x in signs if x not in KEY]
    print(len(signs), 'signs,', len(set(signs)), 'different,', len(unread), 'without a value:', sorted(set(unread)))
