"""Decode the letters of 1650 and 1653: key.tsv over transcription.txt and transcription_copies.txt.

    python decode.py          # writes decryption.txt, one line of cipher per line
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = {}
for _l in (HERE / 'key.tsv').read_text(encoding='utf8').splitlines():
    if _l and _l[0] != '#' and not _l.startswith('sign\t'):
        _c = _l.split('\t')
        KEY[_c[0]] = _c[1]


def clean(sign):
    """The sign without the copyist's marks: [ ] broken, ~ copied by the sense, ? doubtful, a point after a number."""
    return re.sub(r'[\[\]~?]', '', sign).rstrip('.')


def value(sign):
    """The key's value; '' for a sign without meaning, None where the value is open (? in key.tsv)."""
    v = KEY[clean(sign)]
    return '' if v == '-' else None if '?' in v else v


def texts(name='transcription.txt'):
    """-> {text: [(line, [(sign, value), ...]), ...]}. The secretary's bars and the words in clear are left out."""
    out, cur = {}, None
    for l in (HERE / name).read_text(encoding='utf8').splitlines():
        if l.startswith('## '):
            cur = out.setdefault(l[3:].strip(), [])
        elif l and l[0] != '#':
            n, s = l.split('\t')
            cur.append((n, [(x, value(x)) for x in s.split()
                            if x not in ('/', '.') and not re.fullmatch(r'\[[^\W\d]+\]', x)]))
    return out


if __name__ == '__main__':
    out = ['# Key output, written by decode.py. A sign with no value is in < >; | parts the signs.']
    for name in ('transcription.txt', 'transcription_copies.txt'):
        for t, rows in texts(name).items():
            out += ['', '## ' + t] + [n + '\t' + '|'.join(f'<{clean(s)}>' if v is None else v for s, v in r if v != '') for n, r in rows]
            print(t, sum(len(r) for _, r in rows), 'signs')
    (HERE / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf8', newline='\n')
