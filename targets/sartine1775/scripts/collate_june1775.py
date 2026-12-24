"""List the earlier edition's differences from key v3 and check the new reading."""

import argparse
from collections import Counter
from pathlib import Path
import sys


TARGET = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TARGET))
sys.path.insert(0, str(TARGET.parents[1] / 'docs'))
import _replay
import replay


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check the saved collation without rewriting it')
    args = parser.parse_args()
    before = replay.reading('reading_fr_v3.md')
    differences = {'silent', 'dropped', 'added'}
    rows = []
    former_counts = Counter()
    for label, words in replay.mechanical(legacy=True):
        found, counts, _, _ = _replay.compare(label, words, before[label], replay.POLYPHONY, replay.DIVIDED)
        former_counts.update(counts)
        rows.extend(row for row in found if row[-1] in differences)

    header = 'paragraph_start\tcipher_groups\tkey_output\tformer_reading_or_sense\tclass\n'
    table = header + ''.join('\t'.join(row) + '\n' for row in rows)
    path = TARGET / 'june1775_collation.tsv'
    if args.check:
        if path.read_text(encoding='utf-8') != table:
            sys.exit(f'{path.name} differs from the replay')
    else:
        path.write_text(table, encoding='utf-8', newline='\n')

    after, after_rows = _replay.run(TARGET.name, write=False)
    if after['lines_without_reading'] or after['reading_lines_without_transcription']:
        sys.exit('The replay and reading have different paragraph starts')
    if _replay.unmarked(after) or any(
        kind == 'added' and not (word.startswith('[') and word.rstrip('.,;:?!').endswith(']'))
        for _, _, _, word, kind in after_rows
    ):
        sys.exit('The new reading has an unmarked difference or editorial addition')
    print(f'Former edition: {len(rows)} differences ({former_counts["silent"]} different words, '
          f'{former_counts["dropped"]} dropped spans, {former_counts["added"]} added words); '
          f'{former_counts["exact"]} exact. New edition: {after["words"]["exact"]} exact, no unmarked differences.')


if __name__ == '__main__':
    main()
