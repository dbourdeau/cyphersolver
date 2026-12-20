"""Read only unless --write is given to regenerate the line files. Verify the French word boundaries against every group in the three copies.

From the target run python3 -I scripts/verify_spans.py, optionally with --list.
@ is a loss at the fold, * a code with no value, ^ a non-cipher item.
The review column can only lower the score. No supplied letter earns credit.
"""
from collections import Counter
import csv
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
T = ROOT / 'transcriptions'


def rows(file):
    return file.read_text(encoding='utf-8').splitlines()


def source(path):
    for line in rows(path):
        if line.startswith('@page '):
            folio = line.split()[2]
        m = re.match(r'^(L\d+|PS\d+)\s+CODE:\s*(.*)', line)
        if m:
            for i, g in enumerate(m[2].split(), 1):
                yield f'{folio}.{m[1]}.{i}', g


def by_line(doc, groups, key):
    lines = {}
    for loc, raw in groups:
        lab = loc.rsplit('.', 1)[0]
        if raw.startswith('#'):
            value = raw
        elif raw == '??':
            value = '[??]'
        else:
            code = raw.rstrip('?').split('/')[-1]
            value = (key[code] or '[' + code + ']') + ('?' if '?' in raw else '')
        lines.setdefault(lab, []).append(value)
    return ''.join(lab + ' ' + ' '.join(values) + chr(10) for lab, values in lines.items())


def check():
    key = {row[0]: row[1] for line in rows(ROOT/'key/key_used_1759_v2026-12-20.tsv')
           if line[:1].isdigit() for row in [line.split('\t')]}
    spans = list(csv.DictReader(rows(ROOT/'readings/word_spans.tsv'), delimiter='\t'))
    totals = Counter()
    for doc in ('206', '207', '215'):
        groups = list(source(T/f'no{doc}_reconciled.txt'))
        nums = [g.rstrip('?').split('/')[-1] for _,g in groups if not g.startswith('#') and g != '??']
        original = [n for line in rows(T/f'no{doc}_groups.txt') if line and not line.startswith('#') for n in line.split()]
        assert nums == original, doc
        raw_path = ROOT / 'readings' / f'key_output_{doc}.txt'
        mechanical = by_line(doc, groups, key)
        if '--write' in sys.argv:
            raw_path.write_text(mechanical, encoding='utf-8')
        assert mechanical == raw_path.read_text(encoding='utf-8')
        pos = 0
        count = Counter()
        for span in (r for r in spans if r['doc'] == doc):
            assert groups[pos][0] == span['start'], span
            start = pos
            value = ''
            while True:
                loc, g = groups[pos]
                pos += 1
                if g.startswith('#'):
                    value += '^' + g.split(':',1)[1]
                elif loc == 'f81v.L8.13':
                    assert g == '300?'
                    value += '^300'
                elif loc == 'f81v.L8.14':
                    assert g == '??'
                    value += '^end'
                elif g == '??':
                    value += '@'
                else:
                    value += key[g.rstrip('?').split('/')[-1]] or '*'
                if loc == span['end']:
                    break
            assert value == span['reading'], (span, value)
            status = ('excluded' if value.startswith('^') else 'fold' if '@' in value else
                      'unknown' if '*' in value else 'doubt' if span['exception'] else 'read')
            count[status] += 1
            if '--list' in sys.argv:
                print(doc, span['start'], ' '.join(x for _,x in groups[start:pos]), value, status, sep='\t')
        assert pos == len(groups)
        total = sum(count.values())-count['excluded']
        known = sum(bool(key[n]) for n in nums)
        print(f"{doc}: {count['read']}/{total} words, {total-count['read']} holes, "
              f"{known}/{len(nums)} normalized numeric lookups including doubtful figures", dict(count))
        totals.update(count)
    print("All:", totals['read'], "of", sum(totals.values())-totals['excluded'])
    files = sorted(T.glob('glossed*.txt')) + sorted(T.glob('heldout*.txt')) + sorted((T/'glossed_more').glob('*.txt'))
    hits = Counter()
    for f in files:
        for line in rows(f):
            if line.startswith('#') or 'CODE:' not in line:
                continue
            for token in line.partition('CODE:')[2].split():
                if not token.startswith('#'):
                    hits.update(re.findall(r'\d+', token))
    print('Glossed files incl. split dispatches and copies:',len(files),
          '107:', hits['107'], '209:', hits['209'])
    assert not hits['107'] and not hits['209']


if __name__ == '__main__':
    check()
