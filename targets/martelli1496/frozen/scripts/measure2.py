"""Mesure UNIQUE martelli-roma-1496 sur H = L12-L15 (Avenant 2). python3 -I measure2.py [gate|measure]
Transcription passe B + réductions R3 (oo -> Z) et R4 (q3 -> R), appliquées à toutes les lignes.
Clé cle64r/KEY.tsv. Lexique et coverage : lexmeasure.py (inchangés). 200 témoins, graine 19122026."""
import sys, re, importlib.util
from pathlib import Path
D = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('lm', D / 'scripts/lexmeasure.py'); lm = importlib.util.module_from_spec(spec); spec.loader.exec_module(lm)
key = {}
for l in (D / 'cle64r/KEY.tsv').read_text().splitlines():
    if l and not l.startswith('#'):
        k, v = l.split('\t')[:2]; key[k] = v
lines = [l for l in (D / 'transcription/c62r_passB.txt').read_text().splitlines() if re.match(r'L\d\d', l)]
red = lambda l: l[:4] + l[4:].replace('oo', 'Z').replace('q3', 'R')
HL = ('L12', 'L13', 'L14', 'L15')
mode = sys.argv[1]
part = [red(l) for l in lines if (l[:3] in HL) == (mode == 'measure')]
tok = lm.cipher_stream(part)
lex = lm.build_lexicon(); print('lexicon', len(lex), lm.lex_sha(lex)[:8], 'signs', len(tok))
s = lm.decode(tok, key); S = lm.coverage(s, lex)
print('S_%s = %.4f' % ('H' if mode == 'measure' else 'T', S))
if mode == 'measure':
    w = lm.witnesses(tok, key, lex)
    mx = max(w); mean = sum(w) / len(w)
    print('temoins: max %.4f moyenne %.4f' % (mx, mean))
    print('SUCCES' if (S >= 0.55 and S >= mx + 0.20) else 'ECHEC')
    print('decodage H:', s)
