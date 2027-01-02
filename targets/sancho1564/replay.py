"""Adapter for docs/_replay.py: key.tsv on the four transcriptions, compared with the Spanish readings.

The reading gives an unread passage as [... N], N words by estimate. The signs of such a passage go in as open units,
so that they are not matched with the words beside it: where the reading has a hole, the signs between the sure
words before it and after it (a run of three letters or more that agrees with the key) are left out of the comparison.
Every letter outside these passages is compared.
"""
import difflib, pathlib, re, unicodedata
H = pathlib.Path(__file__).resolve().parent
DOCS = ['f22r', 'f22v', 'f23r', 'f25r']
DIVIDED = False      # the readings divide some words in another way than the transcription
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_<id>.txt', 'reading': 'reading_<id>.md'}
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l.strip())
HOLE = re.compile(r'\[\.\.\.[^\]]*\]')


def text(doc):
    t = re.sub(r'<!--.*?-->', ' ', (H / f'reading_{doc}.md').read_text(encoding='utf-8'), flags=re.S)
    return ' '.join(l for l in t.splitlines() if not l.startswith('#')).replace('[?', '[').replace('/', ' ')


def letters(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c == '\0' or c.isascii() and c.isalpha())
    return s.replace('v', 'u').replace('j', 'i')


def mechanical():
    out = []
    for doc in DOCS:
        words = []
        for l in (H / f'transcription_{doc}.txt').read_text(encoding='utf-8').splitlines():
            m = re.match(r'L\d+:\s*(.*)', l)
            for w in (m[1].split('|') if m else []):
                units = [(t, KEY.get(t)) for t in w.split() if t != '/']
                if units: words.append(units)
        key_out = ''.join(letters(v) if v else '?' for w in words for _, v in w)
        read = letters(HOLE.sub('\0', text(doc)))
        blocks = [b for b in difflib.SequenceMatcher(None, read, key_out, autojunk=False).get_matching_blocks() if b.size >= 3]
        open_ = set()
        for i, c in enumerate(read):
            if c != '\0': continue
            before = [b for b in blocks if b.a + b.size <= i]
            after = [b for b in blocks if b.a > i]
            open_ |= set(range(before[-1].b + before[-1].size if before else 0, after[0].b if after else len(key_out)))
        n, W = 0, []
        for w in words:
            whole = all(n + k in open_ for k in range(len(w)))      # only whole words are left out
            W.append([(u, None if whole else v) for u, v in w])
            n += len(w)
        out.append((doc, W))
    return out


def reading():
    return {doc: HOLE.sub(' [..] ', text(doc)).replace('me [he] p', 'me p') for doc in DOCS}      # [he]: a word supplied whole, no signs
