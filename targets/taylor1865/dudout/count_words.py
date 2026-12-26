"""Strict cipher-word count for taylor1865, over the documents profile.json lists. Run from anywhere:

    python count_words.py          prints the table saved as count_words_out.txt
    python count_words.py --holes  also lists every word counted as a hole

A word is read when (1) the reading does not mark it ([?...]) and (2) the key, applied to the letters of the
committed *_cipher.txt with nothing corrected, gives every one of its letters, with no letter added or dropped
inside it; the key phase may change between words where the clerk dropped or added a letter. Anything else is a hole: probable, supplied or corrected in whole or part. A bracket without "?" that
expands an abbreviation (ALA[BAMA]) is not part of the cipher word and is ignored.

Cipher words come from the document's read-measure file where there is one (v*_read_measure.txt), otherwise from
the capitals of its reading file. Limit: the result is only as raw as the committed *_cipher.txt. Where a
transcription was made with the key or a printed text in hand, a corrected glyph already in that file is not seen.
"""
import json, pathlib, re, sys

T = pathlib.Path(__file__).resolve().parents[1]
KEYS = ['COMPLETEVICTORY', 'MANCHESTERBLUFF', 'COMERETRIBUTION', 'RALLYTOTHEFRONT', 'THENAVYOURPRIDE']


def cipher_letters(path):
    lines = [l for l in path.read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
    return re.sub('[^A-Z]', '', ' '.join(lines))


def decode(cipher, key):
    return ''.join(chr((ord(c) - ord(key[i % len(key)])) % 26 + 65) for i, c in enumerate(cipher))


def reading_text(doc, reading):
    """(file used, text holding the cipher words in capitals)"""
    measure = T / (doc + '_read_measure.txt')
    if measure.exists():
        return measure, measure.read_text(encoding='utf-8').split('# Measurement')[0]
    path = T / reading
    text = path.read_text(encoding='utf-8')
    if '## Reading' in text:
        body = text.split('## Reading', 1)[1].split('\n## ')[0]
    else:
        body = '\n'.join(l for l in text.splitlines() if l.startswith('>'))
    return path, body


def cipher_words(body):
    """[(word as written, letters, marked)] for the runs of capitals. Initials (W.) and the clear pronoun I are
    left out."""
    toks, out = body.split(), []
    for i, raw in enumerate(toks):
        if re.fullmatch(r'[A-Z]\.,?', raw):
            continue
        if raw == 'I' and i + 1 < len(toks) and re.search('[a-z]', toks[i + 1]):
            continue
        marked = '[?' in raw
        s = re.sub(r'\[[^\]?]*\]', '', raw)          # abbreviation expansions, clear [a]
        letters = re.sub('[^A-Za-z]', '', s)
        if letters and letters.isupper():
            out.append((raw, letters, marked))
    return out


def place(cipher, key, words):
    """Put each word where the key gives it letter for letter, in order. The key phase may change between words (a
    letter the clerk dropped or added), at a cost of 3 letters, so that a short word cannot force a change on its own.
    Returns (score, {word index: (start, phase)})."""
    k, n = len(key), len(cipher)
    plain = [decode(cipher, key[h:] + key[:h]) for h in range(k)]
    states = {(0, 0): (0.0, {})}                      # (end of last placed word, phase) -> best
    expected = 0
    for j, (_, letters, _) in enumerate(words):
        size = len(letters)
        new = dict(states)
        for h in range(k):
            for start in range(max(0, expected - 10), min(n - size, expected + 10) + 1):
                if plain[h][start:start + size] != letters:
                    continue
                for (end, h0), (score, got) in states.items():
                    if end > start:
                        continue
                    value = score + size - (3 if h != h0 else 0) - 0.01 * abs(start - expected)
                    state = (start + size, h)
                    if state not in new or value > new[state][0]:
                        new[state] = (value, {**got, j: (start, h)})
        states, expected = new, expected + size
    return max(states.values(), key=lambda v: v[0])


def count(doc, cipherfile, reading):
    cipher = cipher_letters(T / cipherfile)
    used, body = reading_text(doc, reading)
    words = cipher_words(body)
    (score, got), key = max(((place(cipher, key, words), key) for key in KEYS), key=lambda x: x[0][0])
    sure, holes = 0, []
    for j, (raw, letters, marked) in enumerate(words):
        if j in got and not marked:
            sure += 1
        else:
            holes.append(raw + (' (marked)' if marked else ' (letters not all given)'))
    phases = [got[j][1] for j in sorted(got)]
    changes = sum(a != b for a, b in zip([0] + phases, phases))
    agree = sum(len(words[j][1]) for j in got) / sum(len(w[1]) for w in words)
    return dict(doc=doc, key=key, letters=len(cipher), agree=agree, changes=changes,
                sure=sure, words=len(words), holes=holes, source=used.name)


def main():
    profile = json.loads((T / 'profile.json').read_text(encoding='utf-8'))
    readings = {t['doc']: t['reading'] for t in profile['outcome']['texts']}
    rows = [count(d['id'], d['length']['file'], readings[d['id']]) for d in profile['documents']]
    print('document\tkey\tcipher_letters\tletters_in_words_given\tphase_changes\tsure\tcipher_words\tsource')
    for r in rows:
        print('%s\t%s\t%d\t%.3f\t%d\t%d\t%d\t%s' % (r['doc'], r['key'], r['letters'], r['agree'], r['changes'], r['sure'],
                                              r['words'], r['source']))
    n, d = sum(r['sure'] for r in rows), sum(r['words'] for r in rows)
    print('total: %d documents, %d/%d cipher words sure = %.3f (truncated)' % (len(rows), n, d, n * 1000 // d / 1000))
    if '--holes' in sys.argv:
        for r in rows:
            print(r['doc'] + ': ' + '; '.join(r['holes']))


if __name__ == '__main__':
    main()
