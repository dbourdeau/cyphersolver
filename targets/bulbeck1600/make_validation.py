"""validation.tsv for docs/_validate.py: one cipher sign per line with the letter(s) the key gives it, from
transcription.txt and key.tsv; the signs of a word the reading leaves unread ([..]) or marks as a guess ([?x]) are ?."""
import os, unicodedata, replay
HERE = os.path.dirname(os.path.abspath(__file__))
K = replay.key(); rd = replay.reading()
out = ['# model: de-1500s', '# source: transcription.txt and key.tsv (replay.py); signs of words read as [..] or [?x] in lines_<page>.md are ?']
for lab, ws in replay.mechanical():
    r = replay.reading_words(rd[lab])
    assert len(r) == len(ws), lab
    for w, rw in zip(ws, r):
        hole = '[..]' in rw or '[?' in rw
        for u, v in w:
            u = u if u in K else ''.join(c for c in u if not unicodedata.combining(c))   # two dots are not a sign
            out.append(f'{u}\t{"?" if hole or v is None else v}')
open(os.path.join(HERE, 'validation.tsv'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(out) - 2, 'signs')
