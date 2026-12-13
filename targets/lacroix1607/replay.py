"""Replay manuscript groups against the values attested in the interlinear glosses.

The key (key.tsv) is built from glosses.tsv by key_table(): the clerk's glosses on the 11 May dispatch (canvases
526-532) and, added after the frozen test, those on the 13 May dispatch (canvas 518, refs 518.*) and four on the
7 June dispatch (canvases 500-501, refs 500.* and 501.*, listed with the unaligned ones in june7.tsv). A sign takes
its 11 May value when that value is unique; the 13 May letter supplies a value only where 11 May has none. A 13 May
value that differs from the 11 May value is kept in the key as a competing value and declared in POLYPHONY. A sign
whose 11 May glosses already disagree has no value. Rows in WHOLE give a value to the whole sign string only; the
replay reads sign by sign, so such a row gives no value to a group on its own.
"""
import csv
from collections import defaultdict, Counter
from itertools import groupby
from pathlib import Path
import unicodedata

HERE = Path(__file__).resolve().parent
SOURCES = dict(key='key.tsv', transcription='transcription.tsv', reading='decryption.tsv')
DIVIDED = True  # manuscript divisions are groups, sometimes shorter than lexical words
# Glosses that fix a whole sign string but not the value of each sign (531.21 consommation; 501.02 qu'il on 7 June).
WHOLE = {'531.21', '501.02'}
# A hand-entered identification kept in the key besides the gloss-derived rows.
EXTRA = [['Gqcomma', 'le', '3', '3', 'q as a word or word ending; identified with Qword', '528.35,528.41,528.46']]


def rows(filename):
    with (HERE / filename).open() as f:
        return list(csv.DictReader(f, delimiter='\t'))


def fold(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha()).replace('j', 'i').replace('v', 'u')


def key_table():
    classes = defaultdict(lambda: defaultdict(list))
    for r in rows('glosses.tsv'):
        seq = r['signs'].split()
        if r['ref'] in WHOLE:  # whole string only; no syllable enters the key
            classes[r['signs']][r['gloss']].append(r['ref'])
            continue
        vals = [r['values']] if len(seq) == 1 else r['values'].split()
        assert len(vals) == len(seq), r['ref']
        for s, v in zip(seq, vals):
            classes[s][v].append(r['ref'])
    table = [['sign', 'value', 'occurrences', 'distinct_glosses', 'grade', 'refs']]
    for sign, opts in sorted(classes.items()):
        for val, refs in sorted(opts.items()):
            n = len(set(refs))
            grade = 'repeated (3+)' if n >= 3 else 'twice' if n == 2 else 'single'
            if len({fold(v) for v in opts}) > 1:
                grade += '; competing values'
            table.append([sign, val, str(len(refs)), str(n), grade, ','.join(refs)])
    return table + EXTRA


def unit_values():
    """sign -> (value or None, [declared 13 May alternatives])."""
    early, late = defaultdict(dict), defaultdict(dict)
    for r in rows('key.tsv'):
        v = fold(r['value']) if r['value'] != '*' else '*'
        refs = r['refs'].split(',')
        if any(not x.startswith('518.') for x in refs):
            early[r['sign']].setdefault(v, r['value'])
        if any(x.startswith('518.') for x in refs):
            late[r['sign']].setdefault(v, r['value'])
    out = {}
    for sign in set(early) | set(late):
        first = early.get(sign) or late[sign]
        val = list(first.values())[0] if len(first) == 1 else None
        others = [raw for v, raw in late.get(sign, {}).items() if val is not None and v != fold(val) and v != '*']
        out[sign] = (val, others)
    return out


VALUES = unit_values()
POLYPHONY = {s: o for s, (v, o) in sorted(VALUES.items()) if o}


def aligned():
    key = {s: v for s, (v, _) in VALUES.items()}
    source = [(f"{r['line']}.{i:02d}", g.strip()) for r in rows('transcription.tsv')
              for i, g in enumerate(r['groups'].split('|'), 1)]
    for (label, group), item in zip(source, rows('decryption.tsv'), strict=True):
        if (label, group) != (item['id'], item['cipher']):
            raise ValueError(f'Transcription mismatch at {label}')
        if group.startswith('='):
            if item['status'] != 'clear':
                raise ValueError(label)
            yield item, [(None, group[1:].replace('_', ' '))]
            continue
        units = []
        for sign in group.split():
            val = key.get(sign)
            if val == '*':
                val = units[-1][1] if units else None
            units.append((sign, val))
        if item['status'] == 'strict':
            if any(v is None for _, v in units) or fold(''.join(v for _, v in units)) != fold(item['reading']):
                raise ValueError(f"{label}: {units} do not give {item['reading']}")
        elif item['status'] != 'open' or item['reading'] != '[...]':
            raise ValueError(label)
        yield item, units


def mechanical():
    for item, units in aligned():
        if item['status'] != 'clear':
            yield item['id'], [units]


def reading():
    return {item['id']: item['reading'] for item, _ in aligned() if item['status'] != 'clear'}


def pairs():
    yield '# model: fr-1600-letters'
    yield '# source: Full signed ending. Uncredited signs and clear-script boundaries break the statistical sequence. REP copies its predecessor and has no fixed value.'
    for item, units in aligned():
        if item['status'] == 'clear':
            yield 'CLEAR\t?'
        else:
            for sign, value in units:
                yield sign + '\t' + (value if item['status'] == 'strict' and sign != 'REP' else '?')


def manuscript_lines():
    for loc, group in groupby(aligned(), lambda row: row[0]['id'].split('.')[0]):
        words = []
        for item, _ in group:
            text = item['reading']
            if item['status'] == 'clear':
                text = '*' + text + '*'
            if text != '[...]' or not words or words[-1] != text:
                words.append(text)
        yield loc, ' '.join(words)


def verify():
    counts = Counter(item['status'] for item, _ in aligned())
    assert counts == {'strict': 85, 'open': 86, 'clear': 22}, counts
    assert list(pairs()) == (HERE / 'validation.tsv').read_text().splitlines()
    for loc, text in manuscript_lines():
        assert f'## {loc}\n\n{text}\n' in (HERE / 'reading_fr.md').read_text(), loc
    hold = rows('may13.tsv')
    assert len(hold) == 78 and sum(r['outcome'] == 'exact' for r in hold) == 28
    table = [l.split('\t') for l in (HERE / 'key.tsv').read_text().splitlines()]
    assert table == key_table(), 'key.tsv is not the table built from glosses.tsv'
    added = [r for r in rows('glosses.tsv') if r['ref'].startswith('518.')]
    contested = [item['id'] for item, units in aligned()
                 if item['status'] == 'strict' and any(s in POLYPHONY for s, _ in units)]
    assert len(added) == 49 and len(POLYPHONY) == 8 and len(contested) == 24
    june = [r for r in rows('glosses.tsv') if r['ref'].split('.')[0] in ('500', '501')]
    seen = rows('june7.tsv')
    assert len(june) == 4 and {r['ref'] for r in june} == {r['ref'] for r in seen if r['use'].startswith('key')}
    whole = {r['signs']: r['gloss'] for r in rows('glosses.tsv') if r['ref'] in WHOLE}
    valued = [item['id'] for item, units in aligned() if item['cipher'] in whole]
    assert valued == ['B11.02'] and all(VALUES[r['signs']][0] == r['values'] for r in june if r['ref'] not in WHOLE)
    print('85/171 cipher groups reproduced; 22 clear stretches excluded; 13 May comparison 28/78 exact (frozen).')
    print(f'13 May glosses in the key: {len(added)} groups; {len(POLYPHONY)} signs gain a competing 13 May value '
          f'({", ".join(POLYPHONY)}), found in {len(contested)} of the 85 groups read.')
    print(f'7 June glosses: {len(seen)} groups seen, {len(june)} in the key; three agree with 11 May values and one '
          f'gives the whole group TallSbar Iplus (B11.02, still uncredited) the value {whole["TallSbar Iplus"]}.')


if __name__ == '__main__':
    verify()
