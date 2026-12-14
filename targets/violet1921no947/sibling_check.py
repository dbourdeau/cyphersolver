"""Apply the earlier published VIOLET 6714 order as a transfer diagnostic."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from replay import DOC, compact, position_map


def apply(stream, order):
    return ''.join(stream[i] for i in position_map(len(stream), order))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repository', type=Path)
    args = parser.parse_args()
    previous = args.repository / 'targets' / 'violet1920'
    key = json.loads((previous / 'keys.json').read_text())['6714']
    readout = key['readout_order_zero_based']
    order = [readout.index(i) for i in range(len(readout))]
    assert len(order) == key['width'] == 18
    source = compact(previous / '6714' / 'fitted_ciphertext.txt').upper()
    target = compact(previous / '6714' / 'fitted_decryption.txt').upper()
    assert apply(source, order) == target
    print('Positive control: 6714 reproduces its own fitted output.')
    phrases = ('OTXLAPINSKOGO', 'PARIJSKOIXKONFERENCII', 'RIJSKIHPEREGOVOROV', 'SOVETSKOIPOBEDY')
    for filename in ('typescript-p06.txt', 'ciphertext.txt'):
        trial = compact(DOC / filename)
        plain = apply(trial, order)
        print(f'{filename}: {len(plain)} positions; {sum(phrase in plain for phrase in phrases)}/4 exact comparison anchors')
        print(plain)


if __name__ == '__main__':
    main()
