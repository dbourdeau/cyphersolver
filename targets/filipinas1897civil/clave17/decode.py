"""From the numbers to the letters for the telegrams of this folder.

    python decode.py   prints the mechanical text (this is decryption.txt)

key.tsv: one letter for every number (heading "M en 17"); 24 stands for u and v."""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
KEY = {int(l.split('\t')[0]): l.split('\t')[1] for l in (H / 'key.tsv').read_text(encoding='utf8').splitlines()[1:]}


def telegrams():
    out = []
    for b in re.split(r'^## ', (H / 'transcription.txt').read_text(encoding='utf8'), flags=re.M)[1:]:
        head, body = b.split('\n', 1)
        i, key, t = [x.strip() for x in head.split('|')[:3]]
        out.append((i, key, t, 0, body.strip()))
    return out


def runs(body): return [r for r in (re.findall(r'\d+\??', p) for p in re.split(r'\[[^\]]*\]', body)) if r]


def value(t, s, g):
    n = int(g.rstrip('?'))
    return KEY.get(n)


if __name__ == '__main__':
    for i, key, t, s, body in telegrams():
        print(f'## {i} | {key} | {t}')
        out = re.sub(r'\[[^\]]*\]|\d+\??|[^\[\]\d]+',
                     lambda m: m[0] if m[0][0] == '[' else (value(t, s, m[0]) or '_') if m[0][0].isdigit() else '', body)
        print(re.sub(r'(\[[^\]]*\])', r' \1 ', out).replace('  ', ' ').strip() + '\n')
