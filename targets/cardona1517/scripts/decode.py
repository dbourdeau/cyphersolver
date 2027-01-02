"""Apply key.tsv to transcription/*.txt and write decryption/*.txt, one manuscript line per line, nothing corrected.

Signs give small letters, groups give CAPITALS; (p) probable, (d) doubtful, {xyz} a group with no value, {blot} a blot.
Ornaments give nothing. "no / ño" and the like: the first value is printed.  python scripts/decode.py
"""
import pathlib
H = pathlib.Path(__file__).resolve().parent.parent
KEY = {}
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l[:1] == '#' or l.startswith('kind\t'): continue
    kind, code, _, value, cls, _ = l.split('\t')
    KEY[code] = (kind, '' if value == '(no value)' else None if value == '?' else value.split(' / ')[0], cls)


def lines(block):
    for l in (H / 'transcription' / f'{block}.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#': yield l.split()[0], l.split()[1:]


def text(tokens):
    out, run = [], False
    for t in tokens:
        if t == '??': out.append('{blot}'); run = False; continue
        kind, v, cls = KEY[t]
        if v == '': run = False; continue
        mark = {'probable': '(p)', 'doubtful': '(d)'}.get(cls, '')
        if kind == 'sign':
            if run: out[-1] += v
            else: out.append(v)
            run = True
        else:
            out.append('{%s}' % t if v is None else v.upper().replace(' ', '_') + mark); run = False
    return ' '.join(out)


if __name__ == '__main__':
    for b in 'abcd':
        s = '\n'.join(f'{n} {text(t)}' for n, t in lines(b))
        (H / 'decryption' / f'{b}.txt').write_bytes((f'# key.tsv over transcription/{b}.txt, written by scripts/decode.py. Signs in small letters, groups in capitals, (p) probable, (d) doubtful, {{}} no value.\n' + s + '\n').encode('utf-8'))
