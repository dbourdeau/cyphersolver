"""python decode.py : applies key.tsv to the five transcriptions and writes decryption_<text>.txt; then checks words.tsv.
In a group abcdef the pairs are (b-a)(c-f) and (d-a)(e-f), each figure modulo 10 (rule of the Polish bureau, 664/3 p. 53).
[nn] is a pair with no value; (group) is a group that is not six clear figures. words.tsv: a word marked "ok" must stand
letter for letter in the output; every other word is a hole."""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
T = ['radio599', 'radio835', 'wire_0925', 'radio1453', 'radio49']
key = {r.split('\t')[0]: r.split('\t')[1] for r in (H/'key.tsv').read_text(encoding='utf8').splitlines()[1:] if r}
def pairs(g):
    a, b, c, d, e, f = map(int, g)
    return f'{(b-a) % 10}{(c-f) % 10}', f'{(d-a) % 10}{(e-f) % 10}'
def groups(t):
    return [l.split() for l in (H/f'{t}.txt').read_text(encoding='utf8').splitlines() if l and l[0] not in '#[']
if __name__ == '__main__':
    words = [r.split('\t') for r in (H/'words.tsv').read_text(encoding='utf8').splitlines()[1:] if r]
    for t in T:
        n = k = 0; out = []
        for line in groups(t):
            s = ''
            for g in line:
                if not re.fullmatch(r'\d{6}', g): s += f'({g})'; continue
                for p in pairs(g): n += 1; k += p in key; s += key.get(p, f'[{p}]')
            out.append(s)
        (H/f'decryption_{t}.txt').write_text('# Unedited output of key.tsv, one line per strip. [nn] = no value, (group) = not decoded\n' + '\n'.join(out) + '\n', encoding='utf8', newline='\n')
        raw = ''.join(out); i = 0; W = [w for w in words if w[0] == t]
        for w in W:
            if w[2] == 'ok':
                j = raw.find(w[1].lower(), i); assert j >= 0, w; i = j + len(w[1])
        ok = sum(w[2] == 'ok' for w in W)
        print(f'{t}: {sum(map(len, groups(t)))} groups, {k} of {n} pairs have a value; {ok} of {len(W)} words = {100*ok/len(W):.1f}%' if W else (t, k, n))
