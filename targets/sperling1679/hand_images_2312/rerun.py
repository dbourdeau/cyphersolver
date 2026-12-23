"""Rebuilds the frozen files in a temporary folder, checks their hashes, reruns the measure and the word count, compares.
Run from anywhere: python3 hand_images_2312/rerun.py"""
import hashlib, pathlib, shutil, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent; T = H.parent; R = T.parent.parent
with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d)
    for f in ('PROTOCOL.md', 'captures.sha256', 'transcription_A.txt', 'transcription_B.txt', 'transcription.txt',
              'measure_run.py', 'measure_clean.py', 'build_reading.py'):
        shutil.copy(H / f, d / f)
    shutil.copy(T / 'key_sperling1679_v4.tsv', d); shutil.copy(T / 'verification/key_v4_folded.tsv', d)
    shutil.copy(T / 'verification/lexicon_sv_v1.txt', d)
    for f in ('measure', 'freeze', 'gitstate'):
        shutil.copy(R / f'tools/holdout/{f}.py', d)
    old = [l.strip() for l in (d / 'lexicon_sv_v1.txt').read_text(encoding='utf-8').splitlines() if l.strip()]
    (d / 'lexicon_v2.txt').write_bytes(('\n'.join(old) + '\n' + (H / 'lexicon_added.txt').read_text(encoding='utf-8')).encode())
    for fz in ('FREEZE1.sha256', 'FREEZE2.sha256'):
        for l in (H / fz).read_text().splitlines()[1:]:
            h, f = l.split()
            ok = hashlib.sha256((d / f).read_bytes()).hexdigest() == h
            print(fz, f, 'ok' if ok else 'HASH DIFFERS')
    for s in ('measure_run.py', 'measure_clean.py', 'build_reading.py'):
        subprocess.run([sys.executable, '-B', s], cwd=d, check=True, stdout=None if s.startswith('build') else subprocess.DEVNULL)
    for f in ['RESULT.json', 'RESULT_without_duplicates.json'] + sorted(p.name for p in H.glob('reading_*.tsv')):
        print(f, 'same' if (d / f).read_bytes() == (H / f).read_bytes() else 'DIFFERS')
