"""Replay of the single measure of penaranda1649 (standard library; run: python3 -I replay_penaranda1649.py).
1. Checks the hashes recorded before the measure (mesure-K2c/HASHES-avant-mesure.txt: key, scorer, held-out cipher and
   plain transcriptions) and the SHA-256 of PREREG-K2c.md, and that this hash is the imprint inside the DigiCert
   timestamp request (PREREG-K2c.tsq) and reply (PREREG-K2c.tsr). The TSA signature is checked with
   `openssl ts -verify -in PREREG-K2c.tsr -data PREREG-K2c.md -CAfile PREREG-K2c_DigiCertTrustedRootG4.pem`.
2. Runs the frozen scorer tools/k2c.py with the frozen key on the held-out letter, 200 controls, seed 20261208, and
   compares its output with mesure-K2c/MESURE-K2c.txt (expected: score 0.881, best control 0.487, PASS).
3. For information only (in sample, not a measure): the same key on the four training letters.
It replays the measure of 8 Dec 2026; it is not a new one."""
import contextlib, hashlib, io, os, runpy, sys
here = os.path.dirname(os.path.abspath(__file__)); p = lambda n: os.path.join(here, n)
where = {'T-0405-plain-epoque-HOLDOUT.txt': 'mesure-K2c/', 'T-0405-cipher-HOLDOUT.txt': 'mesure-K2c/',
         'K2c_penaranda1649_FROZEN.tsv': 'keys/', 'k2c.py': 'tools/'}
bad = 0
for line in open(p('mesure-K2c/HASHES-avant-mesure.txt'), encoding='utf-8'):
    q = line.split()
    if len(q) == 2 and len(q[0]) == 64:
        n = where[os.path.basename(q[1])] + os.path.basename(q[1])
        g = hashlib.sha256(open(p(n), 'rb').read()).hexdigest(); bad += g != q[0]
        print(n, 'OK' if g == q[0] else 'DIFFERENT ' + g)
h = hashlib.sha256(open(p('PREREG-K2c.md'), 'rb').read()).digest()
print('PREREG-K2c.md sha256', h.hex()[:16] + '...')
for n in ('PREREG-K2c.tsq', 'PREREG-K2c.tsr'):
    ok = h in open(p(n), 'rb').read(); print(n, 'contains that imprint:', ok); bad += not ok
if bad: sys.exit('a frozen file changed or an imprint is missing')
def run(args):
    buf = io.StringIO(); sys.argv = ['k2c.py', 'score'] + args
    with contextlib.redirect_stdout(buf): runpy.run_path(p('tools/k2c.py'), run_name='__main__')
    return buf.getvalue()
out = run([p('keys/K2c_penaranda1649_FROZEN.tsv'), p('mesure-K2c/T-0405-cipher-HOLDOUT.txt'), p('mesure-K2c/T-0405-plain-epoque-HOLDOUT.txt'), '--controls', '200', '--seed', '20261208'])
rec = ''.join(open(p('mesure-K2c/MESURE-K2c.txt'), encoding='utf-8').readlines()[1:-1])
print('\n'.join(out.strip().splitlines()[-3:])); same = out == rec
print('identical to mesure-K2c/MESURE-K2c.txt:', same)
for tag, c, pl in (('A 13 Nov 1649', 'T-A-1113-cipher.txt', 'T-A-1113-plain-epoque.txt'), ('B Nov 1649', 'T-B-11xx-cipher.txt', 'T-B-11xx-plain-epoque.txt'),
                   ('C 4 Dec 1649', 'T-C-1204-cipher.txt', 'T-C-1204-plain-epoque.txt'), ('D 1 Dec 1649 p.51', 'T-D-1201-cipher-p51.txt', 'T-D-1201-plain-epoque-p51.txt')):
    s = [l for l in run([p('keys/K2c_penaranda1649_FROZEN.tsv'), p('training/' + c), p('training/' + pl)]).splitlines() if l.startswith('score')][0]
    print('in sample, training letter', tag + ':', s)
sys.exit(0 if same else 1)
