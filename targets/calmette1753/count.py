#!/usr/bin/env python3
"""Count the cipher words of the two letters of calmette1753. python3 count.py [--check]

Main figure: a word counts only when the number as written gives it in the code book. A word whose number has a wrong or missing
mark or figure (slips.tsv) is a hole, also when the clear text or the sentence shows it. So is every word of which a part is torn away,
and every word lost in the tears, counted in the clear text of the register (clear_text_march.txt).
"""
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as D
sys.path.remove(str(HERE))
AUG, MAR = D.DOCS

# signs with a second possible shape on the image (NOTES, Transcription doubts) in words that are otherwise read
DOUBT = {('147R.03', '708'), ('147R.04', '53'), ('147R.07', '916-'), ('147R.09', '368-'), ('147R.10', '566-'),
         ('147R.17', '169~'), ('147R.19', '256='), ('147R.22', '916-'),
         ('6R.02', '78'), ('6R.07', '29'), ('6R.08', '517^'), ('6R.10', '636='), ('6R.17', '51'), ('6R.22', '191'), ('7L.03', '441'),
         ('7L.03', '15-'), ('7L.03', '765-'), ('7L.04', '154'), ('7L.04', '557='), ('7L.06', '134=')}


def slips():
    with open(HERE / 'slips.tsv', encoding='utf-8', newline='') as f:
        return {(r['line'], r['written']): r for r in csv.DictReader(f, delimiter='\t')}


def counted(doc):
    """-> [(kind, words as the signs give them, slip row or None, doubtful)]; kind: word, torn, gap. Clear text is left out."""
    s, out = slips(), []
    for kind, w in D.words(doc):
        if kind == 'clear':
            continue
        if kind == 'gap':
            out.append((kind, w[0][2], None, False))
            continue
        hit = [s[(l, c)] for l, c, _ in w if (l, c) in s]
        value = ''.join(v for _, _, v in w)
        out.append((kind, value, hit[0] if hit else None, any((l, c) in DOUBT for l, c, _ in w)))
    return out


def reading(doc):
    """The ⟦...⟧ text of one letter in reading.md (the part under the heading that names the document id)."""
    parts = re.split(r'^## .*\((calmette-\w+)\)$', (HERE / 'reading.md').read_text(encoding='utf-8'), flags=re.M)
    text = ' '.join(re.findall(r'⟦(.*?)⟧', dict(zip(parts[1::2], parts[2::2]))[doc], flags=re.S))
    return re.sub(r'\([^)]*\)', ' ', text)


def tally(doc):
    read = hole = doubt = 0
    lost, want = {}, []

    def lose(why, n, words):
        nonlocal hole
        hole += n
        lost[why] = lost.get(why, 0) + n
        want.extend(f'[{x}]' for x in words)
    for kind, value, slip, d in counted(doc):
        if kind == 'gap':
            lose('torn away', value, ['*'] * value)
        elif kind == 'torn':
            lose('word torn, or its mark lost or not settled', len(value.split()), ['*'] * len(value.split()))
        elif slip is None:
            n = len(value.split())
            read += n
            doubt += n if d else 0
            want += value.split()
        elif slip['meant_value'] != 'table switch':
            lose(slip['kind'], len(slip['meant_value'].split()), slip['meant_value'].split())
    # the reading must have the same words, with the same words in brackets; [*] is a torn word
    text = re.sub(r'\[([^\]]*)\]', lambda m: ' '.join(f'[{x}]' for x in m[1].split()), reading(doc))
    norm = lambda x: re.sub(r"[^a-zà-ÿ\[\]*]", '', x.lower())
    have, want = [norm(x) for x in text.split() if norm(x)], [norm(x) for x in want]
    same = len(have) == len(want) and all(a == b or (b == '[*]' and a[0] == '[') for a, b in zip(have, want))
    assert same, [(a, b) for a, b in zip(have, want) if a != b and b != '[*]'][:5] or (len(have), len(want), have[-20:], want[-20:])
    signs = [c for _, t in D.lines(doc) for x in t if x[0] not in '"[' for c in x.strip('<>,').split(',')]
    return read, doubt, hole, lost, signs


def main():
    s, result = slips(), []
    for doc in D.DOCS:
        read, doubt, hole, lost, signs = tally(doc)
        total, n = read + hole, sum(k[0].split('.')[0] in D.DOCS[doc][0] for k in s)
        print(f'{doc}: cipher words: {total}; as the numbers are written: {read} ({read / total:.1%}); holes: {hole}: '
              + ', '.join(f'{k} {v}' for k, v in lost.items()))
        print(f'  without the {doubt} words that have a doubtful sign: {read - doubt} ({(read - doubt) / total:.1%})')
        print(f'  signs: {len(signs)}, different: {len(set(signs))}; signs with a slip: {n}')
        result.append((read, total, len(signs), n))
    r, t = (sum(x[i] for x in result) for i in (0, 1))
    print(f'both letters: {r} of {t} ({r / t:.1%})')
    if '--check' in sys.argv:
        assert result == EXPECT, result
        print('OK count')


EXPECT = [(169, 211, 281, 31), (247, 302, 402, 6)]
if __name__ == '__main__':
    main()
