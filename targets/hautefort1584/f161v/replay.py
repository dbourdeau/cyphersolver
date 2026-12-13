"""Replay a first-hand folio transcription with the repository's first-hand key."""
import argparse
import csv
import json
from pathlib import Path

folder = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--proposed', action='store_true', help='show candidate expansions in brackets')
parser.add_argument('--folio', choices=['f158r', 'f158v', 'f160r', 'f160v', 'f160v-end', 'f161r', 'f161r-end', 'f161v'], default='f161v')
args = parser.parse_args()
key = json.loads((folder.parent / 'key_hand1_v3.json').read_text())
if args.proposed:
    import sys
    sys.path.insert(0, str(folder.parent))
    from hooks import HOOKS, VALUES
    if args.folio == 'f161v':
        key['triangle-loop'] = '[f]'
        key['O2'] = '[m]'  # Only occurrence in this hand, co|mence.
    if args.folio == 'f158r':
        key['P2'] = '[tout?]'
    key.update({'hookfoot': '[cc?]', 'J': '[a?]', 'x': '[p?]'})
    key.update({'c': '[l?]', 'C2': '[f?]', 'f2': '[fois?]', '15': '[dit?]' if args.folio == 'f160v' else '[dit]'})
    key.update({'14': '[fait]', '17': '[sieur]', 'y': '[m]', '*': '[roi]',
                '33': '[est]', '32': '[mais]', '◊': '[i/y]'})

with (folder.parent / args.folio / 'lines.tsv').open() as source:
    for row in csv.DictReader(source, delimiter='\t'):
        output = []
        signs = row['signs'].split()
        # Resolve by original sign number before any grouping of figures.
        if args.proposed:
            for i, sign in enumerate(signs):
                if (args.folio, row['line'], i+1) in {
                        ('f158v', '05', 27), ('f161r', '05', 26), ('f161r-end', '24', 21)}:
                    assert sign == '^'
                    signs[i] = 'diamond-upright'
                    key['diamond-upright'] = '[g]'
                if sign == 'v':
                    form = HOOKS[args.folio, row['line'], i+1]['form']
                    signs[i] = 'hook-' + form
                    key[signs[i]] = '[' + VALUES[form] + '?]'
        if args.proposed and args.folio == 'f160r' and row['line'] == '14':
            # Compare 158r.18. Keep both figures separate in the literal replay.
            assert signs[7:17] == 'S 8 1 4 P X ^ O hook-low W'.split()
            signs[9:11] = ['14']
        # Forked head and broad returning tail, unlike the round-headed p on 158v.
        tails = {('f158r', '25'): (1, 'y'), ('f160r', '16'): (10, 'Z'),
                 ('f160v', '12'): (24, 'Z'), ('f161r-end', '22'): (24, 'Y')}
        tail = tails.get((args.folio, row['line'])) if args.proposed else None
        if tail:
            assert signs[tail[0]-1] == tail[1]
        for index, sign in enumerate(signs, 1):
            # Three open right arms. The returned X on 158r.18 stays u.
            if args.proposed and (args.folio, row['line'], index) in {
                    ('f158r', '02', 8), ('f161r', '04', 3), ('f161r-end', '15', 2)}:
                assert sign == 'X'
                output.append('[p?]')
                continue
            if tail == (index, sign):
                output.append('[tt?]')
                continue
            if sign.startswith('clear-'):
                output.append('⟨' + sign[6:] + '⟩')
            elif sign in ('/', 'DEL'):
                output.append('|' if sign == '/' else '{del}')
            else:
                value = key.get(sign, '?')
                output.append(f'[{sign}]' if value == '?' else value)
        print(row['line'], ''.join(output), sep='\t')
