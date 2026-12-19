"""castle1864: replay Myer's published signal codes on Davis E. Castle's coded journal passages.

    python3 -IB replay.py                     # from this folder: rebuild the decryption, check it, count the words
    python docs/_replay.py castle1864 --check  # from the repository root

Standard library only. 1864: the two-element General Service Code drawn as strokes (/ = 1, \\ = 2).
1865: the four-element code written in figures. Key values: key.tsv (Myer 1868, pp. 68 and 107).
"""
import csv, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False          # Castle leaves out some word ends (MATTIE PROMISED), so words are counted on the reading
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.tsv', 'reading': 'reading.md'}
CODE = {'18641101': 'two', '1865p366': 'four', '18650825p369': 'four'}
STROKE = {'/': '1', '\\': '2'}


def key():
    out = {'two': {}, 'four': {}}
    with (HERE / 'key.tsv').open(encoding='utf-8') as f:
        for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t'):
            out[r['code']][r['group']] = r['letter']
    return out


def rows():
    with (HERE / 'transcription.tsv').open(encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def mechanical():
    k = key()
    docs = {}
    for r in rows():
        doc = r['doc']
        words = docs.setdefault(doc, [[]])
        if r['kind'] == 'group':
            g = r['written']
            digits = ''.join(STROKE[c] for c in g) if CODE[doc] == 'two' else g
            words[-1].append((g, k[CODE[doc]].get(digits)))
        elif r['kind'] in ('word-end', 'message-end'):
            if words[-1]:
                words.append([])
        elif r['kind'] == 'unread':
            if words[-1]:
                words.append([])
            words[-1].append((r['written'], None))
            words.append([])
    return [(doc, [w for w in words if w]) for doc, words in docs.items()]


def reading():
    out = {}
    for l in (HERE / 'reading.md').read_text(encoding='utf-8').splitlines():
        m = re.match(r'^(\w+):\s+(.*)$', l)
        if m and m.group(1) in CODE:
            out[m.group(1)] = m.group(2)
    return out


def decryption_text():
    lines = []
    for doc, words in mechanical():
        lines.append(f'{doc}: ' + ' '.join(''.join(v if v else '?' for _, v in w) for w in words))
    return '\n'.join(lines) + '\n'


def main():
    dec = decryption_text()
    saved = '\n'.join(l for l in (HERE / 'decryption.txt').read_text(encoding='utf-8').splitlines()
                      if l and not l.startswith('#')) + '\n'
    print('decryption.txt matches the key output:', dec == saved)
    groups = sum(1 for r in rows() if r['kind'] == 'group')
    keyed = sum(1 for _, ws in mechanical() for w in ws for _, v in w if v)
    print(f'letter groups transcribed: {groups}; given a letter by the key: {keyed}')
    total = holes = 0
    for doc, text in reading().items():
        words = text.split()
        bad = [w for w in words if '[' in w]
        total += len(words); holes += len(bad)
        print(f'{doc}: {len(words)} words, {len(bad)} holes, read {len(words) - len(bad)}: {text}')
    print(f'all passages: {total - holes} of {total} words read ({(total - holes) / total:.3f})')


if __name__ == '__main__':
    main()
