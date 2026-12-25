"""Collate the blind copy of 25 Dec 2026 with the first copy (transcription_<id>.txt), group by group, for the five
telegrams added on 24-25 Dec 2026: 9919-06, 9919-15, 9919-25, 9922-37 and 11652-07.

The first copy was made by the agent that then decoded these telegrams and knew the key. The blind copy (the files
beside this script, README.txt) was made from the Memórica PDFs at 300 dpi by an AI agent with no access to the
repository, the key or the readings. Those files are not edited; the two remarks of the copyist that bear on a
figure are applied below as written (FIX).

Rule (as servin1923, PROTOCOL "two copies"): a cipher word is sure only if it was sure in the first count and every
one of its number groups is the same in both copies and doubted in neither. A group that differs, that one copy
lacks, or that either copy doubts makes its word a hole. Nothing is settled by a look at the image. Where the blind
reading gives sense with the frozen key and the first copy does not, it is recorded and decoded, but the word stays a
hole because the copies do not agree.

python3 -I collate.py        print the comparison, the words that become holes and the strict counts
"""
import pathlib, re, sys

H = pathlib.Path(__file__).resolve().parent
T = H.parent.parent
KEY = {l.split('\t')[0]: l.split('\t')[1] for l in (T / 'key.tsv').read_text(encoding='utf-8').splitlines()
       if l[:1].isdigit()}

COPIES = {'9919-06': '9919-p9', '9919-15': '9919-p21-22', '9919-25': '9919-p32-33', '9922-37': '9922-p37',
          '11652-07': '11652-p7'}
# The copyist's remarks in brackets that bear on a figure (README.txt and the files): applied as written.
FIX = {('9919-p21-22', '17'): [(' 41. ', ' 41?. ')]}     # "41 written without a point; 4. 1? not excluded"
# Groups the first copy itself lists under "Doubts:" in its header: (context of consecutive groups, offset).
FIRST_DOUBTS = {
    '9919-06': [([24, 89, 9], 1),          # line 6 fourth number 89 or 87
                ([17, 1, 27, 50], 0),      # line 6 the number after "muy" 17 or 19
                ([13, 42, 68], 1)],        # line 7 sixth number 42 written over
    '9919-15': [([17, 41, 29], 1),         # f. 15 "41" (could be 4 1)
                ([13, 21, 36], 1)],        # f. 16 "21" (could be 27)
    '9919-25': [([11, 10, 46, 76], 1),     # line 1 "10" before 46 (10 or 90)
                ([53, 19, 26], 1), ([45, 19, 68], 1),          # 19 or 11, line 4
                ([2, 19, 4, 33], 1),                          # 19 or 11, line 11
                ([42, 19, 87], 1), ([36, 19, 10, 45], 1)],    # 19 or 11, line 12
    '9922-37': [([48, 13, 10], 0)],        # line 2 first number 48 (or 18)
    '11652-07': [([10, 2, 29, 36], 1), ([10, 2, 29, 36], 2)],  # "2.29" written close: 2 29 or 229
}
# Words of the first count, in order: gloss:groups; '?' = already a hole in the first count; '!' = a word the
# reading supplies with no group under it (a hole by the read bar, found in this recount).
WORDS = {
    '9919-06': 'villa:4 de:2 ?Méndez:7 que:3 Amador:6 ocupó:5 aquel:5 punto:5 con:3 cien:4 caballos:7 destacara:9 '
               '?fuerza:6 competente:10 ?que:3 ?haga:4 ?ruda:4 ?persecución:11 revoltosos:10',
    '9919-15': 'Cpo:3 ?Piedras:7 Negras:6 el:2 gefe:4 ?es:2 de:2 toda:4 confianza:9 Cpo:3 '
               'sólo:4 que:3 por:3 el:2 ?retraso:7 en:2 pagas:5 está:4 en:2 mal:3 estado:6 '
               'aviso:5 al:2 Coronel:7 Nuncio:6 gefe:4 de:2 Piedras:7 Negras:6 para:4 que:3 ?esté:4 alerta:6 '
               'Monroy:6 y:1 otros:5 gefes:5 y:1 oficiales:9 se:2 dirigen:7 al:2 interior:8 ?resto:6 y:1 Amador:6 '
               'llamarán:7 la:2 ?atención:7 espedicionando:14 ?Linares:7 con:3 trescientos:11 hombres:7 '
               'los:3 fondos:6 que:3 vienen:6 obligará:8 !á:0 esperar:7 algunos:7 días:4 para:4 movilizar:9 '
               'tropas:6 destacarlas:11 de:2 Linares:7 reforzándolas:13 movimientos:11 tropas:6 '
               'á:1 quedar:6 sin:3 acción:6 pagando:7 ?suministraciones:16 ?recibe:6 y:1 así:3 seguir:6 viviendo:8 '
               'con:3 ?puntualidad:11 recursos:8 y:1 descanse:8 el:2 gobierno:8 seguro:6 de:2 destrucción:11 '
               'revoltosos:10',
    '9919-25': '?[stain]:9 fuerzas:7 en:2 ?persecución:11 ?revoltosos:10 pasaron:7 el:2 Bravo:5 no:2 se:2 hacen:5 '
               '?sentir:6 veinte:6 leguas:6 á:1 ?Linares:6 ocupar:6 ?Sierra:4 y:1 ?obligar:7 á:1 Pedro:5 '
               'Martínez:8 cumplir:7 sus:3 ?compromisos:10 ?gobierno:8 ?una:3 ?vez:3 salte:5 este:4 fantasmón:9',
    '9922-37': '?Escobedo:8 y:1 los:3 que:3 lo:2 acompañan:9',
    '11652-07': 'treinta:7 y:1 dos:3 caballos:7 inservibles:11 los:3 cien:4 ?caballos:7',
}
FLOOR = lambda n, h: n < 40 and h <= max(2, 0.05 * n)


def first(t):
    """Groups of the first copy, in order: list of [value, doubted]."""
    s = '\n'.join(l for l in (T / f'transcription_{t}.txt').read_text(encoding='utf-8').splitlines()
                  if not l.startswith('#'))
    s = s.replace('[?5]', ' ?5 ').replace('[?]', ' ?? ')
    s = re.sub(r'\[[^\]]*\]', ' ', s, flags=re.S)
    s = re.sub(r'^[^\[\]]*\]', ' ', s)          # a clear passage opened on an earlier line
    out = []
    for tok in s.split():
        if re.fullmatch(r'\d+', tok): out.append([tok, False])
        elif tok in ('?5', '??'): out.append([tok, True])
    vals = [int(v) if v.isdigit() else -1 for v, _ in out]
    for ctx, k in FIRST_DOUBTS.get(t, []):
        hits = [i for i in range(len(vals)) if vals[i:i + len(ctx)] == ctx]
        assert len(hits) == 1, (t, ctx, hits)
        out[hits[0] + k][1] = True
    return out


def blind(t):
    """Groups of the blind copy: list of (value, doubted, alternative, where)."""
    q = COPIES[t]; out = []
    for l in (H / f'{q}.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'L(\d+):(.*)', l)
        if not m: continue
        ln, b = m.groups()
        for a, z in FIX.get((q, ln), []): assert a in b, (q, ln, a); b = b.replace(a, z)
        b = re.sub(r'\[[^\]]*\]', ' ', b)          # the copyist's remarks
        b = re.sub(r'\(\d\)', ' ', b)               # the call mark "(1)"
        b = re.sub(r'fecha \d+\.', ' ', b)           # clear text: "fecha 3."
        for tok in re.findall(r'\d+(?:/\d+)?\??', b):
            alt = tok.rstrip('?').split('/')
            out.append((alt[0], tok.endswith('?') or len(alt) > 1, alt[1] if len(alt) > 1 else '', f'{q} L{ln}'))
    return out


def align(a, b):
    """Needleman-Wunsch on group values; returns pairs (i or None, j or None)."""
    n, m = len(a), len(b)
    S = [[0] * (m + 1) for _ in range(n + 1)]; P = [[None] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): S[i][0] = -2 * i; P[i][0] = 'u'
    for j in range(1, m + 1): S[0][j] = -2 * j; P[0][j] = 'l'
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            x, y = a[i - 1][0], b[j - 1][0]
            d = S[i - 1][j - 1] + (3 if x == y else (0 if x.startswith('?') else -1))
            u, l = S[i - 1][j] - 2, S[i][j - 1] - 2
            S[i][j], P[i][j] = max((d, 'd'), (u, 'u'), (l, 'l'))
    i, j, out = n, m, []
    while i or j:
        p = P[i][j]
        if p == 'd': out.append((i - 1, j - 1)); i -= 1; j -= 1
        elif p == 'u': out.append((i - 1, None)); i -= 1
        else: out.append((None, j - 1)); j -= 1
    return out[::-1]


def dec(vals):
    return ''.join(KEY.get(v, f'<{v}>') for v in vals)


def main():
    tot = dict(compared=0, same=0, differ=0, doubted=0, missing=0, extra=0)
    words_tot = [0, 0, 0]
    for t in WORDS:
        a, b = first(t), blind(t)
        pairs = align(a, b)
        st = dict(compared=0, same=0, differ=0, doubted=0, missing=0, extra=0)
        bad = {}            # first-copy index -> reason
        partner = {}
        for i, j in pairs:
            if i is None:
                st['extra'] += 1; print(f'  {t}: extra group in the blind copy, {b[j][0]} ({b[j][3]})'); continue
            if j is None:
                st['missing'] += 1; bad[i] = f'{a[i][0]} not in the blind copy'; continue
            partner[i] = j; st['compared'] += 1
            (x, dx), (y, dy, alt, w) = a[i], b[j][:4]
            if x != y:
                st['differ'] += 1; bad[i] = f'differs: first {x}{"?" if dx else ""}, blind {y}{"/" + alt if alt else ""}{"?" if dy else ""} ({w})'
            elif dx or dy:
                st['doubted'] += 1; bad[i] = f'doubted: first {x}{"?" if dx else ""}, blind {y}{"/" + alt if alt else ""}{"?" if dy else ""} ({w})'
            else:
                st['same'] += 1
        for k in tot: tot[k] += st[k]
        print(f'== {t} ({COPIES[t]}): compared {st["compared"]}, same {st["same"]}, differ {st["differ"]}, '
              f'doubted {st["doubted"]}, missing in blind {st["missing"]}, extra in blind {st["extra"]}')
        spec = [(w.split(':')[0], int(w.split(':')[1])) for w in WORDS[t].split()]
        assert sum(n for _, n in spec) == len(a), (t, sum(n for _, n in spec), len(a))
        pos = 0; n_first = n_strict = 0
        for g, n in spec:
            idx = list(range(pos, pos + n)); pos += n
            was_sure = g[0] not in '?!'
            reasons = [bad[i] for i in idx if i in bad]
            fv = [a[i][0] for i in idx]
            bv = [b[partner[i]][0] if i in partner else '-' for i in idx]
            sure = was_sure and n > 0 and not reasons
            n_first += was_sure; n_strict += sure
            if g[0] == '!':
                print(f'  hole (supplied, no group under it): {g[1:]}')
            elif was_sure and not sure:
                print(f'  hole: {g}  <- ' + '; '.join(reasons))
                if fv != bv: print(f'       first {dec(fv)}  blind {dec(bv)}')
            elif not was_sure and reasons:
                line = f'  already a hole: {g[1:]}  <- ' + '; '.join(reasons)
                print(line)
                if fv != bv: print(f'       first {dec(fv)}  blind {dec(bv)}')
        nw = len(spec); h = nw - n_strict
        words_tot[0] += nw; words_tot[1] += n_first; words_tot[2] += n_strict
        cls = 'read (95 %)' if n_strict / nw >= 0.95 else ('read (short-text floor)' if FLOOR(nw, h) else 'read in part')
        print(f'  words: {nw}; sure in the first count {n_first}; sure by the two-copy rule {n_strict} '
              f'({n_strict / nw:.3f}), holes {h}: {cls}')
    print(f'== total: compared {tot["compared"]}, same {tot["same"]}, differ {tot["differ"]}, doubted {tot["doubted"]}, '
          f'missing in blind {tot["missing"]}, extra in blind {tot["extra"]}')
    print(f'== words of the five: {words_tot[0]}; first count {words_tot[1]}; two-copy rule {words_tot[2]}')


if __name__ == '__main__':
    main()
