"""Shift every cipher letter back by one place in the 25-letter alphabet without j. Standard library only.

    python decode.py            writes key.tsv and decryption_1877-10-31.txt
    python decode.py --check    rebuilds and compares both files, replays the reading letter by letter, prints counts

Lines starting with # are comments. Text in { } (the bold heading) is kept as printed. The closing initial is shifted
like the text but left out of the counts, because it is not certain that it is in cipher."""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATE = '1877-10-31'
ALPHABET = 'abcdefghiklmnopqrstuvwxyz'
KEY = {c: ALPHABET[i - 1] for i, c in enumerate(ALPHABET)}


def lines(name):
    return [l for l in (H / name).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]


def shift(s):
    return ''.join(KEY[c] if c in KEY else KEY[c.lower()].upper() if c.lower() in KEY else c for c in s)


def decode(line):
    return ''.join(p if p.startswith('{') else shift(p) for p in re.split(r'(\{[^}]*\})', line))


def words(ls):
    """The words of the text: heading and closing initial left out, the word divided at the line end joined."""
    s = re.sub(r'\{[^}]*\}', ' ', '\n'.join(ls).replace('-\n', ''))
    return [w for w in re.findall(r'[A-Za-z]+', s) if len(w) > 1]


def build():
    out = '# Output of key.tsv (one place back, 25 letters, no j), not corrected. { } = heading as printed.\n'
    out += '\n'.join(decode(l) for l in lines(f'transcription_{DATE}.txt')) + '\n'
    key = 'cipher\tplain\n' + ''.join(f'{c}\t{KEY[c]}\n' for c in ALPHABET)
    return {'key.tsv': key, f'decryption_{DATE}.txt': out}


if __name__ == '__main__':
    files, bad = build(), False
    if '--check' not in sys.argv:
        for name, text in files.items():
            with open(H / name, 'w', encoding='utf-8', newline='\n') as f:
                f.write(text)
        sys.exit()
    for name, want in files.items():
        same = (H / name).read_text(encoding='utf-8') == want
        bad |= not same
        print(name, 'same' if same else 'DIFFERS')
    cipher, read = words(lines(f'transcription_{DATE}.txt')), words(lines(f'reading_{DATE}.md'))
    bad |= len(cipher) != len(read)
    for c, r in zip(cipher, read):
        print(f'{c:10}{shift(c):10}{r:10}', 'same' if shift(c) == r else 'DIFFERS')
    exact = sum(shift(c) == r for c, r in zip(cipher, read))
    pairs = [(shift(x), y) for c, r in zip(cipher, read) for x, y in zip(c, r)]
    print(f'{exact} of {len(cipher)} words, {sum(x == y for x, y in pairs)} of {len("".join(cipher))} letters, '
          f'{len(set("".join(cipher).lower()))} different cipher letters')
    sys.exit(bad or exact != len(cipher))
