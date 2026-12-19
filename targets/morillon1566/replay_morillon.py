"""Replay of the single measure M01 of morillon1566 (standard library; run: python3 -I replay_morillon.py).
Checks the frozen hashes, runs the frozen measure_m01.py (key K0 on the held-out sheet Ms 92 v126,
200 shuffled keys, seed 1566), compares its output with MESURE-H-M01.json and decodes the three
passages without a contemporary gloss (decode_m02.py). Expected: coverage 0.9813, characters 0.8614,
best witness 0.1881, valid. It replays the measure of 4 Nov 2026; it is not a new one."""
import contextlib, hashlib, io, os, runpy, sys
here = os.path.dirname(os.path.abspath(__file__)); p = lambda n: os.path.join(here, n)
FROZEN = {'K0-chiffres-morillon.tsv': '75f173853e2c8df9412402455dbb1af5b55cfdf11c8ae35c5593699be51ce15f',
          'H-v126-chiffre.txt': '8d5b5ed2fd8c2b1441c3f8cc61287480b93f779788e8bd2e275fc9ced7f5e7ad',
          'H-v126-glose.txt': 'b7fe94fa40db493218fb958423cef1cb846b4c8abc8c8cd35ceb8f17d14ff1ea',
          'measure_m01.py': '31d00df46f66c11ce4931280bbcdd690a280dea9e4232ff53d587fdaff04eeff',
          'MESURE-H-M01.json': 'c8296a18600abe8eab3c9a42c40859247800a9682b03758d88e9182122560421',
          'M02-nonglose-chiffre.txt': '806bac7cbbbaf8d8a26a0ade03d19b1eeeed1a491096bdcc983ac485510935a7',
          'decode_m02.py': '71b94fba134757501d576f109f3b5bf9bb9da010c3ed00400fae52269284f2da'}
bad = 0
for n, h in FROZEN.items():
    g = hashlib.sha256(open(p(n), 'rb').read()).hexdigest()
    print(n, 'OK' if g == h else 'DIFFERENT ' + g); bad += g != h
if bad: sys.exit('frozen file changed: the replay is not the original measure')
buf = io.StringIO()
sys.argv = ['measure_m01.py', p('K0-chiffres-morillon.tsv'), p('H-v126-chiffre.txt'), p('H-v126-glose.txt')]
with contextlib.redirect_stdout(buf): runpy.run_path(p('measure_m01.py'), run_name='__main__')
same = buf.getvalue() == open(p('MESURE-H-M01.json'), encoding='utf-8').read()
import json; r = json.loads(buf.getvalue())
print('tokens', r['n_jetons'], 'coverage', r['couverture_K0'], 'characters', r['accord_car'], 'best witness', r['temoin_max'], 'valid', r['valide'])
print('identical to MESURE-H-M01.json:', same)
sys.argv = ['decode_m02.py', p('K0-chiffres-morillon.tsv'), p('M02-nonglose-chiffre.txt')]
runpy.run_path(p('decode_m02.py'), run_name='__main__')
