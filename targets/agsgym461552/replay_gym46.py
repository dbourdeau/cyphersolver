"""Replay of the single pre-registered measure of agsgym461552 (standard library; python3 -I replay_gym46.py).
Checks the frozen hashes listed in prereg/PREREG-GYM46.sha256 (plan, key K5, held-out transcription,
reference, scoring script) and, unless --hashes-only, runs the frozen prereg/score_atlas.py on K5.tsv,
HELDOUT_195-196_ARB.txt and REF_200-203.txt (pure Python, about 2.5 minutes: 400 shuffled keys).
Expected last lines: score=0.858, intra-class witnesses max 0.536, verdict VALIDE (gap +0.322, off-key 5.0%).
It replays the measure of 3-4 Dec 2026; it is not a new one. The RFC 3161 token PREREG-GYM46.md.tsr
(freetsa.org, 2026-12-03 23:03:44 GMT) can be checked with openssl ts -verify and the freetsa CA certificate (not included)."""
import hashlib, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); d = os.path.join(here, 'prereg')
bad = 0
for l in open(os.path.join(d, 'PREREG-GYM46.sha256'), encoding='utf-8'):
    h, n = l.split()
    g = hashlib.sha256(open(os.path.join(d, n), 'rb').read()).hexdigest()
    print(n, 'OK' if g == h else 'DIFFERENT ' + g); bad += g != h
if bad: sys.exit('frozen file changed: the replay is not the original measure')
if '--hashes-only' in sys.argv: sys.exit(0)
r = subprocess.run([sys.executable, '-I', 'score_atlas.py', 'K5.tsv', 'HELDOUT_195-196_ARB.txt', 'REF_200-203.txt'],
                   cwd=d, capture_output=True, text=True)
for l in r.stdout.splitlines():
    if not l.startswith(('DECODE', 'REF')): print(l[:220])
sys.exit(r.returncode)
