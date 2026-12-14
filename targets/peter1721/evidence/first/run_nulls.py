"""Replay the one-to-one search on frequency-preserving shuffles."""
from pathlib import Path
import random
import subprocess

base = Path(__file__).resolve().parent
raw_tokens = (base / 'trial-cipher.txt').read_text().split()
print('arrangement\tsteps\trestarts\tbest_score')
for index in range(13):
    trial = raw_tokens.copy()
    if index:
        random.Random(1721060100 + index).shuffle(trial)
    path = base / 'null-input.tmp'
    path.write_text(' '.join(trial) + '\n')
    result = subprocess.check_output(
        [str(base / 'try_substitution'), 'model-modern-clean.bin', str(path),
         '45', '23000', '20261213'], cwd=base, text=True)
    score = float(result.splitlines()[-1].split('\t')[2])
    print(f'{index if index else "original"}\t23000\t45\t{score:.3f}', flush=True)
