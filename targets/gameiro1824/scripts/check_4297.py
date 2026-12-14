"""Cold check of 4297 (after the freeze; not a held-out test). Compares three transcriptions of the 30 cipher groups
of 4297 (the settled one in settled.py, C and H in transcription/check_4297/), decodes each with the frozen key_K0.json
unchanged, and lists, for every group, the K0 value and its number of agreeing pencil votes in 4298, or, where K0 has
no value, every occurrence of the sign outside 4297 with the letter the readings give it.
Run from this folder:  python3 check_4297.py"""
import json, collections, pathlib
import settled, reading
HERE = pathlib.Path(__file__).resolve().parent
K0 = json.loads((HERE / 'key_K0.json').read_text(encoding='utf-8'))
toks = lambda s: [t for t in s.split() if t not in (',', ';')]

def read_check(name):
    out = []
    for line in (HERE.parent / 'transcription' / 'check_4297' / name).read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if line.startswith(('L1', 'p1 L1')) and ':' in line:
            out += [t.replace('[', '').replace(']', '').split('{')[0] for t in toks(line.split(':', 1)[1])]
    return out

S = [t for _, s in settled.CIPHER['4297'] for t in toks(s)]
C = read_check('C_4297.txt')
H = read_check('H_4297.txt')
claimed = ''.join(reading.R['4297'][L] for L, _ in settled.CIPHER['4297'])
assert len(S) == len(C) == len(H) == len(claimed) == 30, (len(S), len(C), len(H), len(claimed))
agree = lambda a, b: sum(x == y for x, y in zip(a, b))
print(f'groups 30; settled-C {agree(S, C)}, settled-H {agree(S, H)}, C-H {agree(C, H)} identical groups')
for name, T in (('settled', S), ('C', C), ('H', H)):
    dec = ''.join(K0['key'].get(t, '_') for t in T)
    cov = sum(t in K0['key'] for t in T)
    ok = sum(K0['key'].get(t) == c for t, c in zip(T, claimed))
    print(f'{name:8} K0 decode {dec}  covered {cov}/30, agreeing with the reading {ok}/{cov}')
occ = collections.defaultdict(list)
for let, lines in settled.CIPHER.items():
    if let == '4297': continue
    for L, s in lines:
        for i, (sg, ch) in enumerate(zip(toks(s), reading.R[let][L])):
            occ[sg].append(f'{let} {L} g{i+1}={ch}')
print('group  sign     reading  K0  votes_4298  occurrences_outside_4297')
for i, (sg, ch) in enumerate(zip(C, claimed), 1):
    k = K0['key'].get(sg)
    v = sum(K0['votes'].get(sg, {}).values())
    tail = '' if k else '; '.join(occ[sg])
    print(f'{i:5}  {sg:8} {ch:7}  {k or "-":3} {v:10}  {len(occ[sg]):3} {tail}')
