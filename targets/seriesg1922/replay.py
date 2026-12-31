"""Replay the Series G square and check every counted span. Use --write to refresh tables.

Run from the repository root:  python3 targets/seriesg1922/replay.py
Also measures each telegram's cipher words and holes (measure()), which must match profile.json. The exact words are
those of strict_words.tsv and, since 30 Dec 2026, the verified words of George Lasry's readings (lasry_words.tsv)."""
import csv
import json
import re
import sys
from pathlib import Path

TARGET = Path(__file__).resolve().parent
KEY = json.loads((TARGET / 'frozen/key.json').read_text())
ALPHABET = KEY['alphabet']
WIDTH = KEY['width']
assert len(set(ALPHABET)) == len(ALPHABET) == WIDTH

def triplet(code):
    if not code.isdigit() or not 1 <= int(code) <= WIDTH**2:
        return '#'
    row, column = divmod(int(code) - KEY['origin'], WIDTH)
    return ALPHABET[row] + ALPHABET[column]

def field(group):
    if len(group) != 6:
        return '#'
    return triplet(group[:3]) + triplet(group[3:])

def rows(doc):
    page = None
    row = 0
    for line in (TARGET / 'frozen' / f'{doc}.txt').read_text().splitlines():
        if line.startswith('#'):
            match = re.match(r'# (?:Page |p)(\d+)', line)
            if match:
                page, row = int(match[1]), 0
        elif line.strip():
            row += 1
            yield page, row, line.split()

def edition(doc):
    lines = ['page\trow\tgroups\tliteral']
    streams = {}
    body = ''
    for page, row, groups in rows(doc):
        literal = ''.join(field(g) for g in groups)
        lines.append(f'{page}\t{row}\t{" ".join(groups)}\t{literal}')
        if doc == 6960 and page == 81 and row <= 7:
            continue
        if doc == 6962 and page == 106 and row <= 2:
            continue
        streams[str(page)] = streams.get(str(page), '') + literal
        body += literal
    streams['body'] = body
    return streams, '\n'.join(lines) + '\n'

def check_words(path, streams, occupied=None):
    occupied = set() if occupied is None else occupied
    count = 0
    if not path.is_file():
        return 0
    with path.open() as handle:
        for record in csv.DictReader(handle, delimiter='\t'):
            stream = record['stream']
            start, end = int(record['start']), int(record['end'])
            assert streams[stream][start:end] == record['word'], record
            positions = {(stream, i) for i in range(start, end)}
            assert positions and occupied.isdisjoint(positions), record
            occupied.update(positions)
            count += 1
    return count

def measure(streams, paths):
    """(cipher words, holes) over the streams that carry the telegram's exact words. Each exact word is one read word.
    Letters outside the exact words count as one hole per L letters in each run, rounded (at least one), where L is the
    mean length of the exact words. The divider э is not counted as a letter."""
    words = []
    for path in paths if isinstance(paths, (list, tuple)) else [paths]:
        if path.is_file():
            with path.open() as handle:
                words += list(csv.DictReader(handle, delimiter='\t'))
    covered = {(w['stream'], i) for w in words for i in range(int(w['start']), int(w['end']))}
    mean = sum(int(w['end']) - int(w['start']) for w in words) / len(words)
    holes = 0
    for name in sorted({w['stream'] for w in words}):
        run = 0
        text = streams[name]
        for i in range(len(text) + 1):
            if i < len(text) and (name, i) not in covered:
                run += text[i] != 'э'
            elif run or i == len(text):
                if run:
                    holes += max(1, round(run / mean))
                run = 0
    return len(words) + holes, holes


def main():
    measured = {}
    blind = json.loads((TARGET / 'evidence/blind_6959.json').read_text())
    groups = [g for _, _, line in rows(6959) for g in line]
    assert groups[:110] == blind['p71_all_110_groups']
    assert groups[110:135] == blind['p72_first_25_groups']
    assert groups[-25:] == blind['p73_last_25_groups']
    print('6959 independent transcription: 160/160 groups')
    for name in ['anchors', 'holdout']:
        with (TARGET / 'evidence' / f'{name}.tsv').open() as handle:
            checks = [r for r in csv.DictReader(handle, delimiter='\t')
                      if 'calibration' not in r['source']]
        assert all(triplet(r['code']) == r['plaintext'] for r in checks)
        print('32/ch', name, len(checks), 'exact')
    for doc in [6959, 6960, 6962, 6963]:
        streams, alignment = edition(doc)
        folder = TARGET / 'telegrams' / str(doc)
        path = folder / 'decryption.tsv'
        if '--write' in sys.argv:
            path.write_text(alignment)
        assert alignment == path.read_text()
        occupied = set()
        count = check_words(folder / 'strict_words.tsv', streams, occupied)
        # George Lasry's words of 30 Dec 2026 that our transcription and the square give letter for letter
        # (lasry_verification.tsv, verdict "key"); disjoint from ours.
        extra = check_words(folder / 'lasry_words.tsv', streams, occupied)
        last = {6959:'73', 6960:'82', 6962:'110', 6963:'120'}[doc]
        passage = streams[last]
        if doc == 6963:
            passage = ''.join(field(g) for _, n, row in rows(doc) if n >= 7 for g in row)
        phrase = {6959:'прошусрочнагоответапорадио', 6960:'последнимценам',
                  6962:'червоннагоказачестваимени', 6963:'одинпятьзпткоемупрошусделать'}[doc]
        assert phrase in passage
        print(doc, count, 'exact lexical tokens +', extra, "verified of George Lasry's;", 'reserve contains', phrase)
        measured[str(doc)] = measure(streams, [folder / 'strict_words.tsv', folder / 'lasry_words.tsv'])
    profile = json.loads((TARGET / 'profile.json').read_text())
    read = total = 0
    for t in profile['outcome']['texts']:
        n, h = measured[t['doc']]
        assert (t['cipher_words'], t['holes']) == (n, h), (t['doc'], n, h)
        total += n
        read += n - h
        print(f"{t['doc']}: {n - h}/{n} cipher words read")
    out = profile['outcome']
    assert out['fraction_read_unit'] == 'words' and out['fraction_read'] == round(read / total, 6)
    print(f'{read} of {total} cipher words read ({read / total:.1%}).')


# --- Adapter for docs/_replay.py -------------------------------------------------------------------------------
# The square applied to every number of the frozen transcriptions, against each telegram's reading.md. The cipher
# runs on, so words are counted over the reading. Cyrillic is transliterated one letter to one Latin letter (the
# replay folds Latin letters only). The divider sign has no value in the reading and is passed over. A group that is
# not six digits is one unit with no value. Unread stretches of the reading are written [...] and take the garbage
# between exact words.
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'frozen/key.json', 'transcription': 'frozen/<doc>.txt', 'reading': 'telegrams/<doc>/reading.md'}
_LAT = {'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd', 'е': 'e', 'ё': 'e', 'ж': 'zh', 'з': 'z', 'и': 'i',
        'й': 'i', 'к': 'k', 'л': 'l', 'м': 'm', 'н': 'n', 'о': 'o', 'п': 'p', 'р': 'r', 'с': 's', 'т': 't',
        'у': 'u', 'ф': 'f', 'х': 'kh', 'ц': 'ts', 'ч': 'ch', 'ш': 'sh', 'щ': 'sc', 'ъ': 'jj', 'ы': 'y',
        'ь': 'j', 'э': 'eh', 'ю': 'yu', 'я': 'ya'}


def _lat(text):
    return ''.join(_LAT.get(c, c) for c in text.lower())


def mechanical():
    out = []
    for doc in (6959, 6960, 6962, 6963):
        word = []
        for _, _, groups in rows(doc):
            for g in groups:
                if len(g) != 6:
                    word.append((g, None))
                    continue
                for code in (g[:3], g[3:]):
                    pair = triplet(code)
                    value = None if '#' in pair else (_lat(pair.replace('э', '')) or None)
                    word.append((code, value))
        out.append((str(doc), [word]))
    return out


def reading():
    out = {}
    for doc in (6959, 6960, 6962, 6963):
        text = (TARGET / 'telegrams' / str(doc) / 'reading.md').read_text(encoding='utf-8')
        out[str(doc)] = _lat(text)
    return out


if __name__ == '__main__':
    main()
