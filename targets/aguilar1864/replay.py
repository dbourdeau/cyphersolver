"""Adapter for docs/_replay.py: key.tsv applied to the signs of the transcription, against the reading.

The note does not part *obgeto* from *inocente*; the words are those of decryption.tsv,
and the script checks that its groups are those of the transcription in order. In the reading *...* is cipher and [ ] what the key does not give.

Run as a script it checks transcription, decryption table and key against each other and recounts words and holes.
"""
import csv, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
TRANSCRIPTION, TABLE, READING = 'transcription.txt', 'decryption.tsv', 'reading.md'
SOURCES = {'key': 'key.tsv', 'transcription': TRANSCRIPTION, 'reading': READING}
DOC, COLUMN, JOIN = '1864_note', 'groups', '-'


def text(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return f.read().replace('\r', '')


def key():
    rows = [l.split('\t') for l in text('key.tsv').splitlines() if l and not l.startswith('#')][1:]
    return {r[0]: r[1] or None for r in rows}


def table():
    with open(os.path.join(HERE, TABLE), encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def transcribed():
    t = '\n'.join(l for l in text(TRANSCRIPTION).split('\n') if not l.startswith('#'))
    groups = re.findall(r'\d+', t.split('@1')[1].split('@2')[0].split('Diga', 1)[1])
    words = [r['groups'].split() for r in table()]
    return words if [g for w in words for g in w] == groups else [groups]


def mechanical():
    k = key()
    return [(DOC, [[(s, k[s]) for s in w] for w in transcribed()])]


def spans():
    return re.findall(r'(?<!\*)\*([^*\n]+)\*(?!\*)', text(READING).split('\n## Reading\n', 1)[1].split('\n## ', 1)[0])


def reading():
    return {DOC: ' '.join(re.sub(r'\[[\d/ ]+\]', ' [...] ', s) for s in spans())}


if __name__ == '__main__':
    k, rows, words = key(), table(), transcribed()
    same = [r[COLUMN].split() for r in rows] == words
    keyed = [JOIN.join(k[s] or '_' for s in w) for w in words] == [r['key output'] for r in rows]
    shown = ' '.join(spans()) == ' '.join(r['reading'] for r in rows)
    w, h = len(rows), sum('[' in r['reading'] for r in rows)
    t = {t['doc']: t for t in json.loads(text('profile.json'))['outcome']['texts']}[DOC]
    ok = same and keyed and shown and (w, h) == (t['cipher_words'], t['holes']) and round((w - h) / w, 4) == t['read_share']
    n = [s for x in words for s in x]
    print(f'{DOC}: {len(n)} signs, {len(set(n))} different; {w} cipher words, {h} holes, read share {(w - h) / w:.4f};',
          f'table = transcription: {same}, = key: {keyed}, = reading: {shown}')
    print('result:', 'ok' if ok else 'DIFFERS')
    raise SystemExit(0 if ok else 1)
