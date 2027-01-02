"""From the numbers to the letters, with the two number tables and the headings of this folder.

    python decode.py              prints the mechanical text of every telegram (this is decryption.txt)
    python decode.py f0170_im030  one telegram

Rule. Key table: a number stands in a column 0-27 (key.tsv). The alphabet has 28 letters, a b c ch d e f g h i j k l ll
m n ñ o p q r s t u v x y z (positions 0-27). The heading "Clave D en 48" puts the letter D over the number 48:
setting = position(D) - column(48); every letter of the telegram = position (column + setting) mod 28."""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
AL = ['a', 'b', 'c', 'ch', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'll', 'm', 'n', 'ñ', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'x', 'y', 'z']


def tables():
    T = {'T1': {}, 'T2': {}}
    for l in (H / 'key.tsv').read_text(encoding='utf8').splitlines()[1:]:
        n, a, b = l.split('\t')
        if a: T['T1'][int(n)] = int(a)
        if b: T['T2'][int(n)] = int(b)
    return T


def telegrams():
    """-> [(id, heading, table, setting, body)]; the setting is worked out from the heading, except where none is printed."""
    T, out = tables(), []
    for b in re.split(r'^## ', (H / 'transcription.txt').read_text(encoding='utf8'), flags=re.M)[1:]:
        head, body = b.split('\n', 1)
        i, key, t = [x.strip() for x in head.split('|')[:3]]
        if key.startswith('none'):
            s = int(re.search(r'setting (\d+)', key)[1])
        else:
            L, n = key.split(' en ')
            s = (AL.index(L.lower()) - T[t][int(n)]) % 28
        out.append((i, key, t, s, body.strip()))
    return out


def runs(body):
    """Cipher passages: lists of numbers as written; clear text, in square brackets, divides them."""
    return [r for r in (re.findall(r'\d+\??', p) for p in re.split(r'\[[^\]]*\]', body)) if r]


def value(T, t, s, g):
    n = g.rstrip('?')
    return AL[(T[t][int(n)] + s) % 28] if len(n) == 2 and int(n) in T[t] else None


if __name__ == '__main__':
    T = tables()
    for i, key, t, s, body in telegrams():
        if len(sys.argv) > 1 and sys.argv[1] != i: continue
        print(f'## {i} | {key} | {t} | setting {s}')
        out = re.sub(r'\[[^\]]*\]|\d+\??|[^\[\]\d]+',
                     lambda m: m[0] if m[0][0] == '[' else (value(T, t, s, m[0]) or '_') if m[0][0].isdigit() else '', body)
        print(re.sub(r'(\[[^\]]*\])', r' \1 ', out).replace('  ', ' ').strip() + '\n')
