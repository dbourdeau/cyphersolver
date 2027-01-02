"""Replay the museum's published alphabet on the two Kottler postcards (4.2019.875 and 4.2019.870)."""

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
DOC2 = '4.2019.870'
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.md', 'transcription': 'transcription.tsv, transcription_870.tsv', 'reading': 'reading.md, reading_870.md'}
FILES = {DOC: ('transcription.tsv', 'reading.md'), DOC2: ('transcription_870.tsv', 'reading_870.md')}


def rows(doc=DOC):
    with (ROOT / FILES[doc][0]).open(encoding='utf-8', newline='') as source:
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
    out = []
    for doc in FILES:
        figures = [token for row in rows(doc) for token in tokens(row['numerals']) if token != ',']
        out.append((doc, [[(token, letter(token, ALPHABET)) for token in figures]]))
    return out


def reading():
    return {doc: (ROOT / files[1]).read_text(encoding='utf-8').split('\n', 1)[1].strip() for doc, files in FILES.items()}


def margin_score(source, alphabet):
    right = ''.join(decode(row['numerals'], alphabet).replace(' ', '')
                    for row in source if row['area'] == 'right')
    top = ''.join(decode(row['numerals'], alphabet).replace(' ', '')
                  for row in source if row['area'] == 'top')
    return sum(word in right or word in top for word in MARGIN_WORDS)


def second_card(only_lines):
    """Card of 7 February 1901: the letters outside [ ] of the reading must be the key output at the same places."""
    source = rows(DOC2)
    lines = [decode(row['numerals'], ALPHABET, mark_doubts=True) for row in source]
    for row, text in zip(source, lines):
        print(f"{row['area']:6} {row['line']:>2}  {text}")
    if only_lines:
        return
    figures = mechanical()[1][1][0]
    saved = reading()[DOC2]
    depth, letters = 0, []
    for char in saved:
        depth += (char == '[') - (char == ']')
        if char.isalpha():
            letters.append((char, depth > 0))
    if len(letters) != len(figures) or any(not marked and char != value for (char, marked), (_, value) in zip(letters, figures)):
        raise SystemExit('Reading differs from the key output outside the marked letters.')
    words = re.findall(r'[A-Z\[\]]+', saved)
    holes = sum('[' in word for word in words)
    print(f"Replay: {len(figures)} numeral positions, {sum(t.endswith('?') for t, _ in figures)} image doubts.")
    print(f'Conservative reading: {len(words) - holes}/{len(words)} words without an image doubt.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--decryption', action='store_true', help='print only the diplomatic lines')
    parser.add_argument('--card', choices=('875', '870'), default='875', help='the card (default 875, October 1900)')
    args = parser.parse_args()
    if args.card == '870':
        return second_card(args.decryption)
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
