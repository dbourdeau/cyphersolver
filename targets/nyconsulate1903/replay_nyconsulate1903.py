"""Replay of the single measure of nyconsulate1903 (standard library; run: python3 -I replay_nyconsulate1903.py).
1. Checks the files hashed before the measure (mesure530/PREREG.sha256, blind/ transcriptions, reference, scorer)
   and the two result files (mesure530/RESULT.sha256).
2. Checks that SHA-512 of PREREG.sha256 is the imprint inside the freetsa.org request (PREREG.tsq) and reply
   (PREREG.tsr); it does not verify the TSA signature (that needs the TSA certificate: openssl ts -verify).
3. Runs the frozen scorer on the frozen reference and the key entries read from the key book and compares the
   output with score_out.txt (score 0.889 = 16/18, best of 200 witnesses 0.222).
It replays the measure of 4 Dec 2026; it is not a new one."""
import contextlib, hashlib, io, os, runpy, sys
here = os.path.dirname(os.path.abspath(__file__)); p = lambda n: os.path.join(here, n)
bad = 0
for manifest in ('mesure530/PREREG.sha256', 'mesure530/RESULT.sha256'):
    for line in open(p(manifest), encoding='utf-8'):
        if not line.strip(): continue
        h, n = line.split(None, 1); n = n.strip()
        g = hashlib.sha256(open(p(n), 'rb').read()).hexdigest()
        print(manifest.split('/')[1], n, 'OK' if g == h else 'DIFFERENT ' + g); bad += g != h
if bad: sys.exit('a frozen file changed: the replay is not the original measure')
imp = hashlib.sha512(open(p('mesure530/PREREG.sha256'), 'rb').read()).digest()
for n in ('mesure530/PREREG.tsq', 'mesure530/PREREG.tsr'):
    ok = imp in open(p(n), 'rb').read(); print(n, 'contains the SHA-512 imprint of PREREG.sha256:', ok); bad += not ok
if bad: sys.exit('timestamp imprint mismatch')
buf = io.StringIO()
sys.argv = ['score.py', p('mesure530/reference_R.tsv'), p('mesure530/lookup.tsv')]
with contextlib.redirect_stdout(buf): runpy.run_path(p('mesure530/score.py'), run_name='__main__')
same = buf.getvalue() == open(p('mesure530/score_out.txt'), encoding='utf-8').read()
print(buf.getvalue().strip().splitlines()[-2]); print(buf.getvalue().strip().splitlines()[-1])
print('identical to mesure530/score_out.txt:', same)
sys.exit(0 if same else 1)
