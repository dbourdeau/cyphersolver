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
    key.update({'13': '[bonne?]', '20': '[nous]', '32': '[mais]', 'gamma': '[m]', 'Lv': '[rr]'})

    if args.folio in ('f207r', 'f207v', 'f208r', 'f208v', 'f209r'):
        key.update({'1': '[b]', '14': '[faict]', '15': '[dict]', '16': '[re]',
                    '40': '[tout?]', 'bowl': '[f]', 'fork': '[t]', 'X-flat': '[p]', 'arch': '[q]'})

    if args.folio in ('f207r', 'f207v'):
        key.update({'33': '[est]', '7o': '[tout]', 'DD': '[quoy]', 'hookfoot': '[c?]'})

    if args.folio == 'f207v':
        key.update({'triangle-loop': '[f]'})

    if args.folio in ('f207r', 'f208r'):
        key.update({'bs': '[z]', 'small-v': '[z]'})

    if args.folio == 'f208r':
        key['33'] = '[est]'

    if args.folio == 'f209r':
        key.update({'33': '[est]', '7o': '[tout]', 'hookfoot': '[cc?]',
                    'flourished-f': '[fois]', 'X-overwritten': '{del}'})

with (folder.parent / args.folio / 'lines.tsv').open() as source:
    for row in csv.DictReader(source, delimiter='\t'):
        signs = row['signs'].split()
        values = [key.get(s, '[' + s + ']') for s in signs]
        if args.proposed and args.folio == 'f207v' and row['line'] == '07':
            # Only this plain q needs an editorial e in the proposed eux.
            assert signs[20:23] == ['q', 'r', '7']
            values[20] = '[e?]'
        if args.proposed and args.folio == 'f208v' and row['line'] == '17':
            assert signs[20:25] == ['1', 'W', 'OVER', 'H', 'W']
            values[22] = '[e?]'
        print(row['line'], ''.join(values), sep='\t')
