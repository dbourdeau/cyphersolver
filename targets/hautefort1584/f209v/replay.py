"""Replay a passage of the letter to Villeroy with Dudout’s second-hand key and optional editorial expansions."""
import argparse
import csv
import json
from pathlib import Path

folder = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--folio', choices=('f208v', 'f209v'), default='f209v')
parser.add_argument('--proposed', action='store_true', help='expand proposed codes in brackets')
args = parser.parse_args()
key = json.loads((folder.parent / 'key_hand2.json').read_text())
key['DEL'] = '{del}'
if args.proposed:
    key.update({'13': '[bonne?]', '20': '[nous]', '32': '[mais?]', 'gamma': '[m]'})

    if args.folio == 'f208v':
        key.update({'15': '[dit?]', '16': '[re]', 'bowl': '[f?]'})

with (folder.parent / args.folio / 'lines.tsv').open() as source:
    for row in csv.DictReader(source, delimiter='\t'):
        signs = row['signs'].split()
        print(row['line'], ''.join(key.get(s, '[' + s + ']') for s in signs), sep='\t')
