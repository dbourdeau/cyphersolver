"""Adapter for docs/_replay.py: key.tsv applied to the cipher numbers of the letter, against its reading.

decryption_1675-04-10.tsv has one row per cipher word or code: its numbers in page order and the table they are in, set
by the last one-digit indicator before it in transcription_1675-04-10.txt (6 = A, 3 = B, 5 = C). One label per page side;
a word that runs over the page belongs to the side it starts on. The copyist runs words together, so words are counted
over the reading (DIVIDED = False). In the reading *{...}* is a code with its value, *[NNN]* an open code, and letters in
[ ] are not given by the numbers. [...] is a word lost from the letter: it has no numbers and stands outside the italics.

Run as a script it checks that the numbers of the table are those of the transcription and recounts words and holes.
"""
import csv, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DATE = '1675-04-10'
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': f'decryption_{DATE}.tsv (numbers of transcription_{DATE}.txt)',
           'reading': f'reading_{DATE}.md'}
IND = {'6': 'A', '3': 'B', '5': 'C', '9': 'D', '4': 'E'}


def load_key():
    letters, codes = {}, {}
    for line in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8'):
        line = line.rstrip('\r\n')
        if not line or line.startswith('#') or line.startswith('alphabet\t'):
            continue
        a, code, value, kind = line.split('\t')[:4]
        if kind == 'nomenclator':
            codes[code] = value or None
        else:
            letters[IND[a], code] = value
    return letters, codes


def rows():
    with open(os.path.join(HERE, f'decryption_{DATE}.tsv'), encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def mechanical():
    letters, codes = load_key()
    out = {}
    for r in rows():
        words = out.setdefault(r['scan'] + r['side'], [])
        if r['kind'] == 'code':
            words.append([(r['numbers'], codes.get(r['numbers']))])
        else:
            words.append([(r['table'] + n, letters.get((r['table'], n))) for n in r['numbers'].split(',')])
    return list(out.items())


def reading():
    txt = open(os.path.join(HERE, f'reading_{DATE}.md'), encoding='utf-8').read().replace('\r', '')
    body = txt.split('\n## Reading\n', 1)[1].split('\n## ', 1)[0]
    res = {}
    for part in re.split(r'\*\*\[(?=\d{4}[LR]\]\*\*)', body)[1:]:
        label, text = part[:5], part[8:]
        spans = [re.sub(r'\[\d{3}\]', ' # ', s).replace('{', ' ').replace('}', ' ') for s in re.findall(r'\*([^*]+)\*', text)]
        if spans:
            res[label] = ' '.join(spans)
    return res


def transcribed():
    """(scan side, table, number) for every cipher number of the transcription, in order."""
    out, side, table = [], None, None
    for line in open(os.path.join(HERE, f'transcription_{DATE}.txt'), encoding='utf-8'):
        if line.startswith('@'):
            side = line[1:].strip()
            continue
        for n in re.findall(r'\d+', re.sub(r'<[^>]*>', ' ', line)):
            if len(n) == 1:
                table = IND[n]
            else:
                out.append((side, '-' if len(n) == 3 else table, n))
    return out


if __name__ == '__main__':
    R = rows()
    mine = [(r['table'], n) for r in R for n in r['numbers'].split(',')]
    same = mine == [(t, n) for _, t, n in transcribed()]
    with open(os.path.join(HERE, f'reading_{DATE}.md'), encoding='utf-8') as f:
        lost = f.read().split('\n## Reading\n', 1)[1].split('\n## ', 1)[0].count('[...]')
    w, h = len(R) + lost, sum('[' in r['reading'] for r in R) + lost
    t = json.load(open(os.path.join(HERE, 'profile.json'), encoding='utf-8'))['outcome']['texts'][0]
    ok = same and (w, h) == (t['cipher_words'], t['holes']) and round((w - h) / w, 4) == t['read_share']
    print(f"numbers of the table = numbers of the transcription: {same} ({len(mine)})")
    print(f"{w} cipher words, {h} holes ({lost} of them lost words), read share {(w - h) / w:.4f}")
    print('result:', 'ok' if ok else 'DIFFERS')
    raise SystemExit(0 if ok else 1)
