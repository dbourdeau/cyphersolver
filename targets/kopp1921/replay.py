"""Key replay for docs/_replay.py: the key output of every word beside the word as read (words_*.tsv).
The shared aligner knows Latin letters only, so each Russian letter stands as two Latin letters."""
import apply_key as k

DIVIDED, POLYPHONY = False, {}
SOURCES = dict(key='key.tsv', transcription='kopp_ct.txt, lutowinoff417_ct.txt', reading='words_kopp.tsv, words_417.tsv')
ALPHABET = 'АБВГДЕЖЗИКЛМНОПРСТУФХЦЧШЩЫЮЯ'


def latin(c):
    i = ALPHABET.index(c)
    return 'abcdefgh'[i // 8] + 'klmnopqr'[i % 8]


def rows():
    for name in k.TEXTS:
        ct = k.groups(k.TEXTS[name][0])
        for r in k.words(name):
            a, b = int(r['first']), int(r['last'])
            if a: yield f'{name} {a}-{b}', ct[a - 1:b], r


def mechanical():
    out = []
    for label, gs, r in rows():
        word = []
        for g in gs:
            v = k.strict(g) or k.padded(g)
            word.append((g, latin(v) if v else None))
        out.append((label, [word]))
    return out


def reading():
    """A word that is not the key output is a marked emendation: [word]."""
    out = {}
    for label, gs, r in rows():
        if r['word'] == '[?]': out[label] = '#'; continue
        w = r['word'].strip('[]')
        text = ''.join(latin(c) for c in w)
        out[label] = text if r['key'].replace('+', '') == w else '[' + text + ']'
    return out
