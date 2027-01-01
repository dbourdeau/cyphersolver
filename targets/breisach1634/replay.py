"""Replay aymeloglu/key.tsv over aymeloglu/transcription.txt against the cipher words of aymeloglu/reading.es.md.

The cipher words of the reading stand between ⟦ and ⟧. A code of unknown meaning ([204], [X]) is an unread hole. A word
marked * rests on a second reading of a sign, so it is treated as an emendation. The replay of the first reading
(421 words, Craig Vander Galien) is in replay_vandergalien.py.
"""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent / 'aymeloglu'
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='aymeloglu/key.tsv', transcription='aymeloglu/transcription.txt', reading='aymeloglu/reading.es.md')


def _cut():
    """[(label, [(sign, value), ...])]: the key output cut into the 878 words of words.txt, each under its line."""
    key = dict(l.split('\t') for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
    second = {}                                  # the seven second readings of edits.tsv: only for finding word ends
    for l in (HERE / 'edits.tsv').read_text(encoding='utf-8').splitlines():
        line, n, _, taken, *_ = l.split('\t')
        second[line, int(n)] = taken
    lengths = [len(w.lstrip('?^~')) for w in (HERE / 'words.txt').read_text(encoding='utf-8').split()]
    words, left, per_line = [], 0, {}
    for row in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        line, body = row.split(' | ')
        for n, group in enumerate(re.sub(r'\{[^}]*\}', ' ', body).split(), 1):
            sign = group.split('/')[0]          # the first reading; the others are doubts
            value = None if '?' in sign else key.get(sign)
            taken = second.get((line, n), sign)
            size = len(key.get(taken, '_')) if '?' not in taken else 1
            at = 0
            while at < size:
                if not left:
                    per_line[line] = per_line.get(line, 0) + 1
                    words.append((f'{line}.{per_line[line]:02d}', []))
                    left = lengths[len(words) - 1]
                step = min(left, size - at)
                whole = taken != sign or value is None
                words[-1][1].append((sign, value if whole else value[at:at + step]))
                at += step
                left -= step
    assert left == 0 and len(words) == len(lengths)
    return words


def mechanical():
    return [(label, [units]) for label, units in _cut()]


def reading():
    text = (HERE / 'reading.es.md').read_text(encoding='utf-8').split('## Reading', 1)[1]
    words = ' '.join(re.findall(r'⟦([^⟧]*)⟧', text)).split(' ')
    cut = _cut()
    assert len(words) == len(cut), (len(words), len(cut))
    out = {}
    for w, (label, _) in zip(words, cut):
        if w.startswith('[?'):
            out[label] = w.replace('?', '').replace('...', '')
        elif w.startswith('['):
            out[label] = '[...]'
        elif w.endswith('*'):
            out[label] = '[' + w[:-1] + ']'
        else:
            out[label] = w
    return out


def count():
    """(read, all) cipher words of the reading; a word in [ ] or marked * is a hole."""
    text = (HERE / 'reading.es.md').read_text(encoding='utf-8').split('## Reading', 1)[1]
    words = ' '.join(re.findall(r'⟦([^⟧]*)⟧', text)).split(' ')
    return sum('[' not in w and '*' not in w for w in words), len(words)


if __name__ == '__main__':
    print('%d of %d cipher words read' % count())
