"""Apply the consecutive I/J-merged alphabet to the word-divided card."""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'transcription.tsv', 'reading': 'reading.md'}


def mechanical():
    key = json.loads((ROOT / SOURCES['key']).read_text(encoding='utf-8'))
    with (ROOT / SOURCES['transcription']).open(encoding='utf-8', newline='') as stream:
        result = []
        for row in csv.DictReader(stream, delimiter='\t'):
            label = f"{row['area']}-{row['line']}"
            groups = [re.findall(r'\d+', group) for group in row['figures'].split('—')]
            words = [[(sign, key[sign]) for sign in group] for group in groups if group]
            result.append((label, words))
    return result


def reading():
    lines = (ROOT / SOURCES['reading']).read_text(encoding='utf-8').splitlines()
    labels = [label for label, _ in mechanical()]
    if len(lines) != len(labels):
        raise ValueError('The cipher and reading have different line counts.')
    return dict(zip(labels, lines))


def main():
    decoded = []
    figures = []
    for _, words in mechanical():
        decoded.append(' '.join(''.join(letter for _, letter in word) for word in words))
        figures.extend(sign for word in words for sign, _ in word)
    expected = (ROOT / 'decryption.txt').read_text(encoding='utf-8').splitlines()
    if decoded != expected:
        raise SystemExit('Literal decryption differs from the replay.')
    for line in decoded:
        print(line)
    word_count = sum(len(line.split()) for line in decoded)
    print(f'{len(figures)} numerals, {len(set(figures))} distinct values, {word_count} words.')


if __name__ == '__main__':
    main()
