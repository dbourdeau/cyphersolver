"""Rerun the two settling scripts of 2 Dec 2026 on the raw readings of this folder and compare with the files kept here.
verification/consensus2.py (30 Mar 1674: four readings, T1/T2 x copies A/B -> transcription/0330_cipher_settled.tsv) and
verification/settle_heldout.py (8 Apr 1674: H1/H2 on one copy -> verification/heldout_settled_raw_v1.txt) were written
for the working layout (helper_T1/copyA.tsv ...); this script builds that layout in a temporary folder.
Usage (from the target folder): python3 -I scripts/rebuild_settled.py"""
import os, shutil, subprocess, sys, tempfile, filecmp
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
raw = os.path.join(root, 'transcription', 'raw'); ver = os.path.join(root, 'verification')
tmp = tempfile.mkdtemp()
try:
    for d in ('helper_T1', 'helper_T2', 'heldout_H1', 'heldout_H2', 'settle'):
        os.makedirs(os.path.join(tmp, d))
    for r in ('T1', 'T2'):
        for c in ('A', 'B'):
            shutil.copy(os.path.join(raw, f'0330_cipher_{r}_copy{c}.tsv'), os.path.join(tmp, f'helper_{r}', f'copy{c}.tsv'))
    shutil.copy(os.path.join(raw, '0408_cipher_H1.tsv'), os.path.join(tmp, 'heldout_H1', 'copy_257R.tsv'))
    shutil.copy(os.path.join(raw, '0408_cipher_H2.tsv'), os.path.join(tmp, 'heldout_H2', 'copy_257R.tsv'))
    for s in ('consensus2.py', 'settle_heldout.py'):
        print(subprocess.run([sys.executable, '-I', os.path.join(ver, s), tmp], capture_output=True, text=True, cwd=ver).stdout.strip())
    ok1 = filecmp.cmp(os.path.join(tmp, 'settle', 'consensus_v2.tsv'), os.path.join(root, 'transcription', '0330_cipher_settled.tsv'), shallow=False)
    ok2 = filecmp.cmp(os.path.join(tmp, 'settle', 'heldout_settled_raw.txt'), os.path.join(ver, 'heldout_settled_raw_v1.txt'), shallow=False)
    print('0330_cipher_settled.tsv', 'identical' if ok1 else 'DIFFERS')
    print('heldout_settled_raw_v1.txt', 'identical' if ok2 else 'DIFFERS')
    sys.exit(0 if ok1 and ok2 else 1)
finally:
    shutil.rmtree(tmp)
