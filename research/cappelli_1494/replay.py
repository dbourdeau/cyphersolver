"""Reapply the Cappelli alphabet, retaining uncertain signs, code numbers and clear words."""
import csv
from pathlib import Path
root=Path(__file__).resolve().parent
with (root/'key.tsv').open() as f:
    key={row['sign']:row['value'] for row in csv.DictReader(f,delimiter='\t')}
with (root/'august.tsv').open() as f:
    for line in csv.DictReader(f,delimiter='\t'):
        words=[]
        for group in line['stream'].split('|'):
            values=[]
            for sign in group.split():
                if sign.startswith('='):
                    values.append(' '+sign[1:])
                elif sign.startswith('?'):
                    values.append('['+key[sign[1:]]+']')
                else:
                    values.append(key[sign])
            words.append(''.join(values).strip())
        print(line['line']+'\t'+' '.join(words))
