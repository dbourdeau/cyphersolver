"""Adapter for docs/_replay.py: key.tsv over the five transcriptions, against the five readings.
{x} and [x] in the readings are words that the signs do not give; both are marked emendations here."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {'C**': ['a'], 'r**': ['e']}
NEW = ('1771-03-01', '1771-03-16')
S47 = (('1771-03-16-wessel', 's47L'), ('1771-03-27', 's47R'))   # both letters are in transcriptions/scan47.txt
SOURCES = {'key': 'key.tsv', 'transcription': 'transcriptions/consensus_decrypt.txt, transcriptions/1771-03-01.txt, transcriptions/1771-03-16.txt, transcriptions/scan47.txt',
           'reading': 'reading.md, reading_1771-03-01.md, reading_1771-03-16.md, reading_1771-03-16-wessel.md, reading_1771-03-27.md'}


def lines(name):
    return (HERE / name).read_text(encoding='utf8').splitlines()


KEY = dict(l.split('\t')[:2] for l in lines('key.tsv')[1:] if '\t' in l)


def units(body):
    body = re.sub(r'\[[^\]]*\]', '', body)
    return [(t, KEY.get(t)) for t in body.split() if t not in ('/', '<', '>', '.', 'A')]


def mechanical():
    out = [('1771-03-24', [units(l.split('\t')[1]) for l in lines('decryption.txt') if l.startswith('s') and '\t' in l])]
    for d in NEW:
        out.append((d, [units(l.split(' : ', 1)[1]) for l in lines(f'transcriptions/{d}.txt') if not l.startswith('#')]))
    for d, side in S47:
        out.append((d, [units(l.split(' : ', 1)[1]) for l in lines('transcriptions/scan47.txt') if l.startswith(side)]))
    return out


def plain(t):
    t = re.sub(r'\[\d\w*\]|\*\*\w+\.\*\*', ' ', t)
    out, d = [], 0
    for c in t:                          # nested marks become one pair of square brackets
        if c in '[{\u2039':
            d += 1
            c = '[' if d == 1 else ''
        elif c in ']}\u203a':
            d -= 1
            c = ']' if d == 0 else ''
        out.append(c)
    return ' '.join(''.join(out).split())


def reading():
    old = re.findall(r'Continuous text:\s*\n\n> (.*)', '\n'.join(lines('reading.md')))
    out = {'1771-03-24': plain(' '.join(old))}
    for d in NEW + tuple(d for d, _ in S47):
        out[d] = plain('\n'.join(lines(f'reading_{d}.md')).split('## Text')[1].split('## Words')[0].split('Signed in')[0])
    return out
