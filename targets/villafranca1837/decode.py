"""Decode the Villafranca cipher sheet (catalogue 2422) with key.tsv; prints, writes nothing.

    python targets/villafranca1837/decode.py            # print both leaves
    python targets/villafranca1837/decode.py --check    # compare with decryption_v17.txt / decryption_v18.txt

Additive Vigenere over the writer's 27-unit Spanish alphabet: plaintext = (cipher - key) mod 27, the keyword running on
across line breaks and from one leaf to the next. View 17 starts at keyword phase 10; view 18 at phase 4, which is where
view 17's 366 units leave the keyword (10 + 366 = 376 = 4 mod 12).
"""
import pathlib, sys

HERE = pathlib.Path(__file__).parent
PHASE = {'v17': 10, 'v18': 4}


def load_key():
    alpha, word = {}, []
    for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or line.startswith('kind\t') or not line.strip():
            continue
        kind, a, b = line.split('\t')
        if kind == 'alphabet':
            alpha[a] = int(b)
        else:
            word.append(b)
    return alpha, [alpha[u] for u in word]


def units(name):
    rows = (HERE / f'transcription_{name}.txt').read_text(encoding='utf-8').splitlines()
    return [r.split() for r in rows if r.strip() and not r.startswith('#')]


def decode(name):
    alpha, key = load_key()
    inv = {v: k for k, v in alpha.items()}
    j, out = PHASE[name], []
    for row in units(name):
        s = ''
        for u in row:
            s += inv[(alpha[u] - key[j % len(key)]) % 27] if u in alpha else '?'
            j += 1
        out.append(s)
    return out


if __name__ == '__main__':
    ok = True
    for name in PHASE:
        got = decode(name)
        if '--check' in sys.argv:
            ref = [r for r in (HERE / f'decryption_{name}.txt').read_text(encoding='utf-8').splitlines()
                   if r.strip() and not r.startswith('#')]
            same = got == ref
            ok &= same
            print(name, 'units', sum(len(r) for r in units(name)), 'lines', len(got), 'match' if same else 'DIFFER')
        else:
            print('\n'.join(got), end='\n\n')
    sys.exit(0 if ok else 1)
