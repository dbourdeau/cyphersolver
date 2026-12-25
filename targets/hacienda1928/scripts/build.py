"""Rebuild the alphabets of the five-alphabet cipher from the four cables, then write the decryptions,
key.tsv and validation.tsv, and print where each deciphered letter's cell comes from.

texts/<id>_runs.tsv gives, for each enciphered run, the cipher groups as transcribed and the clear letters
aligned with them. For 18534 the clear letters come from the office clear copy (image 4), for 8844 from the
clear text 88.8841; for 8848 and 8912 there is no clear copy and the clear letters are the words the
decryption gives (they were found from the cells of the other cables, see NOTES.md).

A cell (alphabet, clear letter -> cipher letter) is taken from the most frequent pairing; the sources are
kept, so that a cell seen only in 8848 or 8912 (no clear copy) is marked as resting on context alone.

    python scripts/build.py          # writes key.tsv, key.json, texts/*_decryption.txt, validation.tsv
"""
import pathlib
from collections import Counter, defaultdict

HERE = pathlib.Path(__file__).resolve().parent.parent
# cable, alphabets in turn, where the clear letters come from
MSG = [('18534', 'COPIR', 'clear copy 18534'), ('8844', 'RIXAP', 'clear text 8841'),
       ('8848', 'COPRA', 'context'), ('8912', 'SIPOH', 'context')]
CLEAR = ('clear copy 18534', 'clear text 8841')


def runs(m):
    out = []
    for line in (HERE / 'texts' / f'{m}_runs.tsv').read_text(encoding='utf8').splitlines():
        if line.startswith('#') or line.startswith('run\t'):
            continue
        n, groups, clear = line.split('\t')
        out.append((groups.split(), clear))
    return out


cnt = defaultdict(lambda: defaultdict(Counter))
srcs = defaultdict(lambda: defaultdict(lambda: defaultdict(set)))
for m, al, src in MSG:
    for groups, clear in runs(m):
        c = ''.join(groups)
        for i, ch in enumerate(clear[:len(c)]):
            if ch == '?':
                continue
            a = al[i % 5]
            cnt[a][ch][c[i]] += 1
            srcs[a][ch][c[i]].add(src)

key = {}
for a in cnt:
    key[a] = {}
    for p, cc in cnt[a].items():
        c, n = cc.most_common(1)[0]
        key[a][p] = (c, n, sum(cc.values()), sorted(srcs[a][p][c]))
inv = {a: {v[0]: (p, v[3]) for p, v in key[a].items()} for a in key}

rows = ['# Five mixed alphabets per cable, named by the indicator (E + five alphabet letters, e.g. ECOPIR = C, O, P, I, R).',
        '# One row per cell: alphabet, clear letter, cipher letter, times seen with that cipher letter, times the clear letter',
        '# was seen in that alphabet, and where the cell rests. "clear copy 18534" and "clear text 8841" are contemporary',
        '# clear texts; "context" means the cell is seen only in 8848 or 8912, which have no clear copy, and is unsure.',
        '# X is the third alphabet of 8844, whose indicator is on a sheet not found. Rebuilt by scripts/build.py.',
        'alphabet\tclear\tcipher\tseen\tof\tsource']
for a in sorted(key):
    for p in sorted(key[a]):
        c, n, t, s = key[a][p]
        rows.append(f'{a}\t{p}\t{c}\t{n}\t{t}\t{"; ".join(s)}')
(HERE / 'key.tsv').write_text('\n'.join(rows) + '\n', encoding='utf8', newline='\n')
import json
(HERE / 'key.json').write_text(json.dumps({f'{a}:{v[0]}': p.lower() for a in sorted(key) for p, v in sorted(key[a].items())}, indent=1) + '\n', encoding='utf8', newline='\n')

val = ['# model: es-modern', '# source: texts/*_runs.tsv and the rebuilt cells (key.tsv)',
       '# note: token = <alphabet>:<cipher letter>; five alphabets per cable, named by the indicator']
for m, al, src in MSG:
    share = Counter()
    R = runs(m)
    dec = {}
    for r, (groups, clear) in enumerate(R):
        c = ''.join(groups)
        d = ''
        for i, ch in enumerate(c):
            a = al[i % 5]
            hit = inv[a].get(ch)
            if not hit:
                d += '?'
                if i < len(clear):
                    share['no cell'] += 1
                continue
            p, s = hit
            ok = any(x in s for x in CLEAR)
            d += p.lower() if ok else p.lower() + '\u0323'   # dot below: cell rests on context only
            if i < len(clear):
                share['clear copy 18534' if 'clear copy 18534' in s else 'clear text 8841' if ok else 'context'] += 1
                val.append(f'{a}:{ch}\t{p.lower()}')
        # back into groups of the transcription
        out, k = [], 0
        for g in groups:
            n = len(g)
            seg = ''
            while n:
                seg += d[k]
                k += 1
                if k < len(d) and d[k] == '\u0323':
                    seg += d[k]
                    k += 1
                n -= 1
            out.append(seg)
        dec[r] = out
    # write the decryption: the transcription with each run's groups replaced
    t = (HERE / 'texts' / f'{m}_transcription.txt').read_text(encoding='utf8').splitlines()
    head = [l for l in t if l.startswith('#')]
    body = [l for l in t if not l.startswith('#')]
    flat = [g for r in range(len(R)) for g in R[r][0]]
    rep = [g for r in range(len(R)) for g in dec[r]]
    j = 0
    new = []
    for line in body:
        if line.startswith('--'):
            new.append(line)
            continue
        toks = line.split()
        for x, tok in enumerate(toks):
            if j < len(flat) and tok == flat[j]:
                toks[x] = rep[j]
                j += 1
        new.append(' '.join(toks))
    if j != len(flat):
        raise SystemExit(f'{m}: matched {j} of {len(flat)} groups')
    hd = [head[0], head[1], '# Key output, unedited: cipher groups deciphered with the rebuilt cells (lower case); a dot below a letter '
          'marks a cell seen only in 8848 or 8912 (no clear copy); ? = no cell. Clear words as typed (capitals).']
    (HERE / 'texts' / f'{m}_decryption.txt').write_text('\n'.join(hd + new) + '\n', encoding='utf8', newline='\n')
    tot = sum(share.values())
    print(m, tot, 'enciphered letters:', ', '.join(f'{k} {v} ({v / tot:.1%})' for k, v in share.most_common()))
(HERE / 'validation.tsv').write_text('\n'.join(val) + '\n', encoding='utf8', newline='\n')
print(len(val) - 3, 'validation letters')
