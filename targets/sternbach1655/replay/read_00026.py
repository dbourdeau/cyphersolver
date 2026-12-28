"""Decode the bare page R0003532_00026 with the system 2 key and key_sys2_additions.tsv. Run from the repo root.
Third sign of 'Ungarn': corpus D has 36, the image shows 35 (NOTES, Transcription doubts); both are printed."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
T = ROOT / 'targets' / 'sternbach1655'
rows = lambda p: [l.rstrip('\n').split('\t') for l in p.read_text(encoding='utf-8').splitlines() if l.strip() and l[0] != '#'][1:]
key = {r[0]: '' if 'NULL' in r[2] else r[2] for r in rows(ROOT / 'research/kvant_zenodo_2026-12-05/sternbach1655/nyckel_sys2.tsv')}
key |= {r[0]: '' if r[1] == 'NULL' else r[1] for r in rows(T / 'key_sys2_additions.tsv')}
page = (T / 'transcription_sys2.txt').read_text(encoding='utf-8').split('== R0003532_00026')[1].split('==')[0].split()
print(''.join(key.get(s, f'[{s}]') for s in page))
fixed = page[:]
i = len(page) - 6
assert page[i:] == ['70', '36', '36', '34', '47', '36']
fixed[i + 2] = '35'
print(''.join(key.get(s, f'[{s}]') for s in fixed))
