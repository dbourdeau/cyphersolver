"""Run with --write to regenerate the literal decryptions and validation pairs.
Without arguments, check those files, the alignment and the strict readings.
"""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import re
import sys

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'A20.txt, S06.txt',
           'reading': 'A20_reading.md, S06_reading.md'}
# Signs with no letter that stand after a finished word (issue #3994). They are left
# out at the end of a slot, and only there; key.tsv gives them no value.
ENDS = {'26', '71', '72', '73', '74'}
CIPHER = re.compile(r'⟦([^⟧]+)⟧')
# Editorial slot sizes, one list per run in print order. Adjacent unvalued
# signs stay with a hole. Their grouping does not assign them null values.
WIDTHS = {
    'A20': [[3, 5, 4, 5, 4], [2, 3, 2, 3, 5, 6, 2, 8], [1], [12], [2]],
    'S06': [[3, 3, 3, 8], [1, 1, 10], [4, 5], [5], [8], [3], [1, 7, 1, 10], [7]],
}


def load(name):
    return (HERE / name).read_text(encoding='utf-8')


def groups(span):
    return [str(int(n)) for n in span.split(',')]


def key():
    rows = csv.DictReader(load('key.tsv').splitlines(), delimiter='\t')
    return {r['group']: r['letter'] for r in rows}


def reconstruct():
    """Check the four alignments described in NOTES using only the 16 August print."""
    source = load('A16.txt')
    _, passage = CIPHER.findall(source)
    nums = groups(passage)
    quote = re.search('“([^”]+)”', source)[1]
    clear = re.sub('[^a-z]', '', quote.lower())
    assert len(nums) == 53 and len(clear) == 50 and clear[15] == 'h'
    maps = []
    for k in (48, 49):
        for g in (52, 53):
            # Skip extra e, 13, one of 71/36, one of 33/26, and h in Christendom.
            kept = [n for i, n in enumerate(nums, 1) if i not in (7, 31, k, g)]
            votes = defaultdict(Counter)
            for n, ch in zip(kept, clear[:15] + clear[16:], strict=True):
                votes[n][ch] += 1
            assert {n: v for n, v in votes.items() if len(v) > 1} == {'37': {'l': 3, 'h': 1}}
            maps.append({n: c.most_common(1)[0][0] for n, c in votes.items()})
    anchors = dict(set.intersection(*(set(m.items()) for m in maps)))
    assert len(anchors) == 14
    alpha = 'abcdefghiklmnopqrstuwxyz'
    offsets = Counter(int(n) - alpha.index(ch) for n, ch in anchors.items())
    result = anchors.copy()
    for offset, count in sorted(offsets.items()):
        if count >= 4:
            for i, ch in enumerate(alpha):
                n = str(offset + i)
                if int(n) < 1:
                    continue
                if n == '13' or (ch in result.values() and result.get(n) != ch):
                    break
                assert n not in result or result[n] == ch
                result[n] = ch
    z = result.pop('12')
    assert z == 'z'  # prediction outside the proposed 23-entry table
    return anchors, result


def slots(doc):
    source = load(doc + '.txt').split('\n\n', 1)[1]
    body = load(doc + '_reading.md').split('## Reading\n\n')[1].split('\n## Reading notes')[0]
    assert CIPHER.sub('', source) == CIPHER.sub('', body), 'Clear text changed'
    runs = zip(CIPHER.findall(source), CIPHER.findall(body), WIDTHS[doc], strict=True)
    for run, (span, words, widths) in enumerate(runs, 1):
        nums = groups(span)
        assert len(nums) == sum(widths)
        start = 0
        for slot, (w, width) in enumerate(zip(words.split(), widths, strict=True), 1):
            yield f'{doc}.{run}.{slot}', nums[start:start + width], w
            start += width


def mechanical():
    table = key()
    for doc in WIDTHS:
        for label, nums, _ in slots(doc):
            units = [(n, table.get(n)) for n in nums]
            if len(nums) > 2 and nums[-1] in ENDS:
                units[-1] = (nums[-1], '')
            yield label, [units]


def reading():
    # A masked slot must consume every group, even when the key gives letters.
    # The upstream aligner takes one # per character. No tentative word is scored.
    return {label: '#' * len(nums) if re.fullmatch(r'\[(?:…|\.\.\.|\?\w+)\]', w) else w
            for doc in WIDTHS for label, nums, w in slots(doc)}


def check(write=False):
    anchors, rebuilt = reconstruct()
    table = key()
    assert rebuilt == table
    for row in csv.DictReader(load('key.tsv').splitlines(), delimiter='\t'):
        assert row['grade'] == ('C' if row['group'] in anchors else 'I')
    print(f'{len(anchors)} common values, {len(table)} with alphabetic inference')
    pairs = ['# model: en-1640s', '# source: A20.txt and S06.txt, all cipher spans, key.tsv',
             '# note: Unknown groups break the score. Bell’s 16 August evidence is excluded.']
    separated = pairs[:2] + ['# note: <clear> breaks context between runs.']
    outputs = {}

    def decode(match):
        lines = [''.join(table.get(n, '{' + n + '}') for n in groups(line.rstrip(',')))
                 for line in match[1].splitlines()]
        return '⟦' + '\n'.join(lines) + '⟧'

    for doc in ('A16', *WIDTHS):
        text = load(doc + '.txt')
        outputs[doc + '_decryption.txt'] = ('# Literal key output. {number} has no value.\n'
                                            + CIPHER.sub(decode, text))
        nums = [n for span in CIPHER.findall(text) for n in groups(span)]
        print(doc, len(nums), 'groups,', len(set(nums)), 'distinct,', sum(n in table for n in nums), 'valued')
        if doc in WIDTHS:
            for span in CIPHER.findall(text):
                if len(separated) > 3:
                    separated.append('<clear>\t?')
                run = [n + '\t' + table.get(n, '?') for n in groups(span)]
                pairs.extend(run)
                separated.extend(run)
    outputs['separated.tsv'] = '\n'.join(separated) + '\n'
    outputs['validation.tsv'] = '\n'.join(pairs) + '\n'
    for name, content in outputs.items():
        if write:
            (HERE / name).write_text(content, encoding='utf-8')
        else:
            assert load(name) == content, name
    masked = reading()
    for label, (units,) in mechanical():
        w = masked[label]
        if not w.startswith('#'):
            assert ''.join('?' if ch is None else ch for _, ch in units) == w, label
    for doc in WIDTHS:
        words = [w for label, w in masked.items() if label.startswith(doc)]
        strict = [w for w in words if not w.startswith('#')]
        print(doc, f'{len(strict)}/{len(words)}', *strict)


if __name__ == '__main__':
    check('--write' in sys.argv)
