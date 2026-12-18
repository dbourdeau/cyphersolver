"""Apply Greek numeral complements to a one-line-per-row glyph transcription."""
import argparse
from csv import DictReader
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
NUMERALS = ('αβγδ εϛζηθ', 'ικλμνξοπϟ', 'ρστυφχψωϡ')
KEY = {}
for decade in NUMERALS:
    row = decade.replace(' ', '')
    assert len(row) == 9
    KEY.update(zip(row, row[::-1]))


def read_glyphs(path):
    with path.open(encoding='utf-8') as stream:
        return [(int(row['line']), row['glyphs'].split()) for row in DictReader(stream, delimiter='\t')]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=HERE / 'BLIND.tsv')
    parser.add_argument('--aliases', type=Path)
    args = parser.parse_args()
    aliases = json.loads(args.aliases.read_text(encoding='utf-8')) if args.aliases else {}
    for line, glyphs in read_glyphs(args.source):
        if not glyphs:
            print(f'{line:02d}\t\t[no cipher]')
            continue
        reading = [KEY.get(aliases.get(glyph, glyph), '?') for glyph in glyphs]
        print(f'{line:02d}\t{" ".join(glyphs)}\t{"".join(reading)}')


if __name__ == '__main__':
    main()
