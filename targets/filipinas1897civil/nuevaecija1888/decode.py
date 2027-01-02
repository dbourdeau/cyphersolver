"""From the numbers to the letters for the telegrams of this folder.

    python decode.py   prints the mechanical text (this is decryption.txt)

key.tsv: letters for the telegram of 8 March 1888; for that of 7 March every letter moves on four places in the alphabet
a b c d e f g h i j k l ll m n ñ o p q r s t u v x y z."""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
AL = 'a b c d e f g h i j k l ll m n ñ o p q r s t u v x y z'.split()
KEY = {int(l.split('\t')[0]): l.split('\t')[1] for l in (H / 'key.tsv').read_text(encoding='utf8').splitlines()[1:]}


def telegrams():
    out = []
    for b in re.split(r'^## ', (H / 'transcription.txt').read_text(encoding='utf8'), flags=re.M)[1:]:
        head, body = b.split('\n', 1)
        i, key, t = [x.strip() for x in head.split('|')[:3]]
        out.append((i, key, t, 4 if '7 March' in head else 0, body.strip()))
    return out


def runs(body): return [r for r in (re.findall(r'\d+\??', p) for p in re.split(r'\[[^\]]*\]', body)) if r]


def value(t, s, g):
    n = int(g.rstrip('?'))
    return AL[(AL.index(KEY[n]) + s) % 27] if n in KEY else None


if __name__ == '__main__':
    for i, key, t, s, body in telegrams():
        print(f'## {i} | {key} | {t}')
        out = re.sub(r'\[[^\]]*\]|\d+\??|[^\[\]\d]+',
                     lambda m: m[0] if m[0][0] == '[' else (value(t, s, m[0]) or '_') if m[0][0].isdigit() else '', body)
        print(re.sub(r'(\[[^\]]*\])', r' \1 ', out).replace('  ', ' ').strip() + '\n')
