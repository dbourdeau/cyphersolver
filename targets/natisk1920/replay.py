"""Replay the fixed NATISK pairs. Every run gives the aligned input and one sign per pair."""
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

if __name__ == '__main__':
    main()
