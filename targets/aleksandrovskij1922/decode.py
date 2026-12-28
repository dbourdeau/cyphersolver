"""python decode.py : applies key.tsv to transcription.txt, writes decryption.txt, checks words.tsv and runs the neighbour test.
Each pair of figures is one letter. • = pair 00, [nn] = a pair with no value, (group) = not six clear figures, < > = clear text.
words.tsv: a word marked "ok" must stand letter for letter in the output; every other word is a hole."""
import pathlib, random, re
H = pathlib.Path(__file__).resolve().parent
key = {r.split('\t')[0]: r.split('\t')[1] for r in (H/'key.tsv').read_text(encoding='utf8').splitlines()[1:] if r}
grade = {r.split('\t')[0]: r.split('\t')[2] for r in (H/'key.tsv').read_text(encoding='utf8').splitlines()[1:] if r}
out = []; raw = ''; n = k = zero = b = 0
for line in (H/'transcription.txt').read_text(encoding='utf8').splitlines():
    if not line or line[0] == '#': continue
    row, rest = line.split('  ', 1); s = []
    for g in re.findall(r'<.*?>|\S+', rest):
        if re.fullmatch(r'\d{6}', g):
            P = [g[i:i+2] for i in (0, 2, 4)]
            n += 3; k += sum(p in key for p in P); zero += P.count('00'); b += sum(grade.get(p) == 'B' for p in P)
            s.append(''.join(key.get(p, '•' if p == '00' else f'[{p}]') for p in P))
        else: s.append(g if g[0] == '<' else f'({g})')
    out.append(row + '  ' + ' '.join(s)); raw += ''.join(x for x in s if x[0] != '<')
(H/'decryption.txt').write_text('# Unedited output of key.tsv. • = pair 00, [nn] = no value, (group) = not decoded, < > = clear text\n' + '\n'.join(out) + '\n', encoding='utf8', newline='\n')
W = [r.split('\t') for r in (H/'words.tsv').read_text(encoding='utf8').splitlines()[1:] if r]; i = 0
for w, state in W:
    if state == 'ok': j = raw.find(w.lower(), i); assert j >= 0, w; i = j + len(w)
ok = sum(s == 'ok' for _, s in W)
print(f'{n} pairs: {k} with a value ({b} by the bureau\'s own 12 values), {zero} times 00; {ok} of {len(W)} words = {100*ok/len(W):.1f}%')
def near(m):
    K = list(m); return sum(m[x] == m[y] and abs(int(x[0])-int(y[0])) + abs(int(x[1])-int(y[1])) == 1 for a, x in enumerate(K) for y in K[a+1:])
r = random.Random(1922); vs = list(key.values()); null = []
for _ in range(20000): r.shuffle(vs); null.append(near(dict(zip(key, vs))))
print(f'equal letters side by side in the ten by ten square: {near(key)}; letters dealt anew: mean {sum(null)/len(null):.1f}, most {max(null)} in 20000')
