"""Apply a key table (key.tsv: sign<TAB>value..., '-' a null) to sign rows (signs_*.txt) and write the
unedited key output, one line per row: nulls left out, {..} clear text kept, [..] gaps kept, a doubtful
sign (?) keeps its value followed by '?', a sign marked ! is a null by its place. Nothing is corrected.

    python r5464_f75r_decode.py key.tsv signs_r5464.txt [out.txt]
"""
import csv, re, sys


def read_key(path):
    with open(path, encoding='utf-8') as f:
        return {r['sign']: r['value'] for r in csv.DictReader(f, delimiter='\t', quoting=3)}


def rows(path):
    out = []
    for s in open(path, encoding='utf-8').read().splitlines():
        if s and s[0] != '#':
            n, rest = s.split(' ', 1)
            out.append((n, re.findall(r'\{[^}]*\}|\[[^\]]*\]|\S+', rest)))
    return out


def decode_row(tokens, key):
    out = []
    for t in tokens:
        if t[0] in '{[':
            out.append(' ' + (t if t[0] == '{' else '[..]') + ' '); continue
        doubt, null = t.endswith('?'), t.endswith('!')
        s = t.strip('<>').rstrip('?!')
        v = '-' if null else key[s]
        if v == '-':
            continue
        if ' ' in v or v[:1].isupper() or v[:1] == '[':
            v = ' ' + v + ' '
        out.append(v + ('?' if doubt else ''))
    return re.sub(r' +', ' ', ''.join(out)).strip()


def main(a):
    key = read_key(a[0])
    lines = [f'{n} {decode_row(t, key)}' for n, t in rows(a[1])]
    text = '\n'.join(lines) + '\n'
    if len(a) > 2:
        open(a[2], 'w', encoding='utf-8', newline='\n').write(text)
    else:
        sys.stdout.write(text)


if __name__ == '__main__':
    main(sys.argv[1:])
