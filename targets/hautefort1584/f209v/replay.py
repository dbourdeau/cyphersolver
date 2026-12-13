"""Replay a passage of the letter to Villeroy with Dudout’s second-hand key and optional editorial expansions."""
import argparse
import csv
import json
from pathlib import Path

folder = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--folio', choices=('f207r', 'f207v', 'f208r', 'f208v', 'f209r', 'f209v'), default='f209v')
parser.add_argument('--proposed', action='store_true', help='expand proposed codes in brackets')
args = parser.parse_args()
key = json.loads((folder.parent / 'key_hand2.json').read_text())
key['DEL'] = '{del}'
if args.proposed:
    proposals = json.loads((folder.parent / "key_proposals.json").read_text())["second"]
    key.update(proposals["common"])
    if args.folio != "f209v":
        key.update(proposals["through_209r"])
    key.update(proposals.get(args.folio, {}))

with (folder.parent / args.folio / 'lines.tsv').open() as source:
    for row in csv.DictReader(source, delimiter='\t'):
        signs = row['signs'].split()
        values = [key.get(s, '[' + s + ']') for s in signs]
        if args.proposed and args.folio == 'f207v' and row['line'] == '07':
            # Only this plain q needs an editorial e in the proposed eux.
            assert signs[20:23] == ['q', 'r', '7']
            values[20] = key['q-at-07.21']
        if args.proposed and args.folio == 'f208v' and row['line'] == '17':
            assert signs[20:25] == ['1', 'W', 'OVER', 'H', 'W']
            values[22] = key['OVER-at-17.23']
        print(row['line'], ''.join(values), sep='\t')
