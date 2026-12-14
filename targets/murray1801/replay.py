"""Adapter for docs/_replay.py: pairs.tsv applied to transcription.txt, against plaintext.txt. One run (label "ps").

The decode rule is the one NOTES.md states: one code group, one value of pairs.tsv, the groups of a word joined
(the dots between groups are separators). pairs.tsv writes a syllable with hyphens ("-ed", "-i-"): the hyphens are
dropped. Its second value for 1175 ("-ty, -y") is declared in POLYPHONY. The clear words of the postscript ("P.S. As
to", "not a Word has yet been said") are kept on both sides to anchor the alignment. The whole coded passage is six
groups, so the check is small: it shows that the posted pairs give the posted sentence and nothing more. The code has
no word division of its own, so words are counted over the reading.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'pairs.tsv', 'transcription': 'transcription.txt', 'reading': 'plaintext.txt'}


def _key():
    key, poly = {}, {}
    for line in open(os.path.join(HERE, SOURCES['key']), encoding='utf8'):
        if line[:1].isdigit():
            g, v = line.rstrip('\n').split('\t')[:2]
            vals = [x.strip().strip('-') for x in v.split(',')]
            key[g] = vals[0]
            if vals[1:]:
                poly[g] = vals[1:]
    return key, poly


POLYPHONY = _key()[1]          # {'1175': ['y']}: pairs.tsv gives "-ty, -y"


def mechanical():
    key, word, on = _key()[0], [], False
    for line in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8'):
        line = line.rstrip('\n')
        if line.startswith('f.'):                 # the header of the transcribed lines
            on = True; continue
        if on and (not line.strip() or line.startswith('#')):
            break
        if not on:
            continue
        for t in re.findall(r'\d+\??|[^\s.]+(?:\.[^\s.]+)*\.?', line):
            g = t.rstrip('?')
            if g.isdigit():
                word.append((g, key.get(g)))
            elif re.search(r'[A-Za-z]', t):
                word.append((None, t))
    return [('ps', [word])]


def reading():
    return {'ps': open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read().strip()}
