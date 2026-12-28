"""Portable copy of the first reader's two scripts, with the corrections made after the second reading.

    python scripts-portable/build_v2.py <new empty folder>

1. Applies ../keyx.py once, unchanged, to the figures the first reader took from the images, and compares the
   result with ../r982-r984-v2-frozen/first-reader/TRANSCRIPTION-NOUVELLE.tsv.
2. Applies the first reader's replacements to ../read/R98x_reading.md and compares the text with the frozen
   LECTURE-R98x-v2.md, then applies the corrections of ../read/CHANGEMENTS-2E.tsv and compares with ../read/R98x_v2.md.
Writes the two rebuilt texts in the folder given; never overwrites a file.
"""
import json, pathlib, re, sys
T = pathlib.Path(__file__).resolve().parents[1]
FZ = T / 'r982-r984-v2-frozen' / 'first-reader'
rd = lambda p: p.read_text(encoding='utf8')
flat = lambda s: '\n\n'.join(' '.join(p.split()) for p in s.strip().split('\n\n'))
body = lambda s: flat(s[s.index('## Reading') + 10:s.index('## Notes')])

# 1. key
src = rd(T / 'keyx.py').replace("json.load(open('../balbases1677/key.json',encoding='utf8'))", 'json.loads(KJ)')
ns = {'KJ': rd(T.parent / 'balbases1677' / 'key.json')}
exec(src, ns)
K, bad, n = ns['K'], 0, 0
for l in rd(FZ / 'TRANSCRIPTION-NOUVELLE.tsv').splitlines()[1:]:
    c = l.split('\t')
    # the looped s sign is not the key's sign of the same name: left without a value, as the first reader did
    dec = '-'.join('[§]' if q == '§' else '[' + q + ']' if K.get(q) is None else (K[q] or '·') for q in c[4].split())
    n += len(c[4].split())
    if dec != c[6]: bad += 1; print('key differs at', c[0], dec, c[6])
print(f'key applied to {n} groups: {bad} holes differ from the frozen table')

# 2. text
FIRST = {'R982': [
 ('[... 3] He visto', '{Siempre} he visto'), ('lo que [...] caminando acia', 'lo que iva encaminando acia'),
 ('[?habra] entendido, es', '{tendra} entendido, es'), ('corra [... 4] a la ultima', 'corra tan por la {posta} a la ultima'),
 ('lo que, aseguro a V.S.,', 'lo {qual} aseguro a V.S.,'), ('con los [...] nos falta', 'con los ‹95›s nos falta'),
 ('[... 4] el dolor', '{llevandosele} tras si el dolor'), ('y consideraciones de', 'y consideracion de'),
 ('por el [... 3]; con', 'por el ‹dul› de Burgomayne; con'), ('critico [... 2] el estado', 'critico que tiene el estado'),
 ('despues [?de] la', 'despues de la'), ('persistan en [... 4] de sus', 'persistan en el {incomveniente} de sus'),
 ('[?tenemos]', 'tenemos'), ('[al]eses', 'holandeses'),
 ('propias de [...] sino [... 2], porque', 'propias {del} {tiempo} sino {tambien}, porque'),
 ('cortes de [...], La Haya', 'cortes de ‹cop›, La Haya'), ('la [...] de estas manos, no', 'la {tratacion} de estas materias, no')],
'R984': [
 ('[?no] me atrevere', '{no} me atrevere'), ('aunque [135] que', 'aunque {parece} que'), ('su [138] en', 'su ‹138› en'),
 ('esa [113] echasen', 'esa ‹113› echasen'), ('[dun]s novedades', '{nuevas} novedades'), ('el [460] danes', 'el danes'),
 ('estos [cus]s', 'estos ‹cus›s'), ('que [?acabemos] con [...], en quanto', 'que aca {vimos} con {ociosidad}, en quanto'),
 ('y [90]r.', 'y {ajustar}.'), ('conde de [...] con', 'conde de {Epans} con'), ('[?hija]', '{hija}'),
 ('[?aqui], que pretestando', '{aqui}, pretestando'), ('[?trataba]', '{tratava}'), ('[?Arvor]', '{Arvor}'),
 ('[...] que de oy en ocho', '‹r es §› que oy en ocho')]}
SECOND = [l.split('\t') for l in rd(T / 'read' / 'CHANGEMENTS-2E.tsv').splitlines()[1:]]


def apply(b, pairs, who):
    for a, z in pairs:
        if b.count(a) != 1: sys.exit(f'{who}: {a!r} found {b.count(a)} times')
        b = b.replace(a, z)
    return b


if len(sys.argv) != 2: sys.exit(__doc__)
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
for r in FIRST:
    b = apply(body(rd(T / 'read' / f'{r}_reading.md')), FIRST[r], r)
    one = b == body(rd(FZ / f'LECTURE-{r}-v2.md'))
    b = apply(b, [(c[2], c[3]) for c in SECOND if c[1] == r], r + ' second')
    two = b == body(rd(T / 'read' / f'{r}_v2.md'))
    with open(out / f'{r}_rebuilt.txt', 'x', encoding='utf8') as f: f.write(b + '\n')
    print(f'{r}: first reader text {"identical" if one else "DIFFERENT"}; v2 text {"identical" if two else "DIFFERENT"}')
