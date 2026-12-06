"""Replay two German strings independently of the French language score."""
from pathlib import Path
import runpy
folder=Path(__file__).resolve().parent
key=runpy.run_path(str(folder/'TABLE_FROZEN.txt'))['TABLE']
for name in ('RECTO','QUOTATION_3'):
    print(name)
    for row in (folder/f'{name}.txt').read_text().splitlines():
        print(''.join(key[int(n)] for n in row.split()))
