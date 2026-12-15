"""Re-run the frozen v1 test (both motono1874 and ogakirice) and check it against the stamped manifests.
1. Checks the SHA-256 of every shipped file listed in v1/freeze/MANIFEST_v1.sha256 (the two blind reader-B files
   are not shipped under their frozen names: their headers named local work folders; see transcription/).
2. Checks that MANIFEST_v1.sha256 is the file stamped in MANIFEST_v1.tsr (RFC 3161, DigiCert), if openssl is present.
3. Runs v1/scripts/layer_test.py in a temporary copy of v1/ and compares the full ranked outputs with the hashes
   in round2/MANIFEST_v2.sha256.
usage: python -I test/rerun_v1.py   (about 3 minutes)"""
import hashlib, pathlib, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
V1 = HERE / 'v1'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
ok = True
for l in (V1 / 'freeze' / 'MANIFEST_v1.sha256').read_text().splitlines():
    h, f = l.split('  ', 1); p = V1 / f
    if not p.exists(): print('not shipped:', f); continue
    good = sha(p) == h; ok &= good; print('ok ' if good else 'BAD', f)
if shutil.which('openssl'):
    r = subprocess.run(['openssl', 'ts', '-reply', '-in', str(V1 / 'freeze' / 'MANIFEST_v1.tsr'), '-text'], capture_output=True, text=True)
    imprint = ''.join(x.split('-', 1)[1].split('  ')[0] for x in r.stdout.split('Message data:')[1].split('\n')[1:3]).replace(' ', '').replace('-', '')
    t = [x for x in r.stdout.splitlines() if x.startswith('Time stamp:')]
    good = imprint == sha(V1 / 'freeze' / 'MANIFEST_v1.sha256'); ok &= good
    print('stamp', 'matches' if good else 'DOES NOT match', 'MANIFEST_v1.sha256;', t[0] if t else '')
want = {}
for l in (HERE / 'round2' / 'MANIFEST_v2.sha256').read_text().splitlines():
    h, f = l.split('  ', 1); want[f] = h
with tempfile.TemporaryDirectory() as td:
    wd = pathlib.Path(td) / 'v1'; shutil.copytree(V1, wd)
    subprocess.run([sys.executable, '-I', str(wd / 'scripts' / 'layer_test.py'), str(wd), 'run'], check=True, stdout=subprocess.DEVNULL)
    for f in ('results/A_ranked.tsv', 'results/B_ranked.tsv'):
        good = sha(wd / f) == want[f]; ok &= good; print('rerun', f, 'identical to the stamped result' if good else 'DIFFERS')
print('ALL OK' if ok else 'PROBLEMS FOUND'); sys.exit(0 if ok else 1)
