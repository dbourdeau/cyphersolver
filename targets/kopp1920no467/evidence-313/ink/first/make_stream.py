"""Project the frozen body lines to A–Z and ? without padding or deduplication."""
import csv
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
with (ROOT / 'rows.tsv').open(newline='', encoding='utf-8') as source:
    rows = list(csv.DictReader(source, delimiter='\t'))
assert [(int(row['pdf_page']), int(row['body_row'])) for row in rows] == [
    *((105, number) for number in range(1, 20)),
    *((106, number) for number in range(1, 5)),
]

parts = []
position = 1
by_page = Counter()
with (ROOT / 'groups.tsv').open('w', newline='', encoding='utf-8') as sink:
    table = csv.writer(sink, delimiter='\t', lineterminator='\n')
    table.writerow(['global_group', 'pdf_page', 'body_row', 'row_group', 'start', 'end', 'projection'])
    for row in rows:
        page = row['pdf_page']
        for row_group, group in enumerate(row['projected_groups'].split(), 1):
            assert re.fullmatch(r'[A-Z?]+', group), (row, group)
            parts.append(group)
            end = position + len(group) - 1
            table.writerow([len(parts), page, row['body_row'], row_group, position, end, group])
            position = end + 1
            by_page[(page, 'groups')] += 1
            by_page[(page, 'positions')] += len(group)
            by_page[(page, 'masks')] += group.count('?')

body = ''.join(parts)
(ROOT / '6818.txt').write_text(body + '\n', encoding='ascii')
for page in ('105', '106'):
    print('page', page, ', '.join(f'{by_page[page, key]} {key}' for key in ('groups', 'positions', 'masks')))
print(f'total {len(parts)} groups, {len(body)} positions, {body.count("?")} masks')
print('group-length distribution:', dict(sorted(Counter(map(len, parts)).items())))
