"""Replay manuscript groups against the values attested in the interlinear glosses.

The key (key.tsv) is built from glosses.tsv by key_table(): the clerk's glosses on the 11 May dispatch (canvases
526-532, with fifteen further glosses read on 23 December 2026, refs *.N.*) and, added after the frozen test, those on the 13 May dispatch (canvas 518, refs 518.*) and four on the
7 June dispatch (canvases 500-501, refs 500.* and 501.*, listed with the unaligned ones in june7.tsv). A sign takes
its 11 May value when that value is unique; the 13 May letter supplies a value only where 11 May has none. A 13 May
value that differs from the 11 May value is kept in the key as a competing value and declared in POLYPHONY. A sign
whose glosses outside 13 May disagree takes the commonest value and the others are declared too (since 24 December
2026; before, such a sign had no value). Rows in WHOLE give a value to the whole sign string only; the replay reads
sign by sign, so such a row gives no value to a group on its own.

Values that rest on the clear leaf f. 62 alone (views 486 and 485) come from verification_kubafracek/new_values.tsv.
In key.tsv they have the grade LEAF_GRADE, no glosses, and refs that start with "leaf:". They never enter VALUES, so
the replay and validation.tsv use the clerk's glosses only. decryption.tsv has four states: strict (spelled by gloss
values), leaf (needs at least one leaf value; the word stands in braces), open (not read) and clear (ordinary script).
"""
import csv
import re
from collections import defaultdict, Counter
from itertools import product
from pathlib import Path
import unicodedata

HERE = Path(__file__).resolve().parent
SOURCES = dict(key='key.tsv', transcription='transcription.tsv', reading='decryption.tsv')
DIVIDED = True  # manuscript divisions are groups, sometimes shorter than lexical words
# Glosses that fix a whole sign string but not the value of each sign (531.21 consommation).
WHOLE = {'531.21'}
# Hand-entered identifications kept in the key besides the gloss-derived rows. The last three were added on 24 Dec 2026
# from new_values.tsv; where the refs are bare view numbers, the first two figures count views.
EXTRA = [['Gqcomma', 'le', '3', '3', 'q as a word or word ending; identified with Qword', '528.35,528.41,528.46'],
         ['Gq', 'le', '3', '3', 'q as a word or word beginning; the free-standing q of Gqcomma', '528.35,528.41,528.46'],
         ['10', 'se', '7', '7', 'from 10E = ses with E = s',
          '528.56,530.07,530.21,530.23,530.31,530.32,527.05'],
         ['BigE', 's', '3', '3', 'same letter as E', '518,527,530'],
         ['Rtail', 'a', '2', '2', 'same shape as Y (mariage, Madame, Naples)', '518,531']]
SHARED = {('Gq', 'le')}  # the same three glosses as Gqcomma: an alternative, not counted for the commonest value
# The one group that is spelled with a declared alternative and not with the commonest value of a sign.
CHOICE = {('B08.03', 'Gq'): 'le'}
LEAF_GRADE = 'clear leaf f. 62 only'
MARGIN = {'M04.13': 'M04.08'}  # written in the margin, with a mark of insertion after this group
# Places where the French of reading_v2.md does not keep the letters of the transcription.
SPELLING = {'B05.03': "d'", 'B09.09': "d'", 'M01.05': "l'estat", 'B06.09': "l'eslection", 'M02.12': 'ville', 'M04.06': 'escus',
            'M04.13': 'oultre la foulle'}


def rows(filename):
    with (HERE / filename).open(encoding='utf-8') as f:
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
    return table + EXTRA + leaf_rows()


def leaf_values():
    """sign -> value resting on the clear leaf alone."""
    return {r['sign']: r['value'] for r in rows('verification_kubafracek/new_values.tsv') if r['source'] == 'slip'}


def leaf_signs(group, reading, gloss):
    """The signs of a group that must take their leaf value to give the reading (fewest first), or None."""
    leaf, signs, best = leaf_values(), group.split(), None
    for pick in product(*[[(v, src) for v, src in ((gloss.get(s), 0), (leaf.get(s), 1)) if v] for s in signs]):
        if fold(''.join(v for v, _ in pick)) == fold(reading):
            used = [s for s, (_, src) in zip(signs, pick) if src]
            if best is None or len(used) < len(best):
                best = used
    return best


def leaf_rows():
    gloss, refs = {s: v for s, (v, _) in unit_values(raw=True).items()}, defaultdict(list)
    for r in rows('decryption.tsv'):
        if r['status'] == 'leaf':
            for s in leaf_signs(r['cipher'], r['reading'], gloss):
                refs[s].append(r['id'])
    return [[s, v, str(len(refs[s])), '0', LEAF_GRADE + ('; the glosses give another value' if gloss.get(s) else ''),
             'leaf:' + ','.join(refs[s])] for s, v in leaf_values().items()]


def unit_values(raw=False):
    """sign -> (gloss value or None, [declared alternatives]); raw=True reads glosses.tsv instead of key.tsv."""
    early, late = defaultdict(Counter), defaultdict(Counter)
    if raw:
        source = [(r['signs'].split(), r['values'], r['ref']) for r in rows('glosses.tsv') if r['ref'] not in WHOLE]
        source = [(s, v, ref) for signs, vals, ref in source
                  for s, v in zip(signs, [vals] if len(signs) == 1 else vals.split())]
        source += [(e[0], e[1], ref) for e in EXTRA for ref in e[5].split(',')]
    else:
        source = [(r['sign'], r['value'], ref) for r in rows('key.tsv') if not r['refs'].startswith('leaf:')
                  for ref in r['refs'].split(',')]
    spelled = {}
    for sign, value, ref in source:
        v = fold(value) if value != '*' else '*'
        spelled.setdefault((sign, v), value)
        (late if ref.startswith('518.') else early)[sign][v] += (sign, value) not in SHARED
    out = {}
    for sign in set(early) | set(late):
        top = (early.get(sign) or late[sign]).most_common()
        val = top[0][0] if len(top) == 1 or top[0][1] > top[1][1] else None
        others = [v for v in list(early.get(sign, ())) + list(late.get(sign, ())) if val is not None and v not in (val, '*')]
        out[sign] = (val and spelled[sign, val], [spelled[sign, v] for v in dict.fromkeys(others)])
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
            if (label, sign) in CHOICE:
                val = CHOICE[label, sign]
                if val not in POLYPHONY.get(sign, ()):
                    raise ValueError(f'{label}: {val} is not an attested value of {sign}')
            if val == '*':
                val = units[-1][1] if units else None
            units.append((sign, val))
        if item['status'] == 'strict':
            if any(v is None for _, v in units) or fold(''.join(v for _, v in units)) != fold(item['reading']):
                raise ValueError(f"{label}: {units} do not give {item['reading']}")
        elif item['status'] == 'leaf':
            if not (item['reading'][0] + item['reading'][-1] == '{}' and leaf_signs(group, item['reading'], key)):
                raise ValueError(f'{label}: not spelled with a leaf value')
        elif item['status'] != 'open' or item['reading'] != '[...]':
            raise ValueError(label)
        yield item, units


def mechanical():
    for item, units in aligned():
        if item['status'] != 'clear':
            yield item['id'], [units]


def reading():
    """Leaf words stand in square brackets here: docs/_replay.py then counts them as marked, not as key output."""
    return {item['id']: item['reading'].replace('{', '[').replace('}', ']') for item, _ in aligned()
            if item['status'] != 'clear'}


def pairs():
    yield '# model: fr-1600-letters'
    yield '# source: Full signed ending, clerk\'s gloss values only. Uncredited signs, words resting on the clear leaf and clear-script boundaries break the statistical sequence. REP copies its predecessor and has no fixed value.'
    for item, units in aligned():
        if item['status'] == 'clear':
            yield 'CLEAR\t?'
        else:
            for sign, value in units:
                yield sign + '\t' + (value if item['status'] == 'strict' and sign != 'REP' else '?')


def french_letters():
    """The letters that reading_fr.md must give in order: every group and clear stretch that is read."""
    items = {item['id']: item for item, _ in aligned()}
    order = [i for i in items if i not in MARGIN]
    for late, after in MARGIN.items():
        order.insert(order.index(after) + 1, late)
    return ''.join(fold(SPELLING.get(i, items[i]['reading'])) for i in order if items[i]['status'] != 'open')


def verify():
    counts = Counter(item['status'] for item, _ in aligned())
    assert counts == {'strict': 150, 'leaf': 14, 'open': 6, 'clear': 23}, counts
    groups = counts['strict'] + counts['leaf'] + counts['open']
    assert list(pairs()) == (HERE / 'validation.tsv').read_text(encoding='utf-8').splitlines()
    text = {f: (HERE / f).read_text(encoding='utf-8').strip().split('\n\n')
            for f in ('reading_fr.md', 'translation_en.md', 'verification_kubafracek/reading_v2.md')}
    french = next(p for p in text['reading_fr.md'] if p.startswith('*Ce pendant'))
    english = next(p for p in text['translation_en.md'] if p.startswith('Meanwhile Fuentes'))
    assert french in text['verification_kubafracek/reading_v2.md'], 'reading_fr.md differs from reading_v2.md'
    assert english in text['verification_kubafracek/reading_v2.md'], 'translation_en.md differs from reading_v2.md'
    assert fold(re.sub(r'\[[^]]*\]', '', french)) == french_letters(), 'reading_fr.md does not follow decryption.tsv'
    marked = [fold(w) for w in re.findall(r'\{([^}]*)\}', french)]
    assert marked == [fold(item['reading']) for item, _ in aligned() if item['status'] == 'leaf'], marked
    hold = rows('may13.tsv')
    assert len(hold) == 78 and sum(r['outcome'] == 'exact' for r in hold) == 28
    table = [l.split('\t') for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()]
    assert table == key_table(), 'key.tsv is not the table built from glosses.tsv'
    added = [r for r in rows('glosses.tsv') if r['ref'].startswith('518.') and '.N.' not in r['ref']]
    contested = [item['id'] for item, units in aligned()
                 if item['status'] == 'strict' and any(s in POLYPHONY for s, _ in units)]
    assert len(added) == 49 and len(POLYPHONY) == 12 and len(contested) == 50
    new = [r for r in rows('glosses.tsv') if '.N.' in r['ref']]
    june = [r for r in rows('glosses.tsv') if r['ref'].split('.')[0] in ('500', '501')]
    seen = rows('june7.tsv')
    assert len(june) == 4 and {r['ref'] for r in june} == {r['ref'] for r in seen if r['use'].startswith('key')}
    assert all(fold(''.join(VALUES[s][0] for s in r['signs'].split())) == fold(r['gloss']) for r in june)
    read = counts['strict'] + counts['leaf']
    print(f"{counts['strict']}/{groups} cipher groups ({counts['strict'] / groups:.1%}) reproduced by the clerk's glosses; "
          f"{read}/{groups} ({read / groups:.1%}) with the clear leaf f. 62; {counts['open']} not read; "
          f"{counts['clear']} clear stretches excluded; 13 May comparison 28/78 exact (frozen).")
    print(f'13 May glosses in the key: {len(added)} groups; glosses added on 23 December 2026: {len(new)}; '
          f'{len(POLYPHONY)} signs have a competing gloss value ({", ".join(POLYPHONY)}), found in {len(contested)} of '
          f"the {counts['strict']} groups; {len(leaf_values())} key values rest on the leaf alone.")
    print(f'7 June glosses: {len(seen)} groups seen, {len(june)} in the key, all four spelled by the key.')


if __name__ == '__main__':
    verify()
