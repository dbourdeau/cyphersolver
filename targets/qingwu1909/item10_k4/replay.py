"""Rerun the item-10 collation and the K4 held-out test in the layout the frozen scripts were written for.

Usage: python3 -I replay.py      (from targets/qingwu1909/item10_k4/)

The frozen scripts (scripts/collate.py, scripts/k4test.py; hashes in freeze/K4_MANIFEST.sha256) name their inputs by
working paths (work/, freeze/, settled/, ../upstream/targets/qingwu1909/). This script copies the files into a
temporary tree with that layout, runs the alignment (../scripts/nwalign2.py, unchanged), the collation and the test,
and compares the outputs with results/. The frozen files are not changed.
"""
import hashlib, shutil, subprocess, sys, tempfile
from pathlib import Path

H = Path(__file__).resolve().parent
T = H.parent


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    tmp = Path(tempfile.mkdtemp(prefix='qingwu_item10_'))
    q = tmp / 'qing'
    for d in ('work', 'freeze', 'settled', 'scripts'):
        (q / d).mkdir(parents=True)
    up = tmp / 'upstream' / 'targets'
    up.mkdir(parents=True)
    (up / 'qingwu1909').symlink_to(T)
    for f in ('T7142_body_settled.tsv', 'K1_AB.tsv', 'item10_quote.txt'):
        shutil.copy(H / 'results' / f, q / 'work' / f)
    shutil.copy(H / 'transcription' / 'item10_settled.txt', q / 'settled' / 'item10_settled.txt')
    for f in ('collate.py', 'k4test.py'):
        shutil.copy(H / 'scripts' / f, q / 'scripts' / f)
    ok = True
    # the frozen manifest lists these files by their working paths
    want = {}
    for line in (H / 'freeze' / 'K4_MANIFEST.sha256').read_text().splitlines():
        h, p = line.split('  ', 1)
        want[Path(p).name] = h
    for name, path in [('K4.tsv', H / 'freeze' / 'K4.tsv'), ('k4test.py', H / 'scripts' / 'k4test.py'),
                       ('collate.py', H / 'scripts' / 'collate.py'), ('align_7142_item10.tsv', H / 'results' / 'align_7142_item10.tsv'),
                       ('T7142_body_settled.tsv', H / 'results' / 'T7142_body_settled.tsv'), ('K1_AB.tsv', H / 'results' / 'K1_AB.tsv'),
                       ('item10_quote.txt', H / 'results' / 'item10_quote.txt'), ('item10_settled.txt', H / 'transcription' / 'item10_settled.txt')]:
        good = sha(path) == want[name]
        ok &= good
        print(f'{name}: {"hash OK" if good else "HASH DIFFERS"}')
    subprocess.run([sys.executable, '-I', 'scripts/nwalign2.py', str(q / 'work' / 'item10_quote.txt'),
                    str(q / 'work' / 'T7142_body_settled.tsv'), str(q / 'work' / 'K1_AB.tsv'), '',
                    str(q / 'work' / 'align_7142_item10.tsv')], cwd=T, capture_output=True, check=True)
    same = (q / 'work' / 'align_7142_item10.tsv').read_bytes() == (H / 'results' / 'align_7142_item10.tsv').read_bytes()
    ok &= same
    print('alignment', 'same as results/' if same else 'DIFFERS')
    rep = subprocess.run([sys.executable, '-I', 'scripts/collate.py', 'work/align_7142_item10.tsv', 'work/K1_AB.tsv',
                          '../upstream/targets/qingwu1909/data/K3_wu_key.tsv', 'freeze/K4.tsv'],
                         cwd=q, capture_output=True, text=True, check=True).stdout
    norm = lambda s: [l if 'dropped' not in l else ''.join(sorted(l)) for l in s.splitlines()]  # set order varies
    same = norm(rep) == norm((H / 'results' / 'collate_report.txt').read_text(encoding='utf-8')) and \
        (q / 'freeze' / 'K4.tsv').read_bytes() == (H / 'freeze' / 'K4.tsv').read_bytes()
    ok &= same
    print('collation and K4', 'same as recorded' if same else 'DIFFER')
    out = subprocess.run([sys.executable, '-I', 'scripts/k4test.py'], cwd=q, capture_output=True, text=True, check=True).stdout
    same = out == (H / 'results' / 'k4test_run1.txt').read_text(encoding='utf-8')
    ok &= same
    print(out.strip())
    print('K4 test', 'as recorded' if same else 'DIFFERS')
    shutil.rmtree(tmp)
    print('result:', 'all as recorded' if ok else 'DIFFERENCES')


if __name__ == '__main__':
    main()
