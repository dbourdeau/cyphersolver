"""Apply each telegram's table to its cipher groups. Run directly to audit the readings, counts and validation file."""
import csv
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parent
DOCS = ('posada', 'agosto')
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': [f'{d}-key.tsv' for d in DOCS],
           **{k: [f'{d}-{k}.txt' for d in DOCS] for k in ('transcription', 'reading')}}
GROUP = re.compile(r'\d\d')


def text(name):
    return (ROOT / name).read_text(encoding='utf-8')


def table(doc):
    return {r['group']: r['letter'] for r in csv.DictReader(text(f'{doc}-key.tsv').splitlines(), delimiter='\t')}


def body(doc):
    return [s for s in text(f'{doc}-transcription.txt').splitlines() if s.strip() and not s.startswith('#')]


def lines(doc):
    """Cipher groups of each transcription line (clear text in braces removed)."""
    out = []
    for s in body(doc):
        groups = GROUP.findall(re.sub(r'\{[^}]*\}', ' ', s))
        if groups:
            out.append(groups)
    return out


def runs(doc):
    """Unbroken stretches of cipher: clear text ends a stretch, a line break does not."""
    out, cur = [], []
    for s in body(doc):
        for part in re.split(r'(\{[^}]*\})', s):
            if part.startswith('{'):
                if cur:
                    out.append(cur)
                cur = []
            else:
                cur += GROUP.findall(part)
    if cur:
        out.append(cur)
    return out


def mechanical():
    return [(d, [[(g, table(d)[g]) for g in line] for line in lines(d)]) for d in DOCS]


def spans(doc):
    return re.findall('⟦([^⟧]+)⟧', text(f'{doc}-reading.txt'))


def reading():
    return {d: ' '.join(spans(d)) for d in DOCS}


def letters(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = re.sub(r'\[[^\]]\]', '?', s)
    return re.sub('[^a-z?]', '', s)


def row(group):
    n = int(group) or 100
    return min((n - 1) // 26, 3)


def by_sense(doc):
    """Groups in a table row that has fewer than three groups in this telegram: the cipher alone cannot fix that
    row's starting point (recover.py), so its value rests on the sense."""
    groups = [g for line in lines(doc) for g in line]
    return {g for g in groups if sum(row(h) == row(g) for h in groups) < 3}


def words(doc):
    """(word, hole) for every cipher word. A word with a supplied letter is a hole; so is a word whose start is
    supplied outside the cipher marks (written [..]⟦..⟧)."""
    out = []
    raw = text(f'{doc}-reading.txt')
    groups = iter([g for line in lines(doc) for g in line])
    weak = by_sense(doc)
    for m in re.finditer('⟦([^⟧]+)⟧', raw):
        before = raw[:m.start()]
        for i, w in enumerate(m.group(1).split()):
            mine = [next(groups) for _ in letters(w)]
            hole = '[' in w or (i == 0 and before.endswith(']')) or any(g in weak for g in mine)
            out.append((w, hole))
    return out


def audit(write=False):
    pairs = ['# model: es-modern', '# source: posada-transcription.txt, agosto-transcription.txt, posada-key.tsv, agosto-key.tsv',
             '# note: the two telegrams have different keys; their groups carry a prefix (P, A) so the types stay apart.',
             '# note: BREAK separates stretches of cipher divided by clear text; no n-gram spans it.']
    totals = {}
    for doc, rows in mechanical():
        key = table(doc)
        out = ''.join(v for row in rows for g, v in row)
        assert len(letters(reading()[doc])) == len(out), doc
        for a, b in zip(letters(reading()[doc]), out):
            assert a == b or a == '?', (doc, a, b)
        decoded = ['-'.join(g for g, v in row) + '\t' + ''.join(v for g, v in row) for row in rows]
        check(f'{doc}-decryption.tsv', decoded, write)
        pairs.append('# ' + doc)
        for i, run in enumerate(runs(doc)):
            if i:
                pairs.append('BREAK\t?')
            pairs.extend(f'{doc[0].upper()}{g}\t{key[g]}' for g in run)
        pairs.append('BREAK\t?')
        ws = words(doc)
        n, holes = len(ws), sum(h for w, h in ws)
        totals[doc] = (n, holes, round((n - holes) / n, 4))
        print(doc, sum(map(len, rows)), 'groups,', n - holes, 'of', n, 'cipher words, holes =', holes,
              [w for w, h in ws if h])
    check('validation.tsv', pairs[:-1], write)
    if not write:
        out = json.loads(text('profile.json'))['outcome']
        for t in out['texts']:
            assert totals[t['doc']] == (t['cipher_words'], t['holes'], t['read_share']), t['doc']
        total = sum(n for n, _, _ in totals.values())
        firm = total - sum(h for _, h, _ in totals.values())
        print(f'{firm}/{total} sure')
        assert out['fraction_read'] == round(firm / total, 4)


def check(name, rows, write):
    data = '\n'.join(rows) + '\n'
    if write:
        (ROOT / name).write_text(data, encoding='utf-8', newline='\n')
    else:
        assert text(name) == data, name


if __name__ == '__main__':
    import sys
    audit(write='--write' in sys.argv)
