"""The count of the three documents, from the word tables (<doc>_words.tsv), and the checks that tie them to the
transcription, the key and the reading.

    python targets/suriname1743/count.py           totals per document and overall
    python targets/suriname1743/count.py --check   also exit 1 on any mismatch below

A word table has one row per cipher word: its signs (as in the transcription), the key output (decode.py, first shape
of a braced sign), the status, whether it is counted as read, and the form it has in the reading.

Counted as read (counted = yes):
  read          the key gives a Dutch word, sign by sign, as the signs were settled on the image;
  read-merged   as read, through a sign this hand uses for two key values (key_1739_notes.md 1, 4 and 6: y/Y = m or n,
                & = b or s, E or C = e or c in 1768; C/E in 1744; on inv. 274 scans 214 and 771-773 also r = t or d);
                counted only when exactly one value gives a word, or every value gives the same word in another spelling;
  read-choice   rests on a sign the settlers left between two shapes ({x/y}) where only one gives a word, or on a form not on
                the key sheet taken as a key sign (key_1739_notes.md 3, 8 and 9: capital O = o, [TL] = the h-sign, [i] = i);
  read-period   a period spelling, form or abbreviation the key gives as written (gewagen, genommerde, get: for geteekend);
  read-joined   (1768) two words written as one, or one word over two tokens, each given by the key;
  read-shape    (1768) a word where both values of y/Y gave a word, settled by the shape of the sign: two blind sorters
                agreed on its value under a shape rule that passed a held-back test (shape_test.md); the decisions are
                in shape_decisions.tsv (ref, word, sign position, value). A sign is used only when it is decided by shape:
                every two-valued y/Y sign of the word (each one listed for it in shape_decisions.tsv) must be decided, and a
                word with an undecided sign stays a hole.
Holes (counted = no): read-1fix (one sign would have to change), choice (a sign not certain on the image), gap (no word,
or a letter the writer left out or added), gap-ambiguous (two values of a merged sign both give a word: met/net, de/te ...).
Checks: the signs of every row are the transcription's; the key output is decode.py's; a counted word's reading is the
key's output under one choice of the merged or braced signs; every hole and only a hole is bracketed in the reading;
a read-shape word's reading is the key's output with its y/Y signs fixed as shape_decisions.tsv decides them, it has at
least one listed sign, every listed sign is decided (m or n, none undecided), and those decisions exclude a value the word
had before; the reading's words, in order, are the table's."""
import csv, itertools, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode as D  # noqa: E402
sys.path.remove(HERE)

MERGE = {'1768': {'y': 'mn', 'Y': 'nm', '&': 'bs', 'E': 'ec'}, '1744': {}, '1743': {}, 'aug1744': {}, 'nov12': {}}
# inv. 274 scans 214, 771, 772 and 773: C and E one sign (c, e), and every v-like sign was typed r, for t or d (key_1739_notes.md 1, 4)
PAGE_MERGE = {p: {'C': 'ce', 'E': 'ec', 'r': 'td'} for p in ('0214R', '0771L', '0772R', '0773L')}
# forms not on the key sheet, taken as key signs (key_1739_notes.md 3, 8, 9); a word resting on one is read-choice
CHOICE = {'O': 'r', '[TL]': 'h', '[i]': 'i'}
COUNTED = {'read', 'read-merged', 'read-choice', 'read-period', 'read-joined', 'read-shape'}


def fold(s):
    return ''.join({'v': 'u', 'j': 'i'}.get(c, c) for c in unicodedata.normalize('NFD', s.lower()) if c.isascii() and c.isalpha())


def rows(doc):
    return list(csv.DictReader(open(os.path.join(HERE, f'{doc}_words.tsv'), encoding='utf-8'), delimiter='\t'))


def sign_values(doc, ref, s):
    merge = PAGE_MERGE.get(ref.split()[0], MERGE[doc])
    if s in merge: return set(merge[s])
    if s in CHOICE: return {CHOICE[s]}
    return {D.value(s)}


def raw_options(doc, word, ref=''):
    ch = []
    for s in D.signs(word):
        if isinstance(s, list): ch.append(set().union(*(sign_values(doc, ref, x) for x in s)))
        else: ch.append(sign_values(doc, ref, s))
    return sorted({''.join(c) for c in itertools.product(*ch)})


def options(doc, word, ref=''):
    return {fold(o) for o in raw_options(doc, word, ref)}


def shape_decisions():
    """{(ref, word): {sign position (1-based, as decode.signs counts): 'm', 'n' or 'undecided'}} from shape_decisions.tsv"""
    out = {}
    for r in csv.DictReader(open(os.path.join(HERE, 'shape_decisions.tsv'), encoding='utf-8'), delimiter='\t'):
        out.setdefault((r['ref'], int(r['word'])), {})[int(r['pos'])] = r['decided']
    return out


def shape_options(doc, word, ref, decided):
    """options() with each shape-decided y/Y sign fixed to its decided value"""
    ch = []
    for i, s in enumerate(D.signs(word), 1):
        if decided.get(i) in ('m', 'n'): ch.append({decided[i]}); continue
        if isinstance(s, list): ch.append(set().union(*(sign_values(doc, ref, x) for x in s)))
        else: ch.append(sign_values(doc, ref, s))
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
    SD = shape_decisions()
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
            if fold(r['reading']) not in options(doc, r['signs'], r['ref']): probs.append(f'{doc} {k}: reading {r["reading"]} is not a key output')
        elif not hole: probs.append(f'{doc} {k}: hole not bracketed in the reading')
        if r['status'] == 'read-shape':
            dec = SD.get(k, {})
            for i, v in dec.items():
                s = D.signs(r['signs'])[i - 1]
                if not ({'y', 'Y'} & set(s if isinstance(s, list) else [s])): probs.append(f'{doc} {k}: shape decision at sign {i} is not a y/Y')
            und = sorted(i for i, v in dec.items() if v not in ('m', 'n'))
            if und: probs.append(f'{doc} {k}: read-shape with an undecided y/Y sign (sign {", ".join(map(str, und))}); it must stay a hole')
            so = shape_options(doc, r['signs'], r['ref'], dec)
            if doc != '1768' or not any(v in ('m', 'n') for v in dec.values()): probs.append(f'{doc} {k}: read-shape with no shape-decided sign')
            elif fold(r['reading']) not in so: probs.append(f'{doc} {k}: reading {r["reading"]} is not a value combination the shapes decide')
            elif so == options(doc, r['signs'], r['ref']): probs.append(f'{doc} {k}: the shape decisions exclude nothing')
    if doc == '1768' and set(SD) - set(keys): probs.append(f'{doc}: shape_decisions.tsv names words not in the table ({len(set(SD) - set(keys))})')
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
