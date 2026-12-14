"""Rerun every Babbi test and decode from repo paths, and compare with the stored outputs byte for byte.

Usage, from the repository root:
    python3 targets/babbi1555/rerun.py
    python3 targets/babbi1555/rerun.py --tsa-certs <folder with FreeTSA cacert.pem and tsa.crt>

What it does, without writing anything inside the repository:
1. copies targets/babbi1555/freeze/ to a temporary folder;
2. puts the repository's lang/lexicons/it.json.gz at scratch_upstream/lang/lexicons/it.json.gz there, which is
   where the frozen scripts look for it (the work folder held a scratch clone of upstream main, commit cb927a74;
   the file is byte-identical, and step 3 checks that);
3. checks every line of both frozen manifests (babbi/MANIFEST_babbi_freeze.txt, babbi/round2/MANIFEST_babbi_round2.txt);
4. with --tsa-certs, checks both FreeTSA tokens with openssl (query against reply, and reply against the manifest);
5. runs the round-1 build, the round-1 test, the round-1 decodes of the two bare pages, the round-2 build, the
   round-2 test and the round-2 decodes, and compares each output with the stored file.
The frozen files themselves are not changed (they are hashed). Written 28 Nov 2026 by an AI agent (Claude Opus 5.5).
"""
import hashlib, os, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
LEX = REPO / 'lang' / 'lexicons' / 'it.json.gz'


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def check_manifest(root, rel):
    bad = 0
    n = 0
    for line in (root / rel).read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        h, path = line.split(None, 1)
        n += 1
        p = root / path.strip()
        if not p.exists() or sha(p) != h:
            bad += 1
            print('  MISMATCH', path)
    print(f'{rel}: {n - bad} of {n} files match')
    return bad == 0


def run(root, args, out=None):
    r = subprocess.run([sys.executable, '-I'] + args, cwd=root, capture_output=True)
    if r.returncode:
        print(r.stderr.decode())
        raise SystemExit('script failed: ' + ' '.join(args))
    return r.stdout


def same(label, got, stored_path):
    want = Path(stored_path).read_bytes()
    ok = got == want
    print(('SAME     ' if ok else 'DIFFERENT'), label)
    return ok


def main():
    certs = None
    if '--tsa-certs' in sys.argv:
        certs = Path(sys.argv[sys.argv.index("--tsa-certs") + 1]).resolve()
    oks = []
    with tempfile.TemporaryDirectory() as td:
        w = Path(td) / 'work'
        shutil.copytree(HERE / 'freeze', w)
        stored = Path(td) / 'stored'
        shutil.copytree(HERE / 'freeze', stored)
        (w / 'scratch_upstream' / 'lang' / 'lexicons').mkdir(parents=True)
        shutil.copyfile(LEX, w / 'scratch_upstream' / 'lang' / 'lexicons' / 'it.json.gz')
        oks.append(check_manifest(w, 'babbi/MANIFEST_babbi_freeze.txt'))
        oks.append(check_manifest(w, 'babbi/round2/MANIFEST_babbi_round2.txt'))
        if certs:
            for tsq, tsr, man in [('babbi/freeze.tsq', 'babbi/freeze.tsr', 'babbi/MANIFEST_babbi_freeze.txt'),
                                  ('babbi/round2/freeze_round2.tsq', 'babbi/round2/freeze_round2.tsr',
                                   'babbi/round2/MANIFEST_babbi_round2.txt')]:
                for mode in (['-queryfile', tsq], ['-data', man]):
                    r = subprocess.run(['openssl', 'ts', '-verify', '-in', tsr] + mode +
                                       ['-CAfile', str(certs / 'cacert.pem'), '-untrusted', str(certs / 'tsa.crt')],
                                       cwd=w, capture_output=True, text=True)
                    print(tsr, mode[0], (r.stdout + r.stderr).strip().splitlines()[-1])
                    oks.append('Verification: OK' in r.stdout)
            r = subprocess.run(['openssl', 'ts', '-reply', '-in', 'babbi/freeze.tsr', '-text'], cwd=w,
                               capture_output=True, text=True)
            print('round 1 stamp:', [l for l in r.stdout.splitlines() if l.startswith('Time stamp')])
            r = subprocess.run(['openssl', 'ts', '-reply', '-in', 'babbi/round2/freeze_round2.tsr', '-text'], cwd=w,
                               capture_output=True, text=True)
            print('round 2 stamp:', [l for l in r.stdout.splitlines() if l.startswith('Time stamp')])
        # round 1
        run(w, ['scripts/babbi_build.py'])
        oks.append(same('round 1 build: babbi/table_frozen.json', (w / 'babbi/table_frozen.json').read_bytes(),
                        stored / 'babbi/table_frozen.json'))
        oks.append(same('round 1 test on 444 c. 127: babbi/step_test_444_127.txt',
                        run(w, ['scripts/babbi_test.py']), stored / 'babbi/step_test_444_127.txt'))
        bare = b''
        for p in ('S_445_386', 'S_402A_675'):
            bare += ('== ' + p + '\n').encode() + run(w, ['scripts/babbi_decode_bare.py', p])
        oks.append(same('round 1 decodes of 445 c. 386 and 402 A c. 675: babbi/decode_bare_frozen.txt', bare,
                        stored / 'babbi/decode_bare_frozen.txt'))
        # round 2
        run(w, ['babbi/round2/b2_build.py'])
        for f in ('babbi/round2/table_round2.json', 'babbi/round2/align_444_127.txt'):
            oks.append(same('round 2 build: ' + f, (w / f).read_bytes(), stored / f))
        oks.append(same('round 2 test on 444 c. 113: babbi/round2/step_test_444_113.txt',
                        run(w, ['babbi/round2/b2_test.py']), stored / 'babbi/round2/step_test_444_113.txt'))
        for p, f in (('S_445_386', 'babbi/round2/decode_445_386_round2.txt'),
                     ('S_402A_675', 'babbi/round2/decode_402A_675_round2.txt')):
            oks.append(same('round 2 decode: ' + f, run(w, ['babbi/round2/b2_decode.py', p]), stored / f))
    print('ALL SAME' if all(oks) else 'SOME CHECKS FAILED')
    return 0 if all(oks) else 1


if __name__ == '__main__':
    sys.exit(main())
