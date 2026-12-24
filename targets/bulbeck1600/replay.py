"""Bülbeck cipher (catalogue 11859): simple substitution, key.tsv, applied to transcription.txt (made from the scans).

mechanical() and reading() are the interface of docs/_replay.py. decode.py writes decryption.txt with the same functions,
and make_profile.py / make_validation.py count from them, so the counts come from the transcription and the line readings.
"""
import os, re, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt (signs from the scans)',
           'reading': 'lines_<page>.md (the reading line by line; the ⟦ ⟧ words of each line)'}
DOCS = ['f105r', 'f114r', 'f114v', 'f115r', 'f115v', 'f191r', 'f117r', 'f118r', 'c8f370v', 'c8f360v', 'v2f129r', 'words']
DIVIDERS = ',.:'
RUN_ON = '=-'          # a word ending so runs on into the first cipher word of the next line


def key():
    rows = open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().split('\n')[1:]
    return {r.split('\t')[0]: r.split('\t')[1] for r in rows if r}


def units(w):
    """Signs of a written word; a combining mark stays with its sign; dividers and run-on marks are dropped."""
    out, i = [], 0
    while i < len(w):
        u = w[i]; i += 1
        while i < len(w) and unicodedata.combining(w[i]):
            u += w[i]; i += 1
        if u not in DIVIDERS + RUN_ON:
            out.append(u)
    return out


def value(u, K):
    """The key's value for a sign: the sign as written (7̄), else the sign without its diacritic (two dots)."""
    if u in K:
        return K[u]
    base = ''.join(c for c in u if not unicodedata.combining(c))
    return K.get(base)


def lines():
    """[(doc, label, [written cipher words])] in the order of transcription.txt; clear text in [ ] is left out."""
    out = []
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if line.startswith('#') or ': ' not in line:
            continue
        lab, rest = line.rstrip('\n').split(': ', 1)
        rest = re.sub(r'\[[^\]]*\]', ' ', rest)
        out.append((lab.split('.')[0], lab, [w for w in rest.split() if units(w)]))
    return out


def words():
    """[(label, written word)] with run-on words joined to the first word of the next line (labelled by their first line)."""
    out, carry = [], None
    for doc, lab, ws in lines():
        for w in ws:
            if carry is not None:
                if carry[0].split('.')[0] != doc:
                    raise ValueError(f'run-on word {carry} crosses a page')
                w = carry[1].rstrip(RUN_ON) + w
                lab_w = carry[0]
                carry = None
            else:
                lab_w = lab
            if w[-1] in RUN_ON:
                carry = (lab_w, w)
                continue
            out.append((lab_w, w))
    if carry:
        raise ValueError(f'run-on word at the end: {carry}')
    return out


def mechanical():
    """Cipher words only, per line label; clear text (in [ ]) is left out."""
    K = key()
    by = {}
    order = []
    for lab, w in words():
        if lab not in by:
            by[lab] = []; order.append(lab)
        by[lab].append([(u, value(u, K)) for u in units(w)])
    return [(lab, by[lab]) for lab in order]


def reading():
    """{label: the words inside ⟦ ⟧ on that line of lines_<page>.md}."""
    res = {}
    for d in DOCS:
        lab = None
        for line in open(os.path.join(HERE, f'lines_{d}.md'), encoding='utf-8'):
            m = re.match(r'## (\S+)', line)
            if m:
                lab = m.group(1); continue
            if lab and '⟦' in line:
                res[lab] = ' '.join(re.findall(r'⟦([^⟧]*)⟧', line))
                lab = None
    return res


def reading_words(text):
    """The words of a line reading, split on spaces; a hole mark [..] is one word."""
    return [w for w in text.split() if re.search(r'[^\W\d_]|\[\.\.\]', w)]


def is_hole(w):
    """Unread [..], guessed [?x] or with a supplied letter [x] (README: read bar)."""
    return '[' in w


def counts():
    """{doc: (cipher words, holes)}, pairing each mechanical word with the reading word in the same place."""
    mech = dict(mechanical()); rd = reading()
    c = {d: [0, 0] for d in DOCS}
    for lab, ws in mech.items():
        r = reading_words(rd.get(lab, ''))
        if len(r) != len(ws):
            raise ValueError(f'{lab}: {len(ws)} cipher words but {len(r)} reading words: {r}')
        d = lab.split('.')[0]
        c[d][0] += len(ws)
        c[d][1] += sum(is_hole(x) for x in r)
    return {d: tuple(v) for d, v in c.items()}


if __name__ == '__main__':
    for lab, ws in mechanical():
        print(f"{lab}: " + ' '.join(''.join(v or '?' for _, v in w) for w in ws))
