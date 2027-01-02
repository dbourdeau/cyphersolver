"""Key replay for macdonald1890_caron, and a self-check of the folder.

    python3 docs/_replay.py macdonald1890_caron --check     # the repository's replay: reading against key output
    python3 targets/macdonald1890_caron/replay.py           # this file: hashes, key arithmetic, decryption, word counts

The telegram probably of 21 July 1890 from Sir John A. Macdonald to Sir Adolphe Caron has one clear sentence and eleven code words.
The telegram of 1 March 1891 from Victor Chateauvert to Macdonald has two clear sentences and four code words.
A code word is one word of Slater's Telegraphic Code; key.tsv gives, for each word as it stands on the document, the
Slater word, its printed number, the private number and the plain word printed at code number - private number. The
cipher marks word division (one code word, one plain word), so DIVIDED is True. Only the message body is replayed:
the address, the date, the signature and the clerk's notes are clear text.
"""
import os, re, sys, json, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
# (doc tag, label, first and last body line of the transcription, 1-based, comment lines not counted)
DOCS = [('caron', 'Macdonald to Caron, probably 21 July 1890', (3, 6)),
        ('chateauvert', 'Chateauvert to Macdonald, 1 March 1891', (3, 4))]
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': ', '.join(f'transcription_{d}.txt' for d, _, _ in DOCS),
           'reading': ', '.join(f'reading_{d}.md' for d, _, _ in DOCS)}


def _read(name):
    return open(os.path.join(HERE, name), encoding='utf-8').read().replace('\r', '')


def _norm(tok):
    return re.sub(r'[^a-z]', '', tok.replace('(?)', '').lower())


def key(doc=None):
    rows = [l.split('\t') for l in _read('key.tsv').split('\n') if l.strip() and not l.startswith('#')]
    out = [dict(zip(rows[0], r)) for r in rows[1:]]
    return [r for r in out if doc is None or r['doc'] == doc]


def lines(doc):
    return [l for l in _read(f'transcription_{doc}.txt').split('\n') if l.strip() and not l.startswith('#')]


def tokens(doc):
    """[(line number, token as written, row of key.tsv or None)] for the whole transcription. A word broken over two
    lines (written with a hyphen at the line end) is one token, placed on its first line. A token is a code word when
    it stands in the body, at or after the first code word, and key.tsv has it for this document."""
    k = {_norm(r['as_written']): r for r in key(doc) if r['read'] != 'alternative'}
    body = next(b for d, _, b in DOCS if d == doc)
    raw = []
    for li, l in enumerate(lines(doc), 1):
        for t in l.replace('//', ' ').split():
            if raw and raw[-1][1].endswith('-'):
                raw[-1] = (raw[-1][0], raw[-1][1][:-1] + t)
            else:
                raw.append((li, t))
    out, started = [], False
    for li, t in raw:
        row = None
        if body[0] <= li <= body[1] and _norm(t) in k:
            started = True
            row = k[_norm(t)]
        out.append((li, t, row if started else None))
    return out


def mechanical():
    """Compare cipher words only. Clear text is preserved in the full line-by-line output."""
    res = []
    for doc, label, body in DOCS:
        words = []
        for li, t, row in tokens(doc):
            if not body[0] <= li <= body[1]:
                continue
            if row:
                words.append([(row['code_word'], row['plain_word'])])
        res.append((label, words))
    return res


def _section(doc):
    return _read(f'reading_{doc}.md').split('\n## Reading\n', 1)[1].split('\n## ', 1)[0]


def reading():
    out = {}
    for doc, label, _ in DOCS:
        out[label] = ' '.join(re.findall('⟦([^⟧]*)⟧', _section(doc))).replace('\n', ' ')
    return out


def counts(doc):
    """cipher words and holes of the reading: words inside the cipher marks; a word carrying [ ] is a hole."""
    words = []
    for span in re.findall('⟦([^⟧]*)⟧', _section(doc)):
        words += span.split()
    return len(words), sum('[' in w for w in words)


def key_output(doc):
    """The transcription with every code word replaced by the key's plain word in capitals, line by line."""
    by = {}
    for li, t, row in tokens(doc):
        by.setdefault(li, []).append(t if not row else '[?' + row['plain_word'].upper() + ']' if row['read'] == 'corrected' else row['plain_word'].upper())
    return [' '.join(by.get(li, [])) or '(the line holds only the end of a word begun on the line above)'
            for li in range(1, len(lines(doc)) + 1)]


if __name__ == '__main__':
    ok = _read("SHA256SUMS") == _read("SHA256SUMS.txt")
    for line in _read('SHA256SUMS').split('\n'):
        if not line.strip():
            continue
        h, name = line.split('  ', 1)
        got = hashlib.sha256(open(os.path.join(HERE, name), 'rb').read().replace(b'\r', b'')).hexdigest()
        if got != h:
            ok = False; print('hash differs:', name)
    print('1. SHA256SUMS:', 'verified' if ok else 'DIFFERS')
    ar = all((int(r['code_number']) - int(r['key']) - 1) % 25000 + 1 == int(r['plain_number']) for r in key())
    ok &= ar
    print('2. key.tsv: code number - key = plain number in every row:', 'ok' if ar else 'DIFFERS')
    prof = json.load(open(os.path.join(HERE, 'profile.json'), encoding='utf-8'))
    for doc, label, _ in DOCS:
        dec = [l[3:] for l in _read(f'decryption_{doc}.txt').split('\n') if l.startswith('K  ')]
        d3 = dec == key_output(doc)
        ok &= d3
        print(f'3. {doc}: decryption file equals the key output, line by line:', 'ok' if d3 else 'DIFFERS')
        w, h = counts(doc)
        ncode = sum(1 for _, _, row in tokens(doc) if row)
        t = next(x for x in prof['outcome']['texts'] if x['reading'] == f'reading_{doc}.md')
        c4 = (w, h) == (t['cipher_words'], t['holes']) and round((w - h) / w, 3) == t['read_share'] and w == ncode
        marks = [word.startswith('[') for word in reading()[label].split()]
        c4 &= marks == [r["read"] in ("doubtful", "corrected") for _, _, r in tokens(doc) if r]
        ok &= c4
        print(f"4. {doc}: {ncode} code words in the transcription; reading: {w} cipher words, {h} holes, read share "
              f"{(w - h) / w:.3f} (profile: {t['cipher_words']}, {t['holes']}, {t['read_share']}):", 'ok' if c4 else 'DIFFERS')
    tw = [counts(doc) for doc, _, _ in DOCS]
    share = round(sum(w - h for w, h in tw) / sum(w for w, _ in tw), 3)
    c5 = share == prof['outcome']['fraction_read']
    ok &= c5
    print(f"5. all: {sum(w - h for w, h in tw)} of {sum(w for w, _ in tw)} cipher words, {share} (profile: {prof['outcome']['fraction_read']}):", 'ok' if c5 else 'DIFFERS')
    print('result:', 'ok' if ok else 'DIFFERS')
    raise SystemExit(0 if ok else 1)
