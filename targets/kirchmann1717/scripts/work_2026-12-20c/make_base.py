"""make_base.py: build the reverted transcription base for kirchmann_fix_2026-12-20 (Claude Opus 5.5, 20 Dec 2026).

Reverts the settlements the independent check (output/verify_kirchmann_2026-12-20/NOTES.md) found made by a party:
  N1 (0059R-0062R): the lead agent's 18 Dec crop settlement (SETTLE_N1_2026-12-18.tsv) -> the frozen *_settled.tsv;
  January files (0081, 0083-0094): reader A's 58 settlements (SETTLE_2026-12-20.tsv) -> the merge of A and B;
  covering letter and two lines (0044R, 0045L, 0107R, 0108L): reader B's 4+5 settlements -> the merge of A and B.
Every other page keeps the file the count script used (k2 *_final.tsv from the blind settler; G pages unchanged).
Writes base/<page>_final.tsv for the reverted pages (the count script prefers _final) and copies all other files.
Usage: python3 -I make_base.py WORKTREE_TARGET_DIR OUT_DIR
"""
import sys, shutil
from pathlib import Path
T, O = Path(sys.argv[1]) / 'transcriptions', Path(sys.argv[2]); O.mkdir(parents=True, exist_ok=True)
N1 = '0059R 0060L 0060R 0061L 0061R 0062L 0062R'.split()
JAN = '0081L 0081R 0083R 0084L 0084R 0085L 0085R 0086L 0086R 0087L 0088R 0089L 0089R 0091R 0092L 0092R 0094L 0094R'.split()
COV = '0044R 0045L 0107R 0108L'.split()
for f in T.glob('*.tsv'):
    shutil.copy2(f, O / f.name)
for p in N1:
    shutil.copy2(T / f'{p}_settled.tsv', O / f'{p}_final.tsv')
for p in JAN:
    src = T / 'raw_2026-12-20' / 'merged' / f'{p}_merged.tsv'
    shutil.copy2(src, O / f'{p}_final.tsv')
for p in COV:
    shutil.copy2(T / 'raw_2026-12-20c' / 'merged' / f'{p}_merged.tsv', O / f'{p}_final.tsv')
print('base written:', len(list(O.glob('*.tsv'))), 'files')
