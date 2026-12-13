"""KSV in Le Figaro, 16 July 1885 (catalogue 5918): reproduce the reading of Anxo (@jgs, issue #2052) from the printed letters.

Body = the 50 letters after the heading KSV (two printed lines, one run, no restart at the line break). Set aside letter 4
(b, unexplained), reverse each consecutive pair of the 49 retained letters (the last, single, letter stays), then subtract
1, 2, 1, 2, 1 (mod 26) over blocks of ten retained positions. Writes key.tsv and notices/5918/decryption.tsv when run with
--write; otherwise prints the plaintext and checks both files. Python 3, no other module.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OMIT = 4                                  # 1-based position of the unexplained letter (b)
SHIFTS = (1, 2, 1, 2, 1)                  # per block of ten retained positions
SPAN = re.compile('⟦([^⟦⟧]+)⟧')


def body():
    text = (HERE / 'notices/5918/transcription.txt').read_text(encoding='utf-8')
    return ''.join(SPAN.findall(text)).upper()


def rows():
    """One row per retained letter, in plain order: (plain index, cipher position, cipher letter, shift, plain letter)."""
    s = body()
    assert len(s) == 50 and s[OMIT - 1] == 'B'
    kept = [(i + 1, c) for i, c in enumerate(s) if i + 1 != OMIT]          # (cipher position, letter), 49 of them
    swapped = [kept[i ^ 1] if (i ^ 1) < len(kept) else kept[i] for i in range(len(kept))]   # pairs reversed, last stays
    out = []
    for q, (pos, c) in enumerate(swapped):
        sh = SHIFTS[q // 10]
        out.append((q + 1, pos, c, sh, chr(65 + (ord(c) - 65 - sh) % 26)))
    return out


def table():
    r = rows()
    head = 'plain_index\tcipher_position\tcipher_letter\tshift\tplain_letter'
    return [head] + ['\t'.join(map(str, x)) for x in r]


def decryption():
    lines = ['plain_index\tcipher_position\tcipher_letter\tkey_output']
    lines += [f'{q}\t{pos}\t{c}\t{p.lower()}' for q, pos, c, sh, p in rows()]
    return lines


if __name__ == '__main__':
    r = rows()
    plain = ''.join(x[4] for x in r)
    print(len(r), 'retained letters;', plain)
    # round trip: add the shifts back and reverse the pairs
    back = [chr(65 + (ord(x[4]) - 65 + x[3]) % 26) for x in r]
    unswapped = [back[i ^ 1] if (i ^ 1) < len(back) else back[i] for i in range(len(back))]
    assert ''.join(unswapped) == body()[:OMIT - 1] + body()[OMIT:]
    for name, lines in (('key.tsv', table()), ('notices/5918/decryption.tsv', decryption())):
        text = '\n'.join(lines) + '\n'
        if '--write' in sys.argv:
            (HERE / name).write_text(text, encoding='utf-8', newline='\n')
        elif (HERE / name).read_text(encoding='utf-8') != text:
            raise SystemExit(name + ' differs')
