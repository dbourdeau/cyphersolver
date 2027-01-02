#!/usr/bin/env python3
"""Count the cipher words of calmette1753. python3 count.py [--check]

Main figure: a word counts only when the number as written in the register gives it in the code book. A word whose number has
a wrong or missing mark or figure (slips.tsv) is a hole, also when the clear text shows it.
"""
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as D
sys.path.remove(str(HERE))

# signs with a second possible shape on the image (NOTES, Transcription doubts) in words that are otherwise read
DOUBT = {('147R.03', '708'), ('147R.04', '53'), ('147R.07', '916-'), ('147R.09', '368-'), ('147R.10', '566-'),
         ('147R.17', '169~'), ('147R.19', '256='), ('147R.22', '916-')}


def slips():
    with open(HERE / 'slips.tsv', encoding='utf-8', newline='') as f:
        return {(r['line'], r['written']): r for r in csv.DictReader(f, delimiter='\t')}


def tokens(text):
    return re.findall(r"[A-Za-zÀ-ÿ':]+", text)


def counted():
    """-> [(words as the signs give them, slip row or None, doubtful)] for every cipher unit that stands for words."""
    s, out = slips(), []
    for w in D.words():
        if w[0][1] is None:
            continue
        hit = [s[(l, c)] for l, c, _ in w if (l, c) in s]
        value = ''.join(v for _, _, v in w) if len(w) > 1 else w[0][2]
        out.append((value, hit[0] if hit else None, any((l, c) in DOUBT for l, c, _ in w)))
    return out


def main():
    read = hole = doubt = 0
    lost = {}
    want = []
    for value, slip, d in counted():
        if slip is None:
            n = len(value.split())
            read += n
            doubt += n if d else 0
            want += value.split()
        elif slip['meant_value'] != 'table switch':
            n = len(slip['meant_value'].split())
            hole += n
            lost[slip['kind']] = lost.get(slip['kind'], 0) + n
            want += [f'[{x}]' for x in slip['meant_value'].split()]
    total = read + hole
    # the reading must have the same words, with the same words in brackets
    text = ' '.join(re.findall(r'⟦(.*?)⟧', (HERE / 'reading.md').read_text(encoding='utf-8'), flags=re.S))
    text = re.sub(r'\[([^\]]*)\]', lambda m: ' '.join(f'[{x}]' for x in m[1].split()), re.sub(r'\([^)]*\)', ' ', text))
    norm = lambda x: re.sub(r"[^a-zà-ÿ\[\]]", '', x.lower())
    have = [norm(x) for x in text.split() if norm(x)]
    want = [norm(x) for x in want]
    assert have == want, [(a, b) for a, b in zip(have, want) if a != b][:5] or (len(have), len(want))
    signs = [c for l, t in D.lines() for x in t if x[0] != '"' for c in x.strip(',').split(',')]
    s = slips()
    print(f'cipher words: {total}; as the register writes the numbers: {read} ({read / total:.1%}); holes: {hole} '
          + ', '.join(f'{k} {v}' for k, v in lost.items()))
    print(f'without the {doubt} words that have a doubtful sign: {read - doubt} ({(read - doubt) / total:.1%})')
    print(f'with the marks and figures of slips.tsv put right (code book and clear text): {total} ({1:.0%})')
    print(f'signs: {len(signs)}, different: {len(set(signs))}; signs with a slip: {len(s)}')
    if '--check' in sys.argv:
        assert (read, total, len(signs), len(s)) == EXPECT, (read, total, len(signs), len(s))
        print('OK count')


EXPECT = (169, 211, 281, 31)
if __name__ == '__main__':
    main()
