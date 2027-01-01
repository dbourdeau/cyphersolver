"""Key replay for scan 131 (docs/_replay.py): the code book values of key.tsv and the book's letter table applied to
blind_transcription.txt. The letter table is ../key/letters.py of battier1686 (same book), copied here as data.
L02: the blind file has 742, the page has 741 (corrections.tsv); the blind file is left as it was made."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'blind_transcription.txt', 'reading': 'reading.md'}
LABEL = 'scan-131'

LETTERS = ('a u o i e i e u o a d f m s y b i e a u o e i h '          # 2-25
           'q x r l g t n w k e z p u a i o m t d z u a h r '          # 26-49
           'q w c o s n a u y f e o i g l p x k b s x b h q '          # 50-73
           'u a y n o k z i l r e f w t m c d p g a o u i e c').split()  # 74-98
VOWELS = {'a': 'mqtxz', 'e': 'akorw', 'i': 'bdfgn', 'o': 'esvy', 'u': 'chilp'}    # single letters used as vowels
VOWEL = {c: v for v, cs in VOWELS.items() for c in cs}
# the mark on a number -> the list of the book (scan 5); the names of the marks are in blind_transcription.txt
LISTS = ['', 'T', 'G', 'V', 'A', 'E', 'L', 'R', 'B', 'D', '1/', '2/', '3/', 'C', 'Q']


def text(name):
    with open(os.path.join(HERE, name), encoding='utf8') as f:
        return f.read()


def groups():
    """-> [(line, [group, ...])]; struck-out groups, in [ ], are left out."""
    out = []
    for l in text('blind_transcription.txt').splitlines():
        m = re.match(r'(L\d\d) (.*)', l)
        if not m:
            continue
        body = re.sub(r'\[[^\]]*\]\??', ' ', m.group(2))
        if m.group(1) == 'L02':
            body = body.replace('742|?', '741')
        out.append((m.group(1), [g.rstrip('?') for g in body.split()]))
    return out


def words():
    rows = [l.split('\t') for l in text('key.tsv').splitlines() if re.match(r'\d', l)]
    return {(int(r[0]), int(r[1])): r[2] for r in rows}


def value(g, book):
    """-> (value, True for a word of the book)"""
    n, _, mark = g.partition('|')
    if n.isalpha():
        return VOWEL[n], False
    if n == '0':
        return VOWEL['o'], False            # the round sign is the letter o of the table
    if not mark and 2 <= int(n) <= 98:
        return LETTERS[int(n) - 2], False
    return book.get((LISTS.index(mark) + 1, int(n))), True


def mechanical():
    book = words()
    return [(LABEL, [[(g, value(g, book)[0])] for _, gs in groups() for g in gs])]


def reading():
    return {LABEL: text('reading.md').strip().splitlines()[-1]}
