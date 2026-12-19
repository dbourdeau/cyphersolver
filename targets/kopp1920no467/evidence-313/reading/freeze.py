"""Verify the projection-only segmentation and derive its one-based span ledger."""

from collections import Counter
import csv
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
MARKS = {'!': 'needs_repair', '~': 'unresolved', '.': 'marker'}


def main():
    projection = (HERE / 'projection.txt').read_text(encoding='ascii').strip()
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow(['first', 'last', 'section', 'literal', 'status'])
    cursor = 0
    lengths = Counter()
    counts = Counter()
    for line_number, section in enumerate((HERE / 'SEGMENTATION.txt').read_text().splitlines(), 1):
        for token in section.split():
            status = MARKS.get(token[0], 'exact')
            if status != 'exact':
                token = token[1:]
            stop = cursor + len(token)
            assert token == projection[cursor:stop], (line_number, cursor + 1, token, projection[cursor:cursor + 20])
            assert status != 'exact' or '?' not in token, (line_number, token)
            writer.writerow([cursor + 1, stop, line_number, token, status])
            cursor = stop
            lengths[status] += len(token)
            counts[status] += 1
    assert cursor == len(projection) == 990
    print(f'{dict(counts)}, position totals {dict(lengths)}', file=sys.stderr)


if __name__ == '__main__':
    main()
