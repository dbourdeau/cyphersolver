"""Adapter for docs/_replay.py: key.tsv applied to the signs of the two transcriptions, against the two readings.

One label per document. In the letter a cipher word is what stands between two double spaces in the transcription, as on the
page. The note does not part *obgeto* from *inocente*; there the words are those of decryption_1864_note.tsv, and the script
checks that its groups are those of the transcription in order. In the readings *...* is cipher and [ ] what the key does
not give.

Run as a script it checks transcription, decryption tables and key against each other and recounts words and holes.
"""
import csv, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_1864-07-26.txt, transcription_1864_note.txt',
           'reading': 'reading_1864-07-26.md, reading_1864_note.md'}
DOCS = {'1864-07-26': ('book', 'signs'), '1864_note': ('syllable', 'groups')}


def path(name):
    return os.path.join(HERE, name)


def text(name):
    with open(path(name), encoding='utf-8') as f:
        return f.read().replace('\r', '')


def key(cipher):
    rows = [l.split('\t') for l in text('key.tsv').splitlines() if l and not l.startswith('#')][1:]
    return {r[1]: r[2] or None for r in rows if r[0] == cipher}


def transcribed(doc):
    t = '\n'.join(l for l in text(f'transcription_{doc}.txt').split('\n') if not l.startswith('#'))
    if doc == '1864-07-26':
        t = t.split('[cipher passage, line by line]')[1].split('[end of the cipher passage]')[0]
        return [m.split(' ') for m in re.findall(r'\d+/\d+(?: \d+/\d+)*', t)]
    groups = re.findall(r'\d+', t.split('@1')[1].split('@2')[0].split('Diga', 1)[1])
    words = [r['groups'].split() for r in table(doc)]
    return words if [g for w in words for g in w] == groups else [groups]


def table(doc):
    with open(path(f'decryption_{doc}.tsv'), encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def mechanical():
    out = []
    for doc, (cipher, _) in DOCS.items():
        k = key(cipher)
        out.append((doc, [[(s, k[s]) for s in w] for w in transcribed(doc)]))
    return out


def spans(name):
    return re.findall(r'(?<!\*)\*([^*\n]+)\*(?!\*)', text(name).split('\n## Reading\n', 1)[1].split('\n## ', 1)[0])


def reading():
    return {doc: ' '.join(re.sub(r'\[[\d/ ]+\]', ' [...] ', s) for s in spans(f'reading_{doc}.md')) for doc in DOCS}


if __name__ == '__main__':
    ok = True
    texts = {t['doc']: t for t in json.loads(text('profile.json'))['outcome']['texts']}
    for doc, (cipher, col) in DOCS.items():
        k, rows, words = key(cipher), table(doc), transcribed(doc)
        same = [r[col].split() for r in rows] == words
        out = [('' if cipher == 'book' else '-').join(k[s] or '_' for s in w) for w in words]
        keyed = out == [r['key output'] for r in rows]
        shown = ' '.join(spans(f'reading_{doc}.md')) == ' '.join(r['reading'] for r in rows)
        w, h = len(rows), sum('[' in r['reading'] for r in rows)
        t = texts[doc]
        good = same and keyed and shown and (w, h) == (t['cipher_words'], t['holes']) and round((w - h) / w, 4) == t['read_share']
        ok = ok and good
        n = [s for x in words for s in x]
        print(f'{doc}: {len(n)} signs, {len(set(n))} different; {w} cipher words, {h} holes, read share {(w - h) / w:.4f};',
              f'table = transcription: {same}, = key: {keyed}, = reading: {shown}')
    print('result:', 'ok' if ok else 'DIFFERS')
    raise SystemExit(0 if ok else 1)
