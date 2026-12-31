"""Write texts/<letter>_groups.txt from transcription.txt: one run per line, run id first, groups separated by spaces
(clear letters in brackets kept as typed, struck groups as xNN). For measuring with docs/_check_profile.py --measure
--drop-first --digits."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from decode import runs, T
out = {}
for q, r, gs in runs():
    out.setdefault(q, []).append(r + ' ' + ' '.join(gs))
for q, ls in out.items():
    (T / 'texts' / f'{q}_groups.txt').write_text(f'# {q}: groups of our transcription (transcription.txt), one run per line\n' + '\n'.join(ls) + '\n', encoding='utf-8')
