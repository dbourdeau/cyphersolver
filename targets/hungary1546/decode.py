"""Decode: key.tsv over transcription.txt.

    python decode.py          # writes decryption.txt
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = {}
for _l in (HERE / 'key.tsv').read_text(encoding='utf8').splitlines():
    if _l and not _l.startswith('# ') and not _l.startswith('sign\t'):
        _c = _l.split('\t')
        KEY[_c[0]] = _c[1]


def value(sign):
    """The key's value; '' for a sign without meaning. The copyist's marks ? [ ] { } are dropped."""
    s = re.sub(r'[?\[\]{}]', '', sign)
    v = KEY['~'] if '~' in s and '~' in KEY else KEY[s]
    return '' if v == '-' else v


def texts():
    """-> {text: [(line, [(sign, value), ...]), ...]}"""
    out, cur = {}, None
    for l in (HERE / 'transcription.txt').read_text(encoding='utf8').splitlines():
        if l.startswith('## '):
            cur = out.setdefault(l[3:].strip(), [])
        elif l and not l.startswith('# '):
            n, s = l.split('\t')
            cur.append((n, [(x, value(x)) for x in s.split()]))
    return out


if __name__ == '__main__':
    out = ['# Key output, written by decode.py. Signs without meaning are left out.']
    for t, rows in texts().items():
        out += ['', '## ' + t] + [n + '\t' + '|'.join(v for _, v in r if v) for n, r in rows]
        print(t, sum(len(r) for _, r in rows), 'signs')
    (HERE / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf8', newline='\n')
