"""Print one-based transcription positions for the comparisons in NOTES.md."""
import re
from collate import labels, pairs, ref, streams

for word, expected in [('vostre', 7), ('amy', 4), ('deuxans', 2),
                       ('tercera', 1), ('huictouneufcensmilleescuz', 3)]:
    hits = 0
    for doc, text in streams.items():
        for match in re.finditer(word, text):
            start, end = match.span()
            row, pos = labels[doc][start]
            if word == 'vostre':
                assert pairs[row][0][pos-1] == 'D'
            print(ref(doc, start), text[max(0, start-12):start], word, text[end:end+12])
            hits += 1
    assert hits == expected, (word, hits)
assert pairs['39--10'][0][3:7] == ['N10_4', 'ss', 'ttt', 'sleigh']
