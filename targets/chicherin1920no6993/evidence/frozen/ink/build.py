"""Regenerate the continuous literal ELLA stream and its position ledgers."""
from collections import Counter
import csv
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent


with (HERE / '6701.rows.tsv').open(encoding='utf-8', newline='') as file:
    source = list(csv.DictReader(file, delimiter='\t'))

positions = 0
stream = []
records = []
page_rows = Counter()
page_groups = Counter()
page_positions = Counter()
page_masks = Counter()
for row in source:
    page, folio, number = int(row['pdf_page']), int(row['folio']), int(row['body_row'])
    assert (page, folio) in {(130, 830), (131, 831)}
    page_rows[page] += 1
    assert number == page_rows[page]
    groups = row['groups'].split()
    assert len(groups) == (4 if number == 1 else 5)
    for in_row, group in enumerate(groups, 1):
        is_final_group = (page, number, in_row) == (131, 11, 5)
        length = len(group)
        assert re.fullmatch(r'[A-Z?]+', group) and length == (4 if is_final_group else 5), group
        span = (positions + 1, positions + length)
        positions += length
        stream.append(group)
        records.append((page, folio, number, in_row, len(stream), *span, group))
        page_groups[page] += 1
        page_positions[page] += length
        page_masks[page] += group.count('?')

assert stream[:4] == ['OTLNE', 'OILDI', 'UBUMI', 'EVUGE']
assert stream[83:85] == ['HIMTI', 'ASECP'] and stream[-1] == 'ARIN'
assert page_positions == {130: 420, 131: 269} and page_groups == {130: 84, 131: 54}
assert page_rows == {130: 17, 131: 11}
(HERE / '6701.txt').write_bytes((''.join(stream) + '\n').encode('ascii'))
with (HERE / '6701.groups.tsv').open('w', encoding='utf-8', newline='') as file:
    writer = csv.writer(file, delimiter='\t', lineterminator='\n')
    writer.writerow(('pdf_page', 'folio', 'body_row', 'group_in_row', 'group_index', 'first_position', 'last_position', 'literal'))
    writer.writerows(records)
with (HERE / '6701.pages.tsv').open('w', encoding='utf-8', newline='') as file:
    writer = csv.writer(file, delimiter='\t', lineterminator='\n')
    writer.writerow(('pdf_page', 'folio', 'rows', 'groups', 'positions', 'masks'))
    for page in (130, 131):
        writer.writerow((page, page + 700, page_rows[page], page_groups[page], page_positions[page], page_masks[page]))
    writer.writerow(('total', '', sum(page_rows.values()), len(stream), positions, sum(page_masks.values())))
print(f'{len(stream)} groups; {positions} positions; {sum(page_masks.values())} masks.')
