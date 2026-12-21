"""Replay of the martelli-roma-1496 held-out measurement with the FROZEN lexicon (no glob over targets/).
python3 -I replay_frozen_lexicon.py [--compare-live]
Same key (cle64r/KEY.tsv), transcription (pass B + reductions R3, R4), coverage and 200 witnesses (seed 19122026) as measure2.py;
only the lexicon comes from ../lexicon/lexicon_20620.txt. measure2.py and lexmeasure.py are not modified."""
import sys, re, hashlib, importlib.util
from pathlib import Path
D = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('lm', D / 'scripts/lexmeasure.py'); lm = importlib.util.module_from_spec(spec); spec.loader.exec_module(lm)
lex = set((D / 'lexicon/lexicon_20620.txt').read_text(encoding='utf-8').split('\n')) - {''}
print('frozen lexicon', len(lex), lm.lex_sha(lex)[:8], 'file sha256', hashlib.sha256((D / 'lexicon/lexicon_20620.txt').read_bytes()).hexdigest()[:12])
key = {}
for l in (D / 'cle64r/KEY.tsv').read_text().splitlines():
    if l and not l.startswith('#'):
        k, v = l.split('\t')[:2]; key[k] = v
lines = [l for l in (D / 'transcription/c62r_passB.txt').read_text().splitlines() if re.match(r'L\d\d', l)]
red = lambda l: l[:4] + l[4:].replace('oo', 'Z').replace('q3', 'R')
HL = ('L12', 'L13', 'L14', 'L15')
for mode in ('gate', 'measure'):
    tok = lm.cipher_stream([red(l) for l in lines if (l[:3] in HL) == (mode == 'measure')])
    S = lm.coverage(lm.decode(tok, key), lex)
    if mode == 'gate':
        print('S_T = %.4f (gate >= 0.55)' % S)
    else:
        w = lm.witnesses(tok, key, lex)
        print('S_H = %.4f; witnesses: max %.4f mean %.4f' % (S, max(w), sum(w) / len(w)))
        print('SUCCESS' if (S >= 0.55 and S >= max(w) + 0.20) else 'FAILURE')
if '--compare-live' in sys.argv:
    live = lm.build_lexicon()
    print('live lexicon', len(live), lm.lex_sha(live)[:8], 'identical to frozen:', live == lex, '| only live:', len(live - lex), '| only frozen:', len(lex - live))
