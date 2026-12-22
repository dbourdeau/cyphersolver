"""Replay the three stamped tests of 20 Dec 2026 exactly as frozen. The frozen scripts expect the working layout
<dir>/abba/, <dir>/k4test/ and <dir>/wt/targets/qingwu1909; this builds it in a temporary folder (the target is linked,
or copied where links are not allowed), checks every file against its manifest, runs each test and compares the result with the stored JSON.
Run from anywhere: python3 -X utf8 -I replay.py"""
import hashlib, json, os, shutil, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); TGT = os.path.abspath(os.path.join(H, '..', '..'))
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
ok = True
with tempfile.TemporaryDirectory() as q:
    os.makedirs(os.path.join(q, 'wt', 'targets')); LINK = os.path.join(q, 'wt', 'targets', 'qingwu1909')
    try: os.symlink(TGT, LINK)
    except (OSError, NotImplementedError): shutil.copytree(TGT, LINK)      # Windows without the symlink privilege
    shutil.copytree(os.path.join(H, 'abba'), os.path.join(q, 'abba'))
    shutil.copytree(os.path.join(H, 'k4b_k5'), os.path.join(q, 'k4test'))
    for d, man in (('abba', 'MANIFEST.sha256'), ('k4test', 'MANIFEST.sha256'), ('k4test', 'MANIFEST_K5.sha256')):
        for line in open(os.path.join(q, d, man)):
            h, f = line.split()
            good = sha(os.path.join(q, d, f)) == h; ok &= good
            print(('ok   ' if good else 'FAIL ') + d + '/' + f)
    for d, script, res in (('abba', 'abba_test.py', 'abba_result.json'), ('k4test', 'k4b_test.py', 'k4b_result.json'),
                           ('k4test', 'k5_test.py', 'k5_result.json')):
        stored = json.load(open(os.path.join(H, 'abba' if d == 'abba' else 'k4b_k5', res)))
        subprocess.run([sys.executable, '-X', 'utf8', '-I', os.path.join(q, d, script)], check=True, capture_output=True)
        new = json.load(open(os.path.join(q, d, res)))
        same = new == stored; ok &= same
        print(('same ' if same else 'DIFF ') + script, json.dumps(new.get('primary_K3', new))[:160])
    r = subprocess.run([sys.executable, '-X', 'utf8', '-I', os.path.join(q, 'k4test', 'k5_hits.py')], capture_output=True, text=True)
    print('post-hoc (not registered), k5_hits.py:', r.stdout.strip().splitlines()[-1])
print('ALL OK' if ok else 'PROBLEM')
