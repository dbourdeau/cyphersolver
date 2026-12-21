"""Replay of the single measure of timor1703 (standard library; run: python3 -I replay_timor.py).
Checks the frozen hashes (key K1, transcriptions, reference, validate.py), then runs validate.py,
the frozen script, on V.txt / V_ref.tsv with K1_key.tsv and prints coverage-free character
agreement and the 200 shuffled-key witnesses (seed 20261102). Expected: characters 0.940,
words 0.787, best witness 0.338, VALIDATED. This replays the measure of 2 Nov 2026; it is not a new one."""
import hashlib, os, runpy, sys
here = os.path.dirname(os.path.abspath(__file__))
FROZEN = {'K1_key.tsv': '67d166a97ad12f9078bff8095a2b08c851085d1e6642fbafcfc8599f751cc55c',
          'validate.py': '90f2039b4b4516e2d2a4d861d15f09fd44591f7c20041693e59c434dd3887ed6',
          'A.txt': '59758a30557a182986cc1a6d5493c20a9644e020daa828e73555eb6cf79d8fce',
          'V.txt': '22cad1dd27a1e4c882d9d1cdb5abcd5ccecf38a446a77cc933e5c70064ab3bf8',
          'A_clair.tsv': 'c29161d60de8df73c5e13d719e2111c7cab8664c45d831b4e9e3e1af066a7661',
          'V_ref.tsv': 'beffe68be1f85c9216e57b4d8325316a37277d09966009cd869a7d1459609035'}
bad = 0
for n, h in FROZEN.items():
    got = hashlib.sha256(open(os.path.join(here, n), 'rb').read()).hexdigest()
    print(n, 'OK' if got == h else 'DIFFERENT ' + got); bad += got != h
if bad: sys.exit('frozen file changed: the replay is not the original measure')
p = lambda n: os.path.join(here, n)
sys.argv = ['validate.py', p('K1_key.tsv'), p('V.txt'), p('V_ref.tsv')]
runpy.run_path(p('validate.py'), run_name='__main__')
