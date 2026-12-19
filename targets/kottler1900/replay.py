"""Replay the museum's published alphabet on the October Kottler postcard."""

import argparse
import csv
from pathlib import Path
import random
import re
from string import ascii_uppercase


ROOT = Path(__file__).resolve().parent
ALPHABET = ascii_uppercase.replace('J', '')
MARGIN_WORDS = ('PLATTDEUTSCH', 'NIMMER', 'GRUSS', 'KUSS')
DOC = '4.2019.875'
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.md', 'transcription': 'transcription.tsv', 'reading': 'reading.md'}


def rows():
    with (ROOT / SOURCES['transcription']).open(encoding='utf-8', newline='') as source:
        return list(csv.DictReader(source, delimiter='\t'))


def tokens(text):
    return re.findall(r'[0-9]+\??|,', text)


def letter(token, alphabet):
    index = int(token.rstrip('?'))
    if not 1 <= index <= len(alphabet):
        raise ValueError(f'numeral outside alphabet: {token}')
    return alphabet[index - 1]


def decode(text, alphabet, mark_doubts=False):
    values = []
    for token in tokens(text):
        if token == ',':
            values.append(' ')
            continue
        value = letter(token, alphabet)
        values.append(f'[{value}]' if mark_doubts and token.endswith('?') else value)
    return ''.join(values).strip()


def mechanical():
    figures = [token for row in rows() for token in tokens(row['numerals']) if token != ',']
    return [(DOC, [[(token, letter(token, ALPHABET)) for token in figures]])]


def reading():
    text = (ROOT / SOURCES['reading']).read_text(encoding='utf-8').split('\n', 1)[1]
    return {DOC: text.strip()}


def margin_score(source, alphabet):
    right = ''.join(decode(row['numerals'], alphabet).replace(' ', '')
                    for row in source if row['area'] == 'right')
    top = ''.join(decode(row['numerals'], alphabet).replace(' ', '')
                  for row in source if row['area'] == 'top')
    return sum(word in right or word in top for word in MARGIN_WORDS)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--decryption', action='store_true', help='print only the diplomatic lines')
    args = parser.parse_args()
    source = rows()
    lines = [decode(row['numerals'], ALPHABET, mark_doubts=True) for row in source]
    saved_reading = reading()[DOC]
    comparable = r'[A-Z\[\]]'
    if re.findall(comparable, ''.join(lines)) != re.findall(comparable, saved_reading):
        raise SystemExit('Reading differs from the key output or the marked numeral doubts.')
    figures = mechanical()[0][1][0]
    doubtful_figures = sum(token.endswith('?') for token, _ in figures)
    words = re.findall(r'[A-Z\[\]]+', saved_reading)
    doubtful_words = sum('[' in word for word in words)
    for row, text in zip(source, lines):
        print(f"{row['area']:5} {row['line']:>2}  {text}")
    if args.decryption:
        return
    print(f'Replay: {len(figures)} numeral positions, {doubtful_figures} image doubts.')
    print(f'Conservative reading: {len(words) - doubtful_words}/{len(words)} words without an image doubt.')
    fixed = margin_score(source, ALPHABET)
    rng = random.Random(20261212)
    null = [margin_score(source, rng.sample(ALPHABET, len(ALPHABET))) for _ in range(999)]
    print(f'Margin anchors: {fixed}/4. Shuffled best: {max(null)}/4, '
          f'{sum(value >= fixed for value in null)}/999 tied or better.')
    print(f'Unmerged A1–Z26: {margin_score(source, ascii_uppercase)}/4.')


if __name__ == '__main__':
    main()
