"""The count of the three documents, from the word tables (<doc>_words.tsv), and the checks that tie them to the
transcription, the key and the reading.

    python targets/suriname1743/count.py           totals per document and overall
    python targets/suriname1743/count.py --check   also exit 1 on any mismatch below

A word table has one row per cipher word: its signs (as in the transcription), the key output (decode.py, first shape
of a braced sign), the status, whether it is counted as read, and the form it has in the reading.

Counted as read (counted = yes):
  read          the key gives a Dutch word, sign by sign, as the signs were settled on the image;
  read-merged   as read, through a sign this hand uses for two key values (key_1739_notes.md 1 and 6: y/Y = m or n,
                & = b or s, E or C = e or c in 1768, C/E in 1744); counted only when exactly one value gives a word;
  read-choice   (1768) a sign the settlers left between two shapes ({x/y}); only one of them gives a word;
  read-period   (1768) a period spelling or form the key gives as written (gewagen, ooverrompelen);
  read-joined   (1768) two words written as one, or one word over two tokens, each given by the key.
Holes (counted = no): read-1fix (one sign would have to change), choice (1743, 1744: rests on a sign not on the key
sheet or not certain on the image), gap (no word, or a letter the writer left out), gap-ambiguous (two values of a
merged sign both give a word: met/net, maar/naar ...).
Checks: the signs of every row are the transcription's; the key output is decode.py's; a counted word's reading is the
key's output under one choice of the merged or braced signs; every hole and only a hole is bracketed in the reading;
the reading's words, in order, are the table's."""
import csv, itertools, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode as D  # noqa: E402
sys.path.remove(HERE)

MERGE = {'1768': {'y': 'mn', 'Y': 'nm', '&': 'bs', 'E': 'ec'}, '1744': {}, '1743': {}}
COUNTED = {'read', 'read-merged', 'read-choice', 'read-period', 'read-joined'}


def fold(s):
    return ''.join({'v': 'u', 'j': 'i'}.get(c, c) for c in unicodedata.normalize('NFD', s.lower()) if c.isascii() and c.isalpha())


def rows(doc):
    return list(csv.DictReader(open(os.path.join(HERE, f'{doc}_words.tsv'), encoding='utf-8'), delimiter='\t'))


def options(doc, word):
    ch = []
    for s in D.signs(word):
        if isinstance(s, list): ch.append({D.value(x) for x in s})
        elif s in MERGE[doc]: ch.append(set(MERGE[doc][s]))
        else: ch.append({D.value(s)})
    return {fold(''.join(c)) for c in itertools.product(*ch)}


def reading_words(doc):
    out = []
    for l in open(os.path.join(HERE, f'{doc}_reading.md'), encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        out += [w.rstrip(';:') for w in l.split()]
    return out


def check(doc):
    probs = []
    tw = {}
    for ref, qty, toks in D.lines(doc):
        for k in D.cipher_tokens(doc, toks): tw[ref, k] = toks[k]
    R = rows(doc)
    keys = [(r['ref'], int(r['word'])) for r in R]
    if set(keys) != set(tw): probs.append(f'{doc}: table rows and transcription words differ ({len(set(keys) ^ set(tw))})')
    for r in R:
        k = (r['ref'], int(r['word']))
        if tw.get(k) != r['signs']: probs.append(f'{doc} {k}: signs {r["signs"]} not in the transcription')
        if D.first_value(r['signs']).replace(' ', '_') != r['key_output']: probs.append(f'{doc} {k}: key output is not decode.py\'s')
        hole = '[' in r['reading']
        if (r['counted'] == 'yes') != (r['status'] in COUNTED): probs.append(f'{doc} {k}: status {r["status"]} and counted disagree')
        if r['counted'] == 'yes':
            if hole: probs.append(f'{doc} {k}: counted word bracketed in the reading')
            if fold(r['reading']) not in options(doc, r['signs']): probs.append(f'{doc} {k}: reading {r["reading"]} is not a key output')
        elif not hole: probs.append(f'{doc} {k}: hole not bracketed in the reading')
    # the reading, word by word: figures in clear are skipped, a nomenclature phrase or joined word spans several words
    rw = [w for w in reading_words(doc) if not re.fullmatch(r'[\d/½¾¼:()\[\]]+', w)]
    tab = [w for r in R for w in r['reading'].replace('_', ' ').split()]
    if rw != tab:
        i = next((i for i, (a, b) in enumerate(zip(rw, tab)) if a != b), min(len(rw), len(tab)))
        probs.append(f'{doc}: reading and table differ at word {i}: {rw[i:i + 3]} / {tab[i:i + 3]}')
    return probs


def main(argv):
    tot = [0, 0]; probs = []
    for doc in D.DOCS:
        R = rows(doc); n = len(R); y = sum(r['counted'] == 'yes' for r in R)
        st = {}
        for r in R: st[r['status']] = st.get(r['status'], 0) + 1
        print(f'{doc}: {y} of {n} cipher words read ({y / n:.3f}); holes {n - y}; ' + ', '.join(f'{k} {v}' for k, v in sorted(st.items())))
        tot[0] += y; tot[1] += n
        if '--check' in argv: probs += check(doc)
    print(f'all: {tot[0]} of {tot[1]} ({tot[0] / tot[1]:.3f})')
    if '--check' in argv:
        for p in probs[:40]: print('  ' + p)
        print('check: ' + ('clean' if not probs else f'{len(probs)} problems'))
        return 1 if probs else 0
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
