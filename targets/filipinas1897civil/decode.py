"""From the numbers to the letters for the telegrams of this folder.

    python decode.py              prints the mechanical text of every telegram (this is decryption.txt)
    python decode.py f8662_im936  one telegram

disk   38 numbers stand in a ring in the order 1, 2 ... 21, 38, 37 ... 22. A second ring carries the letters; its steps
       from the letter a are in key_disk.tsv. Heading "Clave 23": the number 23 stands three steps before the letter a.
       Heading "Clave Q en 22": the letter Q stands over the number 22.
M17    key_m17.tsv, one letter for every number.
1888   key_1888.tsv, letters for the telegram of 8 March 1888; for that of 7 March every letter moves on four places in
       the alphabet a b c d e f g h i j k l ll m n ñ o p q r s t u v x y z."""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
RING = list(range(1, 22)) + list(range(38, 21, -1))
AL88 = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'll', 'm', 'n', 'ñ', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'x', 'y', 'z']


def tsv(f): return [l.split('\t') for l in (H / f).read_text(encoding='utf8').splitlines()[1:]]


STEP = {int(a): b for a, b, *_ in tsv('key_disk.tsv')}
POS = {n: i for i, n in enumerate(RING)}
M17 = {int(a): b for a, b, *_ in tsv('key_m17.tsv')}
K88 = {int(a): b for a, b, *_ in tsv('key_1888.tsv')}


def start(heading):
    """place of the letter a on the ring"""
    f = re.search(r'setting (\d+)', heading)
    if f: return int(f[1])
    f = re.search(r'(\d+) found', heading)
    if f: return (POS[int(f[1])] + 3) % 38
    if ' en ' in heading:
        L, n = heading.split(' en ')
        return (POS[int(n)] - {v: k for k, v in STEP.items()}[L.lower()]) % 38
    return (POS[int(heading)] + 3) % 38


def telegrams():
    out = []
    for b in re.split(r'^## ', (H / 'transcription.txt').read_text(encoding='utf8'), flags=re.M)[1:]:
        head, body = b.split('\n', 1)
        i, key, t = [x.strip() for x in head.split('|')[:3]]
        out.append((i, key, t, start(key) if t == 'disk' else 4 if '7 March' in head else 0, body.strip()))
    return out


def runs(body): return [r for r in (re.findall(r'\d+\??', p) for p in re.split(r'\[[^\]]*\]', body)) if r]


def value(t, s, g):
    n = int(g.rstrip('?'))
    if t == 'disk': return STEP.get((POS[n] - s) % 38) if n in POS else None
    if t == 'M17': return M17.get(n)
    return AL88[(AL88.index(K88[n]) + s) % 27] if n in K88 else None


if __name__ == '__main__':
    for i, key, t, s, body in telegrams():
        if len(sys.argv) > 1 and sys.argv[1] != i: continue
        print(f'## {i} | {key} | {t}')
        out = re.sub(r'\[[^\]]*\]|\d+\??|[^\[\]\d]+',
                     lambda m: m[0] if m[0][0] == '[' else (value(t, s, m[0]) or '_') if m[0][0].isdigit() else '', body)
        print(re.sub(r'(\[[^\]]*\])', r' \1 ', out).replace('  ', ' ').strip() + '\n')
