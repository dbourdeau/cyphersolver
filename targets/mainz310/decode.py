"""Apply key.tsv to transcription.txt and count what is read. Python standard library only.

    python decode.py           writes decryption.txt (the unedited output of the key)
    python decode.py --check   makes it again and compares; then compares reading.md with it word by word

A capital keeps its capital. A raised e (ᵉ) is e. [?word] in reading.md is a hole."""
import re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l)


def one(s):
    return ''.join(KEY[c] if c in KEY else KEY[c.lower()].upper() if c.lower() in KEY else c for c in s.replace('ᵉ', 'e'))


if __name__ == '__main__':
    L = (H / 'transcription.txt').read_text(encoding='utf-8').split('@ f. 1r\n')[1].splitlines()
    out = '# Output of the key, not corrected.\n\n@ f. 1r\n' + '\n'.join(map(one, L)) + '\n'
    f = H / 'decryption.txt'
    if '--check' not in sys.argv:
        f.write_text(out, encoding='utf-8', newline='\n'); sys.exit()
    bad = f.read_text(encoding='utf-8') != out
    print('decryption.txt', 'DIFFERS' if bad else 'same')
    a = one(' '.join(L)).split()
    r = re.findall(r'\[\?\w+\]|\w+', (H / 'reading.md').read_text(encoding='utf-8').split('## f. 1r')[1])
    holes = sum('[' in w for w in r); bad |= len(a) != len(r)
    for x, y in zip(a, r):
        if '[' not in y and x.lower() != y.lower(): bad = True; print('not marked:', x, y)
    print(f'all: {len(r)} words, {sum(map(len, a))} letters, {holes} holes, {(len(r) - holes) / len(r):.3f}')
    sys.exit(bad)
