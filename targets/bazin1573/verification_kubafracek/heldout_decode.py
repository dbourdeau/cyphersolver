"""Decode the blind transcription of pp. 193-194 with shape_values.tsv exactly as it was frozen on pp. 191-192
(same rules as decode_own.py). Prints one line per page line. Run: python -I -B heldout_decode.py > heldout_decode.txt"""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import decode_own as d
sys.stdout.reconfigure(encoding='utf8', newline='\n')
for p in ('193', '194'):
    for l in (H / f'blind_transcription_p{p}.txt').read_text(encoding='utf-8').splitlines():
        k, r = l.split(' ', 1); print(k, d.dec(r))
