"""Decode the cipher words of R4334 and R4335.

Every cipher letter stands for the NEXT letter of the 23-letter Latin alphabet
(a b c d e f g h i k l m n o p q r s t u x y z; cipher z stands for a). The ligature æ is left as written.
In the output a decoded word stands between asterisks. (x|y) keeps a doubtful letter visible, both readings
decoded; [x] is a letter supplied where the page is blotted.

usage: python3 decode.py r4334_transcription.txt
"""
import sys

ALPHA = 'abcdefghiklmnopqrstuxyz'
PASS = set('æÆ-()[]| ')          # allowed inside a cipher word besides the 23 letters


def dec(ch):
    lo = ch.lower()
    p = ALPHA[(ALPHA.index(lo) + 1) % len(ALPHA)]
    return p.upper() if ch.isupper() else p


def main(path):
    inside = False                # inside a {cipher word}; a word may run over a line end
    words = letters = doubts = 0
    for line in open(path, encoding='utf8'):
        line = line.rstrip('\n')
        if line.startswith('#') or line.startswith('M '):
            continue
        num, _, body = line.partition(' ')
        out = []
        for ch in body:
            if ch == '{':
                inside = True
                words += 1
                out.append('*')
            elif ch == '}':
                inside = False
                out.append('*')
            elif inside:
                if ch.lower() in ALPHA:
                    letters += 1
                    out.append(dec(ch))
                else:
                    assert ch in PASS, f'line {num}: {ch!r} is not a letter of the cipher alphabet'
                    doubts += ch in '|['
                    out.append(ch)
            else:
                out.append(ch)
        assert not inside or body.rstrip().endswith('-'), f'line {num}: cipher word not closed'
        print(num, ''.join(out))
    print(f'# {words} cipher words, {letters} cipher letters, {doubts} doubtful or supplied letters', file=sys.stderr)


if __name__ == '__main__':
    main(sys.argv[1])
