"""Nos. 728, 746, 747, 750, 751, 752 and the triplicate of 728: plaintext = (cipher - key) mod 25. Standard library only.
python letters_decode.py          writes letters_decryption.txt (the key's output, line by line, nothing corrected)
Marks in the output: + an extra sign, ? hidden by the margin, capital letter = the sign was changed at the photograph with the expected letter known."""
from pathlib import Path

H = Path(__file__).resolve().parent
A = 'abcdefghijklmnopqrstuvxyz'
KEYWORD = {'728': 'babilonico', '728t': 'babilonico'}


def rows():
    out = []
    for l in (H / 'letters_transcription.tsv').read_text(encoding='utf8').splitlines():
        if l.startswith('#') or l.startswith('letter\t'):
            continue
        out.append((l + '\t').split('\t')[:7])
    return out


def line(cipher, key, corrected):
    """[(sign, value, corrected?)]; value '+' for an extra sign, '?' for a hidden one."""
    changed = set()
    for c in filter(None, corrected.split(',')):
        pos, new = c.split(':')[0], c.split('>')[1]
        changed |= set(range(int(pos), int(pos) + max(1, len(new))))
    res = []
    for i, (s, k) in enumerate(zip(cipher, key), 1):
        v = '+' if k == '.' else '?' if s == '?' else A[(A.index(s) - A.index(k)) % 25]
        res.append((s, v, i in changed))
    return res


def letters():
    """{letter: [(image, line, [(sign, value, corrected?)])]}"""
    out = {}
    for n, im, r, _copy, c, k, x in rows():
        assert len(c) == len(k), (n, im, r)
        out.setdefault(n, []).append((im, r, line(c, k, x)))
    return out


if __name__ == '__main__':
    o = ['# Output of the key over letters_transcription.tsv, line by line, nothing corrected. ' + __doc__.strip().splitlines()[-1]]
    for n, ls in letters().items():
        o.append(f"\n## No. {n.replace('t', ', triplicate')} ({KEYWORD.get(n, 'amabilisimo').upper()})\n")
        o += [f"{im},{r}\t" + ''.join(v.upper() if x else v for _, v, x in l) for im, r, l in ls]
    (H / 'letters_decryption.txt').write_text('\n'.join(o) + '\n', encoding='utf8', newline='\n')
