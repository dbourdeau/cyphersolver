"""Replay the fixed NATISK pairs. Every run gives the aligned input and one sign per pair.

Run from the repository root:  python3 targets/natisk1920/replay.py
Checks the table built from the Polish glosses on 6978 (pp. 72-74), its test on the 6980 gloss, the independent
copies, every telegram's pair output and exact words, the 6978 middle passage (telegrams/6978), and the measured
cipher words and holes of each telegram, which must match profile.json."""
from pathlib import Path
import csv
import json
import random
import re
import sys

TARGET = Path(__file__).resolve().parent
KEYS = json.loads((TARGET / 'frozen/key.json').read_text())
KEY = KEYS['after_gloss']
assert {**KEYS['sibling'], '64':'щ'} == KEY

def split_pairs(text):
    return [text[i:i+2] for i in range(0, len(text), 2)]

def digitstream(text):
    return ''.join(re.findall(r'[0-9?]+', text))

def sources(doc):
    """Yield (run label, digits); short fields remain literal except in 6991 (marked padding)."""
    if doc in (6980, 7078):
        with (TARGET / 'frozen' / f'{doc}.tsv').open() as handle:
            rows = [r['groups'] for r in csv.DictReader(handle, delimiter='\t')]
        if doc == 7078:
            text = ' '.join(rows)
            runs = re.split(r'(?<=40000) |(?<=62000) | tocka |(?<=76000) |(?<=70000) | tocka$', text)
            return {str(i):digitstream(r) for i,r in enumerate(runs) if digitstream(r)}
        # Docket preface and the deciphered opening are retained in the literal.
        text = ' '.join(rows[3:])
        repeated = '71253 76385 33432 75346 26267 12125 sn '
        assert text.count(repeated) == 1
        parts = re.split(r'\s+(?:tire|zpt|toek|tok)\s+', text.replace(repeated, ''))
        assert len(parts) == 8
        runs = {'opening':digitstream(' '.join(rows[:3]))}
        for i, part in enumerate(parts):
            if i == 4:
                before, after = part.split(' 1 53623')
                runs['4a'], runs['4b'] = digitstream(before), '53623'+digitstream(after)
            elif i == 6:
                assert part.count('162320') == 1
                runs[str(i)] = digitstream(part.replace('162320','62320'))
            else:
                runs[str(i)] = digitstream(part)
        return runs
    lines = (TARGET / 'frozen' / f'{doc}.txt').read_text().splitlines()
    rows = [l.split() for l in lines if l.strip() and not l.startswith('#')]
    if doc == 6991:
        runs, fields = [], []
        for line in lines:
            if line.startswith('#'):
                if fields:
                    runs.append(''.join(x.ljust(5, '?') for x in fields))
                    fields = []
            else:
                fields.extend(line.split())
        if fields:
            runs.append(''.join(x.ljust(5, '?') for x in fields))
        return {str(i):v for i,v in enumerate(runs)}
    if doc == 6993:
        groups = [g for r in rows for g in r]
        a, b = groups.index('31???'), groups.index('[tocka]')
        c, e = groups.index('6200'), groups.index('[tocka]', b+1)
        parts = [groups[:a+1],groups[a+1:b],groups[b+1:c+1],groups[c+1:e],groups[e+1:]]
        return {str(i):''.join(r) for i,r in enumerate(parts)}
    if doc == 7000:
        return {'opening':''.join(g for row in rows[:6] for g in row),
                'body':''.join(g for row in rows[6:] for g in row)}
    return {str(i):''.join(row) for i,row in enumerate(rows)}  # 7001, row starts retained

def gloss_test():
    # Recover the antecedent table solely from annotated letters in 670/2.
    candidates = {}
    for stage in ('anchors', 'holdout'):
        with (TARGET/'evidence'/f'sibling-gloss-{stage}.tsv').open() as handle:
            for r in csv.DictReader(handle, delimiter='\t'):
                for token, char in zip(r['pairs'].split(), r['reading'].replace(' ',''), strict=True):
                    candidates.setdefault(token,set()).add(char)
        agreed = {k:next(iter(v)) for k,v in candidates.items() if len(v)==1}
        if stage == 'anchors':
            initial = agreed
    assert {**agreed, **initial} == KEYS['sibling']

    with (TARGET/'evidence/6980-gloss.tsv').open() as handle:
        lines = [(r['pairs'].split(), r['reading']) for r in csv.DictReader(handle, delimiter='\t')]
    def score(rows):
        return sum(KEYS['sibling'].get(p)==ch for ps, word in rows for p,ch in zip(ps,word))
    assert all(len(ps)==len(word) for ps,word in lines)
    rng = random.Random(6980)
    scores = []
    for _ in range(1000):
        shuffled = []
        for pairs, word in lines:
            pairs = pairs.copy()
            rng.shuffle(pairs)
            shuffled.append((pairs, word))
        scores.append(score(shuffled))
    assert score(lines) == 37 and max(scores)==15
    print('6980 prior table, gloss:', score(lines), 'of', sum(len(w) for _,w in lines),
          'letters; maximum in 1000 shuffles:', max(scores))

def main():
    measured = {}
    gloss_test()
    for doc in (6980,7078):
        blind = json.loads((TARGET/'evidence'/f'blind_{doc}.json').read_text())
        with (TARGET/'frozen'/f'{doc}.tsv').open() as h:
            lines = [r['groups'] for r in csv.DictReader(h,delimiter='\t')]
        if doc == 7078:
            assert ' '.join(lines).split() == blind['all_37_body_tokens_blind']
            print('7078 independent transcription: 39/39 tokens')
        else:
            # Trace exactly the three disagreements in the unglossed strips.
            source = ' '.join(lines[3:]).replace('763 85','76385').replace('59 810','59810').split()
            source.remove('1')
            source[source.index('46518')] = '45318'
            source[source.index('162320')] = '62320'
            assert source == blind['all_body_tokens_after_natisk_blind'][23:]
            print('6980 independent copy: three disputed readings on the unglossed strips')
    for doc in (6980,6991,6993,7000,7001,7078):
        folder = TARGET/'telegrams'/str(doc)
        rows = ['run\tpaired_source\tliteral']
        streams = {}
        for n, source in sources(doc).items():
            pairs = split_pairs(source)
            literal = ''.join(KEY.get(p,'#') for p in pairs)
            streams[n] = literal
            rows.append(f'{n}\t{" ".join(pairs)}\t{literal}')
        if doc==7001:
            streams['body'] = ''.join(streams.values())
        text = '\n'.join(rows)+'\n'
        path = folder/'decryption.tsv'
        if '--write' in sys.argv:
            path.write_text(text)
        assert path.read_text()==text
        with (folder/'strict_words.tsv').open() as handle:
            words = list(csv.DictReader(handle, delimiter='\t'))
        seen = set()
        for w in words:
            stream = w['stream']
            start, end = int(w['start']), int(w['end'])
            assert streams[stream][start:end] == w['word'], w
            span = {(stream,i) for i in range(start,end)}
            assert span and seen.isdisjoint(span)
            seen.update(span)
        print(doc, len(words), 'exact unglossed tokens')
        # 7001: the rows restart the pairs, and its words are counted on the joined body; elsewhere the glossed
        # opening of 6980 (and the opening lines of 7000) stay out of the count
        selected = {'body': streams['body']} if doc == 7001 else {k: v for k, v in streams.items() if k != 'opening'}
        measured[str(doc)] = measure(selected, words)
    measured['6978'] = check_6978()
    profile = json.loads((TARGET / 'profile.json').read_text())
    counted = read = 0
    for t in profile['outcome']['texts']:
        n, h = measured[t['doc']]
        assert (t['cipher_words'], t['holes']) == (n, h), (t['doc'], n, h)
        if t['state'] != 'decoded, not read':
            counted += n
            read += n - h
        print(f"{t['doc']}: {n - h}/{n} cipher words read ({t['state']})")
    out = profile['outcome']
    assert out['fraction_read_unit'] == 'words' and out['fraction_read'] == round(read / counted, 6)
    print(f'{read} of {counted} cipher words read in the counted telegrams ({read / counted:.1%}).')

def measure(streams, words, skip=()):
    """(cipher words, holes) of one telegram's unglossed pair streams. Each exact word is one read word. Letters outside
    the exact words count as one hole per L letters in each run of them, rounded (at least one), where L is the mean
    length of the telegram's exact words. Glossed openings are left out (read from the contemporary decipherment)."""
    covered = {}
    for w in words:
        covered.setdefault(w['stream'], set()).update(range(int(w['start']), int(w['end'])))
    mean = sum(int(w['end']) - int(w['start']) for w in words) / len(words)
    holes = 0
    for name, text in streams.items():
        if name in skip:
            continue
        run = 0
        for i in range(len(text) + 1):
            if i < len(text) and i not in covered.get(name, set()):
                run += 1
            elif run:
                holes += max(1, round(run / mean))
                run = 0
    return len(words) + holes, holes


def check_6978():
    """The middle passage of 6978, read with the table rebuilt from the glosses on its own sheet."""
    folder = TARGET / 'telegrams' / '6978'
    def rows(path):
        with path.open() as handle:
            return list(csv.DictReader(handle, delimiter='\t'))
    def assignments(glosses):
        seen = {}
        for row in glosses:
            for code, letter in zip(row['pairs'].split(), row['reading'].replace(' ', ''), strict=True):
                seen.setdefault(code, set()).add(letter)
        return {c: next(iter(v)) for c, v in seen.items() if len(v) == 1}
    opening, closing = rows(TARGET / 'evidence/sibling-gloss-anchors.tsv'), rows(TARGET / 'evidence/sibling-gloss-holdout.tsv')
    initial = assignments(opening)
    key = assignments(opening + closing) | initial
    assert key == KEYS['sibling'] and len(initial) == 24
    predictions = [(initial.get(c), p) for row in closing for c, p in
                   zip(row['pairs'].split(), row['reading'].replace(' ', ''), strict=True)]
    assert (len(predictions), sum(c == p for c, p in predictions)) == (45, 36)
    lines = {(r['page'], r['line']): r['transcribed_visible_groups'].split() for r in rows(folder / 'transcription.tsv')}
    first = lines['73', '2']
    first = first[first.index('...') + 1:]
    last = lines['74', '1'][:2]
    middle = [c for line in range(3, 11) for c in lines['73', str(line)] if c != '...']
    blind = (folder / 'second_transcription.txt').read_text().split()
    assert first + middle + last == blind and len(blind) == 98
    parts = ' '.join(first[-2:] + middle + last)
    parts = parts.replace('90964 :: 90965', '90965').replace('580919 2 :: 58091', '58091')
    digits = ''.join(c for c in parts.split() if c.isdigit())
    assert digits.startswith('62')
    codes = [digits[i:i + 2] for i in range(2, len(digits), 2)]
    literal = ''.join(key.get(c, '?') for c in codes)
    record = rows(folder / 'decoded_pairs.tsv')
    assert len(codes) == len(record) == 214
    for i, (c, row) in enumerate(zip(codes, record, strict=True)):
        assert (int(row['index']), row['pair'], row['train-only'], row['train-plus-holdout']) == (
            i, c, initial.get(c, '?'), key.get(c, '?'))
    spans = rows(folder / 'word_spans.tsv')
    last_end = 0
    for word in spans:
        start, end = int(word['start']), int(word['end'])
        assert last_end <= start < end and literal[start:end] == word['literal']
        last_end = end
    assert len(spans) == 17
    rng = random.Random(6978)
    maximum = 0
    for _ in range(1000):
        score = 0
        for row in closing:
            shuffled = row['pairs'].split()
            rng.shuffle(shuffled)
            score += sum(initial.get(c) == p for c, p in zip(shuffled, row['reading'].replace(' ', ''), strict=True))
        maximum = max(maximum, score)
    assert maximum < 36
    print(f'6978 {len(blind)} tape tokens agree, {len(codes)} slots, {len(spans)} exact words; '
          f'closing gloss 36/45 from the opening table, shuffle maximum {maximum}/45')
    words = [{'stream': 'middle', 'start': w['start'], 'end': w['end']} for w in spans]
    return measure({'middle': literal}, words)


if __name__ == '__main__':
    main()
